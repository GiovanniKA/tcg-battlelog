"""Site local "Professor de Bolso": servidor HTTP da biblioteca padrão com uma API JSON.

Segurança (o site lê e grava o histórico do jogador, então só a própria página pode falar com ele):
- escuta só em 127.0.0.1;
- recusa pedidos cujo cabeçalho Host não seja o próprio endereço (defesa contra DNS rebinding);
- a API exige um token gerado na inicialização, entregue dentro da página; outro site aberto no
  navegador não consegue ler a página (política de mesma origem), logo não consegue o token;
- POST só com JSON e com corpo limitado a historico.MAX_LOG bytes;
- os arquivos servidos vêm de uma tabela fixa: nenhum caminho do navegador chega ao disco;
- o gabarito dos treinos só sai do servidor depois da resposta do jogador.
"""

import hmac
import json
import re
import secrets
import sqlite3
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from . import analise, estado, historico, regras, relatorios
from .probabilidade import exatamente, pelo_menos

SITE = Path(__file__).resolve().parent / "site"
ESTATICOS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.css": ("app.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}
PORTA_PADRAO = 8765
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; "
       "base-uri 'none'; form-action 'none'; frame-ancestors 'none'")


class ErroHTTP(Exception):
    """Erro de pedido: vira uma resposta JSON curta {"erro": mensagem} com o status dado."""

    def __init__(self, status, mensagem):
        super().__init__(mensagem)
        self.status, self.mensagem = status, mensagem


# ---------- auxiliares ----------

def _nome_deck(d):
    return f"{d[1]} (v{d[4]})" if d else None


def _partida(con, i, data, p, arquetipos):
    return {
        "id": i, "data": data[:10], "resultado": p.resultado, "oponente": p.oponente,
        "arquetipo": analise.arquetipo(p.pokemon_oponente, arquetipos),
        "ordem": 1 if p.comecou == p.eu else 2,
        "prizes": [p.prizes.get(p.eu, 0), p.prizes.get(p.oponente, 0)],
        "turnos": p.turnos, "motivo": p.motivo, "deck": _nome_deck(historico.deck_da_partida(con, i)),
    }


def _achar_partida(con, pid):
    for i, data, p in historico.listar(con):
        if i == pid:
            return data, p
    raise ErroHTTP(404, f"Partida {pid} não encontrada.")


def _fotos(con, pid, p):
    """O que o jogador sabia no início de cada turno seu, como dados."""
    d = historico.deck_da_partida(con, pid) or historico.deck_atual(con)
    return [{
        "turno": f.turno, "eu": f.eu, "oponente": f.oponente,
        "estadio": f.oponente["estadio"] or f.eu["estadio"],
        "desconhecidas": dict(f.desconhecidas), "aviso": f.aviso,
    } for f in estado.reconstruir(p.log, analise.ler_lista(d[2]) if d else {})]


def _tipos(con, pid, p, foto):
    """{carta: tipo} das cartas visíveis no turno, para o site desenhar cada uma (ver regras.tipo_da_carta)."""
    d = historico.deck_da_partida(con, pid) or historico.deck_atual(con)
    pokemon = regras.pokemon_da_lista(d[2]) if d else set()
    pokemon |= set(p.pokemon_oponente) | {foto[lado]["ativo"] for lado in ("eu", "oponente")}
    nomes = set(foto["eu"]["mao"]) | set(foto["eu"]["campo"]) | set(foto["oponente"]["campo"]) | {foto["estadio"]}
    return {n: regras.tipo_da_carta(n, pokemon) for n in nomes if n}


def _linha_escolhida(alternativas, jogadas):
    """Índice da alternativa que corresponde à sequência de cartas do jogador, ou None.

    Vale primeiro a sequência idêntica; depois, a alternativa cuja sequência mais longa é o começo da
    linha do jogador (ele seguiu aquela linha e jogou mais cartas depois).
    """
    melhor, tamanho = None, 0
    for i, a in enumerate(alternativas):
        for seq in a["jogadas"]:
            if seq == jogadas:
                return i
            if len(seq) > tamanho and jogadas[:len(seq)] == seq:
                melhor, tamanho = i, len(seq)
    return melhor


