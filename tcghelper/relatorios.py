"""Leitura dos relatórios do conselho (relatorios/*.md) para o site.

O relatório é Markdown escrito pelo conselho no template da skill `analisar`. Aqui ele vira dados:
seções, as lições e os treinos. Os treinos vêm de um bloco JSON na seção "## Treinos":

    [{"partida": 4, "turno": 8, "licao": 1, "contexto": "…",
      "alternativas": [{"texto": "…", "certo": false, "explicacao": "…",
                        "jogadas": [["Festival Grounds", "Pokégear 3.0"]]}, …]}]

"jogadas" é opcional: as sequências de cartas jogadas da mão que contam como aquela alternativa. Quando
todas as alternativas têm "jogadas", o site deixa o jogador montar a linha tocando nas cartas, em vez de
mostrar as alternativas.

"buscas" (opcional, no treino) descreve cartas que olham o topo do deck, como o Pokégear 3.0:

    "buscas": [{"carta": "Pokégear 3.0", "olha": 7, "pega": "apoiador", "ramos": [
        {"se": "A Hilda está nas 7 cartas", "carta": "Hilda", "melhor": "Hilda → Growing Grass…"},
        {"se": "A Hilda não está", "melhor": "Petrel → Hilda"}]}]

Quando o jogador põe a carta na linha, o site sorteia as cartas vistas entre as que ele não conhecia
(simulação, não a partida real). Depois da resposta, mostra cada ramo com a chance (calculada pelo
servidor) e a melhor jogada nele. "discutivel" e "estilos" (opcionais, no treino): quando há mais de uma linha razoável, o conselho marca
"discutivel": true e escreve o que cada time faria, {"faisca": "…", "aurora": "…"} (Faísca: pressão e
velocidade; Aurora: paciência e controle). O veredito não muda com o time; o site só mostra o comentário
do líder depois da resposta.

O ramo sem "carta" é o "nenhuma das anteriores". "pega" (opcional) é o tipo de carta que a busca deixa
pôr na mão (o Pokégear só pega Apoiador), como em regras.tipo_da_carta.

O arquivo é escrito por agentes, então o bloco é validado como entrada não confiável (tipos e limites).
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA_PADRAO = RAIZ / "relatorios"

NOME_RELATORIO = re.compile(r"^\d{4}-\d{2}-\d{2}-.+\.md$")
BLOCO_JSON = re.compile(r"```json\s*\n(.*?)\n```", re.S)
MAX_TREINOS, MAX_TEXTO = 30, 1500
TIPOS_DE_CARTA = {"pokemon", "apoiador", "item", "ferramenta", "estadio", "energia"}  # os de regras.tipo_da_carta


def todos(pasta=PASTA_PADRAO):
    """Caminhos dos relatórios, do mais velho ao mais novo. Dossiês, rascunhos e padroes.md não são relatórios."""
    pasta = Path(pasta)
    if not pasta.is_dir():
        return []
    candidatos = [f for f in pasta.iterdir()
                  if NOME_RELATORIO.match(f.name) and not f.name.endswith("-rascunho.md")]
    # A data vem do nome; no mesmo dia, vale o arquivo gravado por último.
    return sorted(candidatos, key=lambda f: (f.name[:10], f.stat().st_mtime))


def mais_recente(pasta=PASTA_PADRAO):
    """Caminho do relatório mais novo, ou None."""
    return (todos(pasta) or [None])[-1]


def _partes(texto, marcador):
    """Divide o texto em (título, corpo) a cada linha que começa com o marcador ('## ' ou '### ')."""
    partes, titulo, corpo = [], None, []
    for linha in texto.splitlines():
        if linha.startswith(marcador):
            if titulo is not None:
                partes.append((titulo, "\n".join(corpo).strip()))
            titulo, corpo = linha[len(marcador):].strip(), []
        elif titulo is not None:
            corpo.append(linha)
    if titulo is not None:
        partes.append((titulo, "\n".join(corpo).strip()))
    return partes


def ler(texto):
    """Markdown do relatório → {titulo, secoes, licoes, treinos, revisao}.

    Levanta ValueError se o bloco de treinos for inválido. revisao: ver ler_revisao.
    """
    titulo = next((l[2:].strip() for l in texto.splitlines() if l.startswith("# ")), "")
    secoes, licoes, treinos, revisao = [], [], [], []
    for nome, corpo in _partes(texto, "## "):
        if nome.lower().startswith("revisão detalhada"):
            revisao = ler_revisao(corpo)
        if nome.lower() == "treinos":
            treinos = _validar_treinos(corpo)
        elif "lições" in nome.lower() and "### " in corpo:
            licoes = [{"titulo": re.sub(r"^\d+\.\s*", "", t), "texto": c} for t, c in _partes(corpo, "### ")]
        else:
            secoes.append({"titulo": nome, "texto": corpo})
    return {"titulo": titulo, "secoes": secoes, "licoes": licoes, "treinos": treinos, "revisao": revisao}


# ---------- revisão turno a turno (estilo Chess.com) ----------
# Selos, do rótulo do item ("T6, erro claro"). A ordem importa: "decisão boa com resultado ruim" não é "boa";
# "erro de margem pequena" é imprecisão, não erro.
SELOS = (("boa_azar", ("resultado ruim",)), ("imprecisao", ("pequen", "margem", "imprecis")),
         ("discutivel", ("discutível", "discutivel")), ("erro", ("erro",)), ("pergunta", ("pergunta",)),
         ("boa", ("boa", "ótima", "certa")))
CABECA_PARTIDA = re.compile(r"^\*\*#(\d{1,6})\b\s*(.*?)\*\*\s*$")
ITEM = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
TURNOS = re.compile(r"\bT(\d{1,3})(?:\s*[–-]\s*T?(\d{1,3}))?")


def _selo(rotulo):
    r = rotulo.lower()
    return next((selo for selo, pistas in SELOS if any(p in r for p in pistas)), "neutro")


def ler_revisao(corpo):
    """Seção "Revisão detalhada das decisões" → [{partida, titulo, decisoes: [{turnos, selo, rotulo, texto}]}].

    Formato do conselho: um cabeçalho "**#9 vs … (…)**" por partida e itens "- **T6, erro claro:** texto",
    com sublinhas recuadas. turnos = [início, fim] (fim = início quando é um turno só). Linha fora do
    formato vira item de selo "neutro", nunca erro: o texto é escrito por agentes.
    """
    partidas = []
    for linha in corpo.splitlines():
        if not linha.strip():
            continue
        cab = CABECA_PARTIDA.match(linha.strip())
        if cab:
            partidas.append({"partida": int(cab[1]), "titulo": cab[2].strip(), "decisoes": []})
            continue
        if not partidas:
            continue
        decisoes = partidas[-1]["decisoes"]
        item = ITEM.match(linha)
        if item:
            t = TURNOS.search(item[1])
            turnos = [int(t[1]), int(t[2] or t[1])] if t else None
            decisoes.append({"turnos": turnos, "selo": _selo(item[1]), "rotulo": item[1].strip(), "texto": item[2].strip()})
        elif decisoes and linha.startswith((" ", "\t")):
            decisoes[-1]["texto"] = (decisoes[-1]["texto"] + "\n" + linha.strip()).strip()
        else:
            decisoes.append({"turnos": None, "selo": "neutro", "rotulo": "", "texto": linha.strip().removeprefix("- ")})
    return partidas


def _texto(valor, o_que):
    if not isinstance(valor, str) or not valor.strip() or len(valor) > MAX_TEXTO:
        raise ValueError(f"treino: {o_que} precisa ser um texto de até {MAX_TEXTO} caracteres.")
    return valor.strip()


def _inteiro(valor, o_que):
    # bool é subclasse de int em Python; "true" não é um número de partida.
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < 1:
        raise ValueError(f"treino: {o_que} precisa ser um número inteiro positivo.")
    return valor


def _jogadas(valor):
    """[[carta, …], …]: de 1 a 6 sequências, cada uma com 1 a 12 nomes de carta."""
    ok = (isinstance(valor, list) and 1 <= len(valor) <= 6 and all(
        isinstance(seq, list) and 1 <= len(seq) <= 12
        and all(isinstance(c, str) and 0 < len(c) <= 80 for c in seq) for seq in valor))
    if not ok:
        raise ValueError('treino: "jogadas" é uma lista de sequências de nomes de carta, como [["Carta A", "Carta B"]].')
    return valor


def _buscas(valor):
    """Valida "buscas": de 1 a 3 cartas de busca, cada uma com de 2 a 4 ramos (ver o topo do módulo)."""
    erro = ValueError('treino: "buscas" é uma lista de {"carta", "olha", "ramos": [{"se", "melhor", "carta"?}]}.')
    if not isinstance(valor, list) or not 1 <= len(valor) <= 3:
        raise erro
    buscas = []
    for b in valor:
        if not isinstance(b, dict) or not isinstance(b.get("ramos"), list) or not 2 <= len(b["ramos"]) <= 4:
            raise erro
        olha = b.get("olha")
        if not isinstance(olha, int) or isinstance(olha, bool) or not 1 <= olha <= 20:
            raise erro
        ramos = []
        for r in b["ramos"]:
            if not isinstance(r, dict) or ("carta" in r and not (isinstance(r["carta"], str) and 0 < len(r["carta"]) <= 80)):
                raise erro
            ramos.append({"se": _texto(r.get("se"), "se do ramo"), "melhor": _texto(r.get("melhor"), "melhor do ramo"),
                          "carta": r.get("carta")})
        if sum(r["carta"] is None for r in ramos) != 1:
            raise ValueError('treino: cada busca tem exatamente um ramo sem "carta" (o "nenhuma das anteriores").')
        pega = b.get("pega")
        if pega is not None and pega not in TIPOS_DE_CARTA:
            raise ValueError(f'treino: "pega" é um destes tipos: {", ".join(sorted(TIPOS_DE_CARTA))}.')
        buscas.append({"carta": _texto(b.get("carta"), "carta da busca"), "olha": olha, "pega": pega, "ramos": ramos})
    return buscas


def _estilos(t):
    """(discutivel, estilos): estilos é {"faisca", "aurora"} e só existe em treino discutível."""
    discutivel = t.get("discutivel", False)
    if not isinstance(discutivel, bool):
        raise ValueError('treino: "discutivel" é true ou false.')
    estilos = t.get("estilos")
    if estilos is None:
        if discutivel:
            raise ValueError('treino: um treino "discutivel" traz "estilos": {"faisca": "…", "aurora": "…"}.')
        return False, None
    if not discutivel or not isinstance(estilos, dict) or set(estilos) != {"faisca", "aurora"}:
        raise ValueError('treino: "estilos" ({"faisca", "aurora"}) só vale com "discutivel": true.')
    return True, {k: _texto(v, f"estilo {k}") for k, v in estilos.items()}


def _validar_treinos(corpo):
    m = BLOCO_JSON.search(corpo)
    if not m:
        raise ValueError("treinos: a seção não tem um bloco ```json.")
    try:
        bruto = json.loads(m[1])
    except json.JSONDecodeError as e:
        raise ValueError(f"treinos: JSON inválido ({e.msg}, linha {e.lineno}).") from None
    if not isinstance(bruto, list) or len(bruto) > MAX_TREINOS:
        raise ValueError(f"treinos: o bloco precisa ser uma lista de até {MAX_TREINOS} exercícios.")
    treinos = []
    for t in bruto:
        if not isinstance(t, dict):
            raise ValueError("treino: cada exercício precisa ser um objeto.")
        alts = t.get("alternativas")
        if not isinstance(alts, list) or not 2 <= len(alts) <= 4 or not all(isinstance(a, dict) for a in alts):
            raise ValueError("treino: são de 2 a 4 alternativas.")
        if [a.get("certo") for a in alts].count(True) != 1 or not all(isinstance(a.get("certo"), bool) for a in alts):
            raise ValueError("treino: exatamente uma alternativa tem \"certo\": true.")
        treinos.append({
            "partida": _inteiro(t.get("partida"), "partida"),
            "turno": _inteiro(t.get("turno"), "turno"),
            "licao": _inteiro(t["licao"], "licao") if "licao" in t else None,
            "contexto": _texto(t["contexto"], "contexto") if "contexto" in t else "",
            "alternativas": [{"texto": _texto(a.get("texto"), "texto da alternativa"), "certo": a["certo"],
                              "explicacao": _texto(a.get("explicacao"), "explicacao"),
                              "jogadas": _jogadas(a["jogadas"]) if "jogadas" in a else None} for a in alts],
            "buscas": _buscas(t["buscas"]) if "buscas" in t else [],
        })
        treinos[-1]["discutivel"], treinos[-1]["estilos"] = _estilos(t)
        # Só é treino por cartas se todas as alternativas tiverem sequências; misturado, vale a múltipla escolha.
        treinos[-1]["por_cartas"] = all(a["jogadas"] for a in treinos[-1]["alternativas"])
    return treinos


def ler_padroes(texto):
    """Tabela de relatorios/padroes.md → [{padrao, partidas, regra, status}]."""
    padroes = []
    for linha in texto.splitlines():
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        if not linha.lstrip().startswith("|") or len(celulas) != 4:
            continue
        if celulas[0] == "Padrão" or set(celulas[0]) <= set("-: "):  # cabeçalho e linha de traços
            continue
        padroes.append(dict(zip(("padrao", "partidas", "regra", "status"), celulas)))
    return padroes
