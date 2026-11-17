"""Testes do site local: servidor em porta efêmera, com token, limite de corpo e os endpoints da API."""

import http.client
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from contextlib import closing
from pathlib import Path

from tcghelper import historico, relatorios, web

RAIZ = Path(__file__).parent.parent
LOGS = RAIZ / "amostras" / "logs"
THORNS = LOGS / "2026-11-11_vs-iron-thorns_vitoria.txt"
ALAKAZAM = LOGS / "2026-11-11_vs-alakazam_derrota.txt"
LISTA = RAIZ / "decks" / "kangaskhan-crustle.txt"

RELATORIO = """# Relatório — teste (2026-11-12) — deck X v1, 1 partida

## Veredito
- **1V 0D.** Uma linha de veredito.

## As 3 lições

### 1. Pokégear antes do Apoiador.
- **Onde:** partida #1, T8.
  - Detalhe aninhado.

### 2. Segunda lição.
- Texto.

## Treinos
```json
[{"partida": 1, "turno": 8, "licao": 1, "contexto": "O Iron Thorns está sozinho.",
  "alternativas": [
    {"texto": "Petrel direto.", "certo": false, "explicacao": "Perde a janela."},
    {"texto": "Pokégear primeiro.", "certo": true, "explicacao": "32,3% de vencer."}]},
 {"partida": 1, "turno": 8, "licao": 1,
  "alternativas": [
    {"texto": "Grounds e Petrel.", "certo": false, "explicacao": "Perde a janela.",
     "jogadas": [["Festival Grounds", "Team Rocket's Petrel"], ["Team Rocket's Petrel", "Festival Grounds"]]},
    {"texto": "Grounds e Pokégear.", "certo": true, "explicacao": "32,3% de vencer.",
     "jogadas": [["Festival Grounds", "Pokégear 3.0"]]},
    {"texto": "Só o Petrel.", "certo": false, "explicacao": "O Pyroduct fica.",
     "jogadas": [["Team Rocket's Petrel"]]}]}]
```
"""

PADROES = """# Padrões

| Padrão | Partidas (turno) | Regra prática | Status |
|---|---|---|---|
| Apoiador com Pokégear na mão | #4 T8 | Pokégear primeiro | novo |
| Ir em 1º | #2, #3 | Ir em 2º | em treino |
"""


class TestRelatorios(unittest.TestCase):
    def test_ler_separa_secoes_licoes_e_treinos(self):
        r = relatorios.ler(RELATORIO)
        self.assertTrue(r["titulo"].startswith("Relatório — teste"))
        self.assertEqual([s["titulo"] for s in r["secoes"]], ["Veredito"])
        self.assertEqual([l["titulo"] for l in r["licoes"]], ["Pokégear antes do Apoiador.", "Segunda lição."])
        self.assertIn("Detalhe aninhado", r["licoes"][0]["texto"])
        self.assertEqual([t["por_cartas"] for t in r["treinos"]], [False, True])
        self.assertTrue(r["treinos"][0]["alternativas"][1]["certo"])

    def test_treino_invalido_e_recusado(self):
        casos = [
            '{"partida": 1}',  # não é lista
            '[{"partida": "1", "turno": 8, "alternativas": []}]',  # tipos errados
            '[{"partida": 1, "turno": 8, "alternativas": [{"texto": "a", "certo": true, "explicacao": "b"}]}]',  # 1 alternativa
            '[{"partida": 1, "turno": 8, "alternativas": [{"texto": "a", "certo": true, "explicacao": "b"},'
            ' {"texto": "c", "certo": true, "explicacao": "d"}]}]',  # duas certas
            "[não é json",
            '[{"partida": 1, "turno": 8, "alternativas": [{"texto": "a", "certo": true, "explicacao": "b", "jogadas": ["X"]},'
            ' {"texto": "c", "certo": false, "explicacao": "d"}]}]',  # jogadas não é lista de sequências
        ]
        for bloco in casos:
            with self.assertRaises(ValueError, msg=bloco):
                relatorios.ler(f"# T\n\n## Treinos\n```json\n{bloco}\n```\n")

    def test_padroes_le_a_tabela(self):
        self.assertEqual(relatorios.ler_padroes(PADROES)[1],
                         {"padrao": "Ir em 1º", "partidas": "#2, #3", "regra": "Ir em 2º", "status": "em treino"})

    def test_mais_recente_ignora_dossies_e_rascunhos(self):
        with tempfile.TemporaryDirectory() as tmp:
            for nome in ("2026-11-11-7.md", "2026-11-12-todas.md", "dossie-2026-11-13-todas.md",
                         "2026-11-13-todas-rascunho.md", "padroes.md"):
                (Path(tmp) / nome).write_text("# x", encoding="utf-8")
            self.assertEqual(relatorios.mais_recente(tmp).name, "2026-11-12-todas.md")
            self.assertIsNone(relatorios.mais_recente(Path(tmp) / "nao-existe"))