def _inteiro(valores, nome):
    try:
        return int(valores[nome][0])
    except (KeyError, ValueError):
        raise ErroHTTP(400, f"{nome} precisa ser um número inteiro.") from None


def _relatorio(pasta):
    """(nome do arquivo sem .md, relatório lido) do mais recente, ou (None, None)."""
    caminho = relatorios.mais_recente(pasta)
    if not caminho:
        return None, None
    return caminho.stem, relatorios.ler(caminho.read_text(encoding="utf-8"))


def _treinos(pasta):
    """[(id, treino)] do relatório mais recente. O id é estável: relatório#posição."""
    nome, r = _relatorio(pasta)
    return [(f"{nome}#{n}", t) for n, t in enumerate(r["treinos"], 1)] if r else []


# ---------- endpoints ----------

def get_partidas(con, srv, consulta):
    arquetipos = analise.ler_arquetipos()
    return {"partidas": [_partida(con, i, data, p, arquetipos) for i, data, p in historico.listar(con)],
            "deck": _nome_deck(historico.deck_atual(con))}


def post_partidas(con, srv, corpo):
    log = corpo.get("log")
    if not isinstance(log, str):
        raise ErroHTTP(400, "Envie o Battle Log no campo \"log\".")
    try:
        p, nova = historico.registrar(con, log)
    except ValueError as e:
        raise ErroHTTP(400, f"Não parece um Battle Log do Live: {e}") from None
    pid = historico.id_do_log(con, log)
    data, _ = _achar_partida(con, pid)
    avisos, atual = [], historico.deck_atual(con)
    if not atual:
        avisos.append("Nenhum deck definido: a partida ficou sem deck.")
    elif fora := sorted(p.cartas_vistas - set(analise.ler_lista(atual[2]))):
        avisos.append(f"Cartas fora da lista do deck atual: {', '.join(fora)}.")
    return (201 if nova else 200), {"nova": nova, "avisos": avisos,
                                    "partida": _partida(con, pid, data, p, analise.ler_arquetipos())}


def get_estado(con, srv, consulta, pid):
    _, p = _achar_partida(con, int(pid))
    fotos = _fotos(con, int(pid), p)
    if "turno" in consulta:
        turno = _inteiro(consulta, "turno")
        fotos = [f for f in fotos if f["turno"] == turno]
    return {"partida": int(pid), "eu": p.eu, "oponente": p.oponente, "turnos": fotos}


def get_painel(con, srv, consulta):
    return analise.numeros([p for _, _, p in historico.listar(con)], analise.ler_arquetipos())


def get_chance(con, srv, consulta):
    N, K, n = (_inteiro(consulta, nome) for nome in "NKn")
    try:
        return {"pelo_menos": pelo_menos(N, K, n),
                "exatamente": [exatamente(N, K, n, k) for k in range(min(K, n) + 1)]}
    except ValueError as e:
        raise ErroHTTP(400, str(e)) from None


def get_relatorios(con, srv, consulta):
    try:
        nome, r = _relatorio(srv.pasta_relatorios)
    except ValueError:
        # Bloco de treinos inválido: o relatório ainda é mostrado; o aviso sai em /api/treinos.
        caminho = relatorios.mais_recente(srv.pasta_relatorios)
        texto = caminho.read_text(encoding="utf-8").split("\n## Treinos")[0]
        nome, r = caminho.stem, relatorios.ler(texto)
    if not r:
        return {"arquivo": None}
    return {"arquivo": nome + ".md", "titulo": r["titulo"], "secoes": r["secoes"], "licoes": r["licoes"]}


def get_padroes(con, srv, consulta):
    arquivo = Path(srv.pasta_relatorios) / "padroes.md"
    return {"padroes": relatorios.ler_padroes(arquivo.read_text(encoding="utf-8")) if arquivo.is_file() else []}


