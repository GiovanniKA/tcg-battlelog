"""Site local "Professor de Bolso": servidor HTTP da biblioteca padrão com uma API JSON.

Segurança (o site lê e grava o histórico do jogador, então só a própria página pode falar com ele):
- escuta só em 127.0.0.1;
- recusa pedidos cujo cabeçalho Host não seja o próprio endereço (defesa contra DNS rebinding);
- a API exige um token gerado na inicialização, entregue dentro da página; outro site aberto no
  navegador não consegue ler a página (política de mesma origem), logo não consegue o token;
- POST só com JSON e com corpo limitado a historico.MAX_LOG bytes;
- os arquivos servidos vêm de uma tabela fixa: nenhum caminho do navegador chega ao disco;
- a imagem de uma carta só sai de dados/cartas/ com o nome validado; se faltar, o servidor a baixa uma
  vez de um endereço fixo (Limitless), confere tamanho e assinatura PNG e guarda. A página nunca fala com
  sites de fora (a CSP continua só 'self');
- o gabarito dos treinos só sai do servidor depois da resposta do jogador.
"""

import hmac
from html import escape
import json
import re
import secrets
import sqlite3
import textwrap
import urllib.request
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from . import analise, estado, historico, regras, relatorios
from .probabilidade import exatamente, pelo_menos

SITE = Path(__file__).resolve().parent / "site"
ESTATICOS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.css": ("app.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
    "/escuro.css": ("escuro.css", "text/css; charset=utf-8"),
    "/personagens.svg": ("personagens.svg", "image/svg+xml"),
}
PORTA_PADRAO = 8765
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; "
       "base-uri 'none'; form-action 'none'; frame-ancestors 'none'")


# ---------- imagens das cartas ----------
PASTA_IMAGENS = Path(historico.DB_PADRAO).parent / "cartas"
IMPRESSOES = regras.CARTAS / "impressoes.txt"
MAX_IMAGEM = 3_000_000
PNG = b"\x89PNG\r\n\x1a\n"
ENDERECO_IMAGEM = "https://limitlesstcg.nyc3.cdn.digitaloceanspaces.com/tpci/{c}/{c}_{n:03d}_R_EN.png"
# Energias Básicas: a impressão de referência é a da coleção SVE (1 Grama, 2 Fogo… 8 Metal).
ENERGIAS_BASICAS = {"Grass": 1, "Fire": 2, "Water": 3, "Lightning": 4, "Psychic": 5, "Fighting": 6,
                    "Darkness": 7, "Metal": 8}
IMPRESSAO = re.compile(r"\b([A-Z][A-Z0-9]{1,4}) (\d{1,3})\b")


def nome_valido(nome):
    """Nome de carta que pode virar nome de arquivo: curto, sem barra, sem começar com ponto."""
    return (isinstance(nome, str) and 0 < len(nome) <= 80 and "/" not in nome and "\\" not in nome
            and not nome.startswith(".") and nome.isprintable())


def impressao(nome):
    """(coleção, número) da impressão usada no deck, ou None se não se sabe.

    Ordem: Energia Básica; linha "Nome = COL NNN" de cartas/impressoes.txt; "(COL NNN" no título de
    cartas/<nome>.md. A busca por nome na internet não serve: devolve a primeira impressão, nem sempre a do deck.
    """
    m = re.fullmatch(r"Basic (\w+) Energy", nome)
    if m and m[1] in ENERGIAS_BASICAS:
        return "SVE", ENERGIAS_BASICAS[m[1]]
    if IMPRESSOES.is_file():
        for linha in IMPRESSOES.read_text(encoding="utf-8").splitlines():
            chave, _, valor = linha.partition("=")
            achou = IMPRESSAO.fullmatch(valor.strip())
            if chave.strip() == nome and achou:
                return achou[1], int(achou[2])
    f = regras.arquivo_da_carta(nome)
    if f and f.is_file():
        titulo = f.read_text(encoding="utf-8").partition("\n")[0]
        achou = IMPRESSAO.search(titulo.partition("(")[2])
        if achou:
            return achou[1], int(achou[2])
    return None


def baixar_imagem(url):
    """Bytes do PNG no endereço, ou None (erro de rede, arquivo grande demais ou que não é PNG)."""
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            dados = r.read(MAX_IMAGEM + 1)
    except (OSError, ValueError):
        return None
    return dados if len(dados) <= MAX_IMAGEM and dados.startswith(PNG) else None