class TestProgresso(unittest.TestCase):
    def test_xp_conta_cada_treino_certo_uma_vez_e_sequencia_conta_dias_seguidos(self):
        with tempfile.TemporaryDirectory() as tmp, closing(historico.conectar(Path(tmp) / "t.db")) as con:
            self.assertEqual(historico.progresso(con, "2026-11-13"), {"xp": 0, "sequencia": 0, "certos": []})
            historico.registrar_treino(con, "r#1", False, "2026-11-11T10:00:00")
            historico.registrar_treino(con, "r#1", True, "2026-11-12T10:00:00")
            historico.registrar_treino(con, "r#1", True, "2026-11-13T10:00:00")
            self.assertEqual(historico.progresso(con, "2026-11-13"),
                             {"xp": historico.XP_POR_TREINO, "sequencia": 3, "certos": ["r#1"]})
            # Sem treino hoje a sequência ainda vale (o dia não acabou); com um dia inteiro perdido, zera.
            self.assertEqual(historico.progresso(con, "2026-11-14")["sequencia"], 3)
            self.assertEqual(historico.progresso(con, "2026-11-15")["sequencia"], 0)


class TestServidor(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        pasta = Path(self.tmp.name)
        self.db = pasta / "teste.db"
        self.relatorios = pasta / "relatorios"
        self.relatorios.mkdir()
        (self.relatorios / "2026-11-12-teste.md").write_text(RELATORIO, encoding="utf-8")
        (self.relatorios / "padroes.md").write_text(PADROES, encoding="utf-8")
        with closing(historico.conectar(self.db)) as con:
            historico.definir_deck(con, "Kangaskhan", LISTA.read_text(encoding="utf-8"))
            historico.registrar(con, THORNS.read_text(encoding="utf-8"))
        self.srv = web.criar_servidor(self.db, porta=0, pasta_relatorios=self.relatorios)
        self.base = f"http://127.0.0.1:{self.srv.server_address[1]}"
        threading.Thread(target=self.srv.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.tmp.cleanup()

    def pedir(self, caminho, corpo=None, token=True, cabecalhos=None, bruto=None):
        """Devolve (status, corpo). corpo vira JSON; bruto manda os bytes como estão."""
        h = {"X-Token": self.srv.token} if token else {}
        dados = bruto
        if corpo is not None:
            dados = json.dumps(corpo).encode()
        if dados is not None:
            h["Content-Type"] = "application/json"
        h.update(cabecalhos or {})
        req = urllib.request.Request(self.base + caminho, data=dados, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=5) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def api(self, caminho, corpo=None, **kw):
        status, dados = self.pedir(caminho, corpo, **kw)
        return status, json.loads(dados)

    # ---------- página e segurança ----------

    def test_pagina_traz_o_token_e_cabecalhos_de_seguranca(self):
        with urllib.request.urlopen(self.base + "/", timeout=5) as r:
            html = r.read().decode()
            self.assertIn("default-src 'none'", r.headers["Content-Security-Policy"])
            self.assertEqual(r.headers["X-Content-Type-Options"], "nosniff")
        self.assertIn(self.srv.token, html)
        for arquivo in ("/app.css", "/app.js"):
            self.assertEqual(self.pedir(arquivo, token=False)[0], 200)

    def test_api_exige_token(self):
        self.assertEqual(self.api("/api/partidas", token=False)[0], 403)
        self.assertEqual(self.api("/api/partidas", token=False, cabecalhos={"X-Token": "errado"})[0], 403)

    def test_host_estranho_e_recusado(self):
        # Defesa contra DNS rebinding: um site externo apontando o próprio nome para 127.0.0.1.
        self.assertEqual(self.pedir("/", token=False, cabecalhos={"Host": "malvado.example"})[0], 403)

    def test_caminho_desconhecido_e_fora_da_pasta(self):
        for caminho in ("/nada", "/../pyproject.toml", "/app.js/../../pyproject.toml", "/api/nada"):
            self.assertEqual(self.pedir(caminho)[0], 404, caminho)

    def test_corpo_grande_demais_e_recusado(self):
        # Só o cabeçalho anuncia o tamanho: o servidor recusa sem ler o corpo.
        con = http.client.HTTPConnection("127.0.0.1", self.srv.server_address[1], timeout=5)
        con.putrequest("POST", "/api/partidas")
        for nome, valor in (("X-Token", self.srv.token), ("Content-Type", "application/json"),
                            ("Content-Length", str(historico.MAX_LOG + 1))):
            con.putheader(nome, valor)
        con.endheaders()
        r = con.getresponse()
        self.assertEqual(r.status, 413)
        self.assertIn("erro", json.loads(r.read()))
        con.close()

    def test_post_precisa_ser_json(self):
        self.assertEqual(self.api("/api/partidas", bruto=b"log=x",
                                  cabecalhos={"Content-Type": "application/x-www-form-urlencoded"})[0], 415)
        self.assertEqual(self.api("/api/partidas", bruto=b"{nao json")[0], 400)
        self.assertEqual(self.api("/api/partidas", corpo={"log": 5})[0], 400)

    # ---------- partidas ----------

    def test_listar_partidas(self):
        status, r = self.api("/api/partidas")
        self.assertEqual(status, 200)
        self.assertEqual(len(r["partidas"]), 1)
        p = r["partidas"][0]
        self.assertEqual((p["id"], p["resultado"], p["oponente"], p["arquetipo"], p["ordem"], p["prizes"]),
                         (1, "vitoria", "Oponente6", "Iron Thorns", 2, [4, 0]))
        self.assertEqual(r["deck"], "Kangaskhan (v1)")

    def test_registrar_log_novo_repetido_e_invalido(self):
        log = ALAKAZAM.read_text(encoding="utf-8")
        status, r = self.api("/api/partidas", corpo={"log": log})
        self.assertEqual((status, r["nova"], r["partida"]["id"], r["partida"]["resultado"]), (201, True, 2, "derrota"))
        status, r = self.api("/api/partidas", corpo={"log": log})
        self.assertEqual((status, r["nova"], r["partida"]["id"]), (200, False, 2))
        status, r = self.api("/api/partidas", corpo={"log": "isto não é um log"})
        self.assertEqual(status, 400)
        self.assertIn("erro", r)
        self.assertEqual(len(self.api("/api/partidas")[1]["partidas"]), 2)

    def test_estado_do_turno(self):
        status, r = self.api("/api/partidas/1/estado?turno=8")
        self.assertEqual(status, 200)
        (f,) = r["turnos"]
        self.assertEqual(f["turno"], 8)
        self.assertEqual(f["eu"]["mao"]["Pokégear 3.0"], 1)
        self.assertEqual(f["oponente"]["mao_n"], 3)
        self.assertEqual(f["estadio"], "Legendary Pyroduct")
        self.assertGreater(len(self.api("/api/partidas/1/estado")[1]["turnos"]), 3)
        self.assertEqual(self.api("/api/partidas/99/estado")[0], 404)
        self.assertEqual(self.api("/api/partidas/1/estado?turno=abc")[0], 400)

    def test_painel(self):
        r = self.api("/api/painel")[1]
        self.assertEqual((r["partidas"], r["vitorias"], r["derrotas"]), (1, 1, 0))
        self.assertEqual(r["segundo"], {"vitorias": 1, "derrotas": 0})
        self.assertEqual(r["matchups"], [{"arquetipo": "Iron Thorns", "vitorias": 1, "derrotas": 0}])

    def test_chance(self):
        status, r = self.api("/api/chance?N=40&K=2&n=7")
        self.assertEqual(status, 200)
        self.assertAlmostEqual(r["pelo_menos"], 0.323, places=3)
        self.assertEqual(len(r["exatamente"]), 3)
        for ruim in ("?N=a&K=2&n=7", "?N=10&K=11&n=1", "?N=40&K=2"):
            self.assertEqual(self.api("/api/chance" + ruim)[0], 400, ruim)

    # ---------- relatórios, padrões, treinos e progresso ----------

    def test_relatorio_e_padroes(self):
        r = self.api("/api/relatorios")[1]
        self.assertEqual(r["arquivo"], "2026-11-12-teste.md")
        self.assertEqual(len(r["licoes"]), 2)
        self.assertNotIn("treinos", r)  # as respostas não vão junto do relatório
        self.assertEqual(len(self.api("/api/padroes")[1]["padroes"]), 2)

    def test_sem_relatorio_a_pagina_ainda_funciona(self):
        for f in self.relatorios.iterdir():
            f.unlink()
        self.assertEqual(self.api("/api/relatorios"), (200, {"arquivo": None}))
        self.assertEqual(self.api("/api/padroes"), (200, {"padroes": []}))
        self.assertEqual(self.api("/api/treinos")[1]["treinos"], [])

    def test_treino_vem_com_o_estado_do_turno_e_sem_o_gabarito(self):
        t, cartas = self.api("/api/treinos")[1]["treinos"]
        self.assertEqual((t["id"], t["partida"], t["turno"], t["licao"]), ("2026-11-12-teste#1", 1, 8, 1))
        self.assertEqual((t["modo"], cartas["modo"], cartas["alternativas"]), ("escolha", "cartas", []))
        self.assertEqual((t["tipos"]["Pokégear 3.0"], t["tipos"]["Crustle"], t["tipos"]["Iron Thorns ex"],
                          t["tipos"]["Legendary Pyroduct"], t["tipos"]["Mist Energy"]),
                         ("item", "pokemon", "pokemon", "estadio", "energia"))
        self.assertEqual(t["estado"]["eu"]["mao"]["Pokégear 3.0"], 1)
        self.assertEqual(t["arquetipo"], "Iron Thorns")
        self.assertEqual(t["alternativas"], ["Petrel direto.", "Pokégear primeiro."])

    def test_treino_de_partida_que_nao_existe_vira_aviso(self):
        (self.relatorios / "2026-11-12-teste.md").write_text(
            RELATORIO.replace('"partida": 1', '"partida": 42'), encoding="utf-8")
        r = self.api("/api/treinos")[1]
        self.assertEqual(r["treinos"], [])
        self.assertIn("42", r["aviso"])

    def test_treino_por_cartas_reconhece_a_linha_pela_sequencia(self):
        def jogar(*cartas):
            return self.api("/api/treinos/responder", corpo={"treino": "2026-11-12-teste#2", "jogadas": list(cartas)})[1]
        r = jogar("Festival Grounds", "Team Rocket's Petrel")
        self.assertEqual((r["analisada"], r["escolhida"], r["acertou"], r["certa"]), (True, 0, False, 1))
        self.assertEqual(r["textos"][1], "Grounds e Pokégear.")
        self.assertEqual(jogar("Team Rocket's Petrel", "Festival Grounds")["escolhida"], 0)  # outra ordem aceita
        self.assertEqual(jogar("Team Rocket's Petrel")["escolhida"], 2)
        # Seguiu a linha certa e jogou mais uma carta depois: ainda é a linha certa.
        r = jogar("Festival Grounds", "Pokégear 3.0", "Team Rocket's Petrel")
        self.assertEqual((r["escolhida"], r["acertou"], r["progresso"]["xp"]), (1, True, historico.XP_POR_TREINO))
        # Linha que o conselho não analisou: sem veredito, sem gabarito e sem contar como tentativa.
        r = jogar("Boss's Orders")
        self.assertEqual(r["analisada"], False)
        self.assertNotIn("explicacoes", r)
        for ruim in ({"jogadas": []}, {"jogadas": "Pokégear 3.0"}, {"jogadas": [1]}, {"alternativa": 1}):
            self.assertEqual(self.api("/api/treinos/responder", corpo={"treino": "2026-11-12-teste#2", **ruim})[0], 400, ruim)

    def test_treino_por_cartas_com_carta_fora_da_mao_vira_aviso(self):
        arquivo = self.relatorios / "2026-11-12-teste.md"
        arquivo.write_text(RELATORIO.replace('[["Team Rocket\'s Petrel"]]', '[["Ultra Ball"]]'), encoding="utf-8")
        r = self.api("/api/treinos")[1]
        self.assertEqual(len(r["treinos"]), 1)
        self.assertIn("não está na mão", r["aviso"])

    def test_responder_treino_da_xp_so_no_primeiro_acerto(self):
        self.assertEqual(self.api("/api/progresso")[1]["xp"], 0)
        status, r = self.api("/api/treinos/responder", corpo={"treino": "2026-11-12-teste#1", "alternativa": 0})
        self.assertEqual((status, r["acertou"], r["certa"], r["progresso"]["xp"]), (200, False, 1, 0))
        self.assertEqual(r["explicacoes"], ["Perde a janela.", "32,3% de vencer."])
        for _ in range(2):
            r = self.api("/api/treinos/responder", corpo={"treino": "2026-11-12-teste#1", "alternativa": 1})[1]
        self.assertTrue(r["acertou"])
        self.assertEqual(r["progresso"]["xp"], historico.XP_POR_TREINO)
        self.assertEqual(r["progresso"]["sequencia"], 1)
        for ruim in ({"treino": "nao-existe#1", "alternativa": 0}, {"treino": "2026-11-12-teste#1", "alternativa": 9},
                     {"treino": 3, "alternativa": 0}, {"treino": "2026-11-12-teste#1", "alternativa": True}):
            self.assertEqual(self.api("/api/treinos/responder", corpo=ruim)[0], 400, ruim)


if __name__ == "__main__":
    unittest.main()