def get_treinos(con, srv, consulta):
    try:
        treinos = _treinos(srv.pasta_relatorios)
    except ValueError as e:
        return {"treinos": [], "aviso": str(e)}
    arquetipos, prontos, faltam = analise.ler_arquetipos(), [], []
    partidas = {i: p for i, _, p in historico.listar(con)}
    for tid, t in treinos:
        p = partidas.get(t["partida"])
        foto = next((f for f in _fotos(con, t["partida"], p) if f["turno"] == t["turno"]), None) if p else None
        if not foto:
            faltam.append(f"#{t['partida']} T{t['turno']}")
            continue
        mao = foto["eu"]["mao"]
        if t["por_cartas"] and any(seq.count(c) > mao.get(c, 0)
                                   for a in t["alternativas"] for seq in a["jogadas"] for c in seq):
            faltam.append(f"#{t['partida']} T{t['turno']} (jogada com carta que não está na mão)")
            continue
        prontos.append({
            "id": tid, "partida": t["partida"], "turno": t["turno"], "licao": t["licao"], "contexto": t["contexto"],
            "eu": p.eu, "oponente": p.oponente, "arquetipo": analise.arquetipo(p.pokemon_oponente, arquetipos),
            "estado": foto, "tipos": _tipos(con, t["partida"], p, foto),
            # Sem o gabarito. No treino por cartas nem os textos vão: o jogador monta a linha sozinho.
            "modo": "cartas" if t["por_cartas"] else "escolha",
            "alternativas": [] if t["por_cartas"] else [a["texto"] for a in t["alternativas"]],
        })
    r = {"treinos": prontos}
    if faltam:
        r["aviso"] = f"Treinos sem partida ou turno no histórico: {', '.join(faltam)}."
    return r


def post_responder(con, srv, corpo):
    tid = corpo.get("treino")
    try:
        treino = dict(_treinos(srv.pasta_relatorios)).get(tid) if isinstance(tid, str) else None
    except ValueError as e:
        raise ErroHTTP(400, str(e)) from None
    if not treino:
        raise ErroHTTP(400, "Treino não encontrado.")
    alts = treino["alternativas"]
    if treino["por_cartas"]:
        jogadas = corpo.get("jogadas")
        if (not isinstance(jogadas, list) or not 1 <= len(jogadas) <= 12
                or not all(isinstance(c, str) and len(c) <= 80 for c in jogadas)):
            raise ErroHTTP(400, "Envie em \"jogadas\" de 1 a 12 nomes de carta, na ordem em que foram jogadas.")
        escolha = _linha_escolhida(alts, jogadas)
        if escolha is None:
            # Linha que o conselho não analisou: não há veredito honesto para dar, e nada é gravado.
            return 200, {"analisada": False, "progresso": historico.progresso(con)}
    else:
        escolha = corpo.get("alternativa")
        if not isinstance(escolha, int) or isinstance(escolha, bool) or not 0 <= escolha < len(alts):
            raise ErroHTTP(400, "Alternativa inválida.")
    historico.registrar_treino(con, tid, alts[escolha]["certo"])
    return 200, {"analisada": True, "escolhida": escolha, "acertou": alts[escolha]["certo"],
                 "certa": [a["certo"] for a in alts].index(True),
                 "textos": [a["texto"] for a in alts], "explicacoes": [a["explicacao"] for a in alts],
                 "progresso": historico.progresso(con)}


def get_progresso(con, srv, consulta):
    return historico.progresso(con)


ROTAS = [
    ("GET", re.compile(r"/api/partidas"), get_partidas),
    ("POST", re.compile(r"/api/partidas"), post_partidas),
    ("GET", re.compile(r"/api/partidas/(\d{1,9})/estado"), get_estado),
    ("GET", re.compile(r"/api/painel"), get_painel),
    ("GET", re.compile(r"/api/chance"), get_chance),
    ("GET", re.compile(r"/api/relatorios"), get_relatorios),
    ("GET", re.compile(r"/api/padroes"), get_padroes),
    ("GET", re.compile(r"/api/treinos"), get_treinos),
    ("POST", re.compile(r"/api/treinos/responder"), post_responder),
    ("GET", re.compile(r"/api/progresso"), get_progresso),
]