def imagem_da_carta(nome, pasta=PASTA_IMAGENS, baixar=baixar_imagem):
    """PNG da carta: do cache em dados/cartas/ ou baixado uma vez e guardado. None se não houver."""
    if not nome_valido(nome):
        return None
    pasta = Path(pasta)
    arquivo = (pasta / f"{nome}.png").resolve()
    if arquivo.parent != pasta.resolve():
        return None
    if arquivo.is_file():
        return arquivo.read_bytes()
    qual = impressao(nome)
    dados = baixar(ENDERECO_IMAGEM.format(c=qual[0], n=qual[1])) if qual else None
    if not dados or not dados.startswith(PNG) or len(dados) > MAX_IMAGEM:
        return None
    pasta.mkdir(parents=True, exist_ok=True)
    temporario = arquivo.with_suffix(".baixando")
    temporario.write_bytes(dados)
    temporario.replace(arquivo)  # troca atômica: nunca fica meia imagem no cache
    return dados


def carta_sem_imagem(nome):
    """SVG próprio no lugar da arte que falta: moldura, nome e tipo. Evita o 404 e mostra o que é a carta."""
    tipo = regras.tipo_da_carta(nome) or ""
    rotulo = {"pokemon": "Pokémon", "apoiador": "Apoiador", "item": "Item", "ferramenta": "Ferramenta",
              "estadio": "Estádio", "energia": "Energia"}.get(tipo, "")
    linhas = textwrap.wrap(nome, 16, break_long_words=True)[:4]  # quebra entre palavras
    texto = "".join(f'<text x="12" y="{30 + 18 * k}">{escape(l)}</text>' for k, l in enumerate(linhas))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 223"><rect width="160" height="223" rx="8" fill="#e9e7f5"/>'
            f'<rect x="6" y="6" width="148" height="211" rx="5" fill="none" stroke="#9a96c8" stroke-width="2"/>'
            f'<g font-family="system-ui,sans-serif" font-size="15" font-weight="700" fill="#17163a">{texto}</g>'
            f'<text x="12" y="208" font-family="system-ui,sans-serif" font-size="13" fill="#55546e">{escape(rotulo)}</text></svg>').encode()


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
        # A carta que define o arquétipo (para o site mostrar a arte): o Pokémon-chave da regra, ou o primeiro visto.
        "carta": next((c for c, _ in arquetipos if c in p.pokemon_oponente), (p.pokemon_oponente or [None])[0]),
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
    """([(id, treino)], avisos) de todos os relatórios. O id é estável: relatório#posição.

    Cada treino ganha "atual": True se vem do relatório mais recente (as lições da trilha são as dele).
    Um relatório com bloco de treinos inválido vira aviso e não derruba os outros.
    """
    caminhos, treinos, avisos = relatorios.todos(pasta), [], []
    for caminho in caminhos:
        try:
            r = relatorios.ler(caminho.read_text(encoding="utf-8"))
        except ValueError as e:
            avisos.append(f"{caminho.name}: {e}")
            continue
        for n, t in enumerate(r["treinos"], 1):
            treinos.append((f"{caminho.stem}#{n}", {**t, "atual": caminho == caminhos[-1]}))
    return treinos, avisos


def _foto_do_treino(con, t):
    """(partida, foto do turno) do treino, ou (None, None) se a partida ou o turno não existem."""
    p = next((p for i, _, p in historico.listar(con) if i == t["partida"]), None)
    foto = next((f for f in _fotos(con, t["partida"], p) if f["turno"] == t["turno"]), None) if p else None
    return (p, foto) if foto else (None, None)


def _ramos_com_chance(busca, desconhecidas):
    """Os ramos da busca com a chance de cada um, pela hipergeométrica sobre as cartas desconhecidas."""
    N = sum(desconhecidas.values())
    olha = min(busca["olha"], N)
    alvos = [r["carta"] for r in busca["ramos"] if r["carta"]]
    ramos = []
    for r in busca["ramos"]:
        if r["carta"]:
            chance = pelo_menos(N, desconhecidas.get(r["carta"], 0), olha) if N else 0.0
        else:  # nenhuma das cartas dos outros ramos
            K = sum(desconhecidas.get(a, 0) for a in set(alvos))
            chance = exatamente(N, K, olha, 0) if N else 1.0
        ramos.append({**r, "chance": round(100 * chance, 1)})
    return ramos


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