# ---------- servidor ----------

class Pedido(BaseHTTPRequestHandler):
    server_version = "tcghelper"

    def log_message(self, *args):  # sem ruído no terminal; erros de pedido já viram resposta JSON
        pass

    def _responder(self, status, corpo, tipo="application/json; charset=utf-8"):
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", CSP)
        self.end_headers()
        self.wfile.write(corpo)

    def _json(self, status, dados):
        self._responder(status, json.dumps(dados, ensure_ascii=False).encode())

    def _corpo_json(self):
        if self.headers.get_content_type() != "application/json":
            raise ErroHTTP(415, "Envie JSON (Content-Type: application/json).")
        try:
            tamanho = int(self.headers.get("Content-Length", ""))
        except ValueError:
            raise ErroHTTP(411, "Falta o tamanho do corpo (Content-Length).") from None
        if tamanho > historico.MAX_LOG:
            self.close_connection = True  # o corpo não é lido; a conexão não pode ser reaproveitada
            raise ErroHTTP(413, f"Texto grande demais (máximo {historico.MAX_LOG} bytes).")
        try:
            corpo = json.loads(self.rfile.read(max(tamanho, 0)))
        except (ValueError, UnicodeDecodeError):
            raise ErroHTTP(400, "JSON inválido.") from None
        if not isinstance(corpo, dict):
            raise ErroHTTP(400, "O corpo precisa ser um objeto JSON.")
        return corpo

    def _atender(self, metodo):
        srv = self.server
        try:
            porta = srv.server_address[1]
            if self.headers.get("Host") not in (f"127.0.0.1:{porta}", f"localhost:{porta}"):
                raise ErroHTTP(403, "Host não permitido.")
            url = urlsplit(self.path)
            if metodo == "GET" and url.path in ESTATICOS:
                arquivo, tipo = ESTATICOS[url.path]
                corpo = (SITE / arquivo).read_bytes()
                if arquivo == "index.html":
                    corpo = corpo.replace(b"{{TOKEN}}", srv.token.encode())
                return self._responder(200, corpo, tipo)
            for m, padrao, funcao in ROTAS:
                achou = padrao.fullmatch(url.path)
                if m != metodo or not achou:
                    continue
                if not hmac.compare_digest(self.headers.get("X-Token", "").encode(), srv.token.encode()):
                    raise ErroHTTP(403, "Token ausente ou inválido. Recarregue a página.")
                entrada = self._corpo_json() if metodo == "POST" else parse_qs(url.query)
                with closing(historico.conectar(srv.caminho_db)) as con:
                    r = funcao(con, srv, entrada, *achou.groups())
                status, dados = r if isinstance(r, tuple) else (200, r)
                return self._json(status, dados)
            raise ErroHTTP(404, "Não encontrado.")
        except ErroHTTP as e:
            self._json(e.status, {"erro": e.mensagem})
        except (sqlite3.Error, OSError) as e:
            self._json(500, {"erro": f"Erro ao ler os dados: {e}"})

    def do_GET(self):
        self._atender("GET")

    def do_POST(self):
        self._atender("POST")


def criar_servidor(caminho_db=historico.DB_PADRAO, porta=PORTA_PADRAO, pasta_relatorios=relatorios.PASTA_PADRAO):
    """Servidor pronto para serve_forever(). porta=0 escolhe uma porta livre (testes)."""
    srv = ThreadingHTTPServer(("127.0.0.1", porta), Pedido)
    srv.daemon_threads = True
    srv.token = secrets.token_urlsafe(32)
    srv.caminho_db, srv.pasta_relatorios = caminho_db, pasta_relatorios
    return srv