def get_revisao(con, srv, consulta, pid):
    """A revisão turno a turno da partida (do relatório mais novo que a cobre), com a mesa de cada turno citado."""
    pid = int(pid)
    data, p = _achar_partida(con, pid)
    revisao, nome = None, None
    for caminho in reversed(relatorios.todos(srv.pasta_relatorios)):
        texto = caminho.read_text(encoding="utf-8")
        try:
            r = relatorios.ler(texto)
        except ValueError:  # bloco de treinos inválido não impede de ler a revisão
            r = relatorios.ler(texto.split("\n## Treinos")[0])
        revisao = next((x for x in r["revisao"] if x["partida"] == pid), None)
        if revisao:
            nome = caminho.stem
            break
    fotos = _fotos(con, pid, p)
    citados = {t for d in (revisao or {}).get("decisoes", []) if d["turnos"]
               for t in range(d["turnos"][0], d["turnos"][1] + 1)}
    mesas = {f["turno"]: {"estado": f, "tipos": _tipos(con, pid, p, f)} for f in fotos if f["turno"] in citados}
    return {"partida": _partida(con, pid, data, p, analise.ler_arquetipos()), "relatorio": nome,
            "titulo": revisao["titulo"] if revisao else None,
            "decisoes": revisao["decisoes"] if revisao else [], "mesas": mesas}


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
    treinos, avisos = _treinos(srv.pasta_relatorios)
    arquetipos, prontos, faltam = analise.ler_arquetipos(), [], []
    for tid, t in treinos:
        p, foto = _foto_do_treino(con, t)
        if not foto:
            faltam.append(f"#{t['partida']} T{t['turno']}")
            continue
        mao = foto["eu"]["mao"]
        if t["por_cartas"] and any(seq.count(c) > mao.get(c, 0)
                                   for a in t["alternativas"] for seq in a["jogadas"] for c in seq):
            faltam.append(f"#{t['partida']} T{t['turno']} (jogada com carta que não está na mão)")
            continue
        prontos.append({
            "id": tid, "atual": t["atual"], "partida": t["partida"], "turno": t["turno"], "licao": t["licao"],
            "contexto": t["contexto"],
            "eu": p.eu, "oponente": p.oponente, "arquetipo": analise.arquetipo(p.pokemon_oponente, arquetipos),
            "estado": foto, "tipos": _tipos(con, t["partida"], p, foto),
            # Sem o gabarito. No treino por cartas nem os textos vão: o jogador monta a linha sozinho.
            "modo": "cartas" if t["por_cartas"] else "escolha",
            "alternativas": [] if t["por_cartas"] else [a["texto"] for a in t["alternativas"]],
            # Só os nomes das cartas de busca: os ramos e a melhor jogada em cada um vêm com a resposta.
            "buscas": [{"carta": b["carta"], "olha": b["olha"], "pega": b["pega"]} for b in t["buscas"]],
        })
    if faltam:
        avisos.append(f"Treinos sem partida ou turno no histórico: {', '.join(faltam)}.")
    r = {"treinos": prontos}
    if avisos:
        r["aviso"] = " ".join(avisos)
    return r


def post_responder(con, srv, corpo):
    tid, treino = _treino_pedido(srv, corpo)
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
                 "buscas": _buscas_respondidas(con, treino),
                 # Comentário de estilo do líder: só depois da resposta, e só em decisão discutível.
                 "discutivel": treino["discutivel"], "estilos": treino["estilos"],
                 "progresso": historico.progresso(con)}


def _treino_pedido(srv, corpo):
    tid = corpo.get("treino")
    treino = dict(_treinos(srv.pasta_relatorios)[0]).get(tid) if isinstance(tid, str) else None
    if not treino:
        raise ErroHTTP(400, "Treino não encontrado.")
    return tid, treino


def _buscas_respondidas(con, treino):
    if not treino["buscas"]:
        return []
    _, foto = _foto_do_treino(con, treino)
    desconhecidas = foto["desconhecidas"] if foto else {}
    return [{"carta": b["carta"], "olha": b["olha"], "ramos": _ramos_com_chance(b, desconhecidas)}
            for b in treino["buscas"]]


def post_revelar(con, srv, corpo):
    """Simula o que uma carta de busca (ex.: Pokégear 3.0) mostraria: sorteio entre as cartas desconhecidas
    do turno. É uma simulação honesta do que se sabia, não o que aconteceu na partida."""
    _, treino = _treino_pedido(srv, corpo)
    busca = next((b for b in treino["buscas"] if b["carta"] == corpo.get("carta")), None)
    if not busca:
        raise ErroHTTP(400, "Essa carta não é uma busca deste treino.")
    p, foto = _foto_do_treino(con, treino)
    if not foto:
        raise ErroHTTP(400, "Treino sem partida ou turno no histórico.")
    monte = [c for c, n in sorted(foto["desconhecidas"].items()) for _ in range(n)]
    vistas = secrets.SystemRandom().sample(monte, min(busca["olha"], len(monte)))
    return {"cartas": sorted(vistas), "de": len(monte), "pega": busca["pega"],
            "tipos": {c: regras.tipo_da_carta(c, set(p.pokemon_oponente)) for c in set(vistas)}}


def get_carta(con, srv, consulta):
    """O resumo da carta (cartas/<nome>.md), para o professor explicar o que ela faz."""
    nome = (consulta.get("nome") or [""])[0]
    f = regras.arquivo_da_carta(nome) if nome_valido(nome) else None
    if not f or not f.is_file():
        raise ErroHTTP(404, "Ainda não há resumo desta carta.")
    titulo, _, texto = f.read_text(encoding="utf-8").partition("\n")
    return {"nome": nome, "titulo": titulo.lstrip("# ").strip(), "texto": texto.strip()}


def get_progresso(con, srv, consulta):
    return historico.progresso(con)


ROTAS = [
    ("GET", re.compile(r"/api/partidas"), get_partidas),
    ("POST", re.compile(r"/api/partidas"), post_partidas),
    ("GET", re.compile(r"/api/partidas/(\d{1,9})/estado"), get_estado),
    ("GET", re.compile(r"/api/partidas/(\d{1,9})/revisao"), get_revisao),
    ("GET", re.compile(r"/api/painel"), get_painel),
    ("GET", re.compile(r"/api/chance"), get_chance),
    ("GET", re.compile(r"/api/relatorios"), get_relatorios),
    ("GET", re.compile(r"/api/padroes"), get_padroes),
    ("GET", re.compile(r"/api/treinos"), get_treinos),
    ("POST", re.compile(r"/api/treinos/responder"), post_responder),
    ("POST", re.compile(r"/api/treinos/revelar"), post_revelar),
    ("GET", re.compile(r"/api/cartas"), get_carta),
    ("GET", re.compile(r"/api/progresso"), get_progresso),
]


# ---------- servidor ----------

class Pedido(BaseHTTPRequestHandler):
    server_version = "tcghelper"

    def log_message(self, *args):  # sem ruído no terminal; erros de pedido já viram resposta JSON
        pass

    def _responder(self, status, corpo, tipo="application/json; charset=utf-8", cache="no-store"):
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", cache)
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
            # Imagens das cartas: <img> não manda o token, e uma imagem de carta não é dado do jogador.
            if metodo == "GET" and url.path.startswith("/cartas/") and url.path.endswith(".png"):
                nome = unquote(url.path[len("/cartas/"):-len(".png")])
                png = imagem_da_carta(nome, srv.pasta_imagens, srv.baixar)
                if png:
                    return self._responder(200, png, "image/png", cache="max-age=86400")
                if not nome_valido(nome):
                    raise ErroHTTP(404, "Nome de carta inválido.")
                # Sem imagem: uma carta desenhada pelo próprio servidor (sem cache, para a arte entrar quando houver).
                return self._responder(200, carta_sem_imagem(nome), "image/svg+xml")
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


def criar_servidor(caminho_db=historico.DB_PADRAO, porta=PORTA_PADRAO, pasta_relatorios=relatorios.PASTA_PADRAO,
                   pasta_imagens=PASTA_IMAGENS, baixar=baixar_imagem):
    """Servidor pronto para serve_forever(). porta=0 escolhe uma porta livre (testes).

    pasta_imagens e baixar existem para os testes trocarem o cache e a internet por um falso.
    """
    srv = ThreadingHTTPServer(("127.0.0.1", porta), Pedido)
    srv.daemon_threads = True
    srv.token = secrets.token_urlsafe(32)
    srv.caminho_db, srv.pasta_relatorios = caminho_db, pasta_relatorios
    srv.pasta_imagens, srv.baixar = pasta_imagens, baixar
    return srv
