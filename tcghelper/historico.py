"""Histórico local de partidas e decks em SQLite.

Partidas guardam só o log bruto; tudo o mais é extraído pelo parser na hora de ler. Assim, quando o
parser melhora, as partidas antigas melhoram junto, sem migração de banco.

O Battle Log não diz qual deck o jogador usou. Por isso o jogador define o "deck atual" (nome + lista)
e cada partida registrada fica ligada à versão do deck em uso naquele momento. Mudar a lista de um deck
cria uma nova versão; as partidas antigas continuam ligadas à versão em que foram jogadas.
"""

import hashlib
import os
import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path

from .parser import parse

# O banco fica em dados/ na raiz do projeto; TCGHELPER_DB permite apontar para outro arquivo.
DB_PADRAO = Path(os.environ.get("TCGHELPER_DB") or Path(__file__).resolve().parent.parent / "dados" / "historico.db")
XP_POR_TREINO = 20  # pontos por treino acertado (cada treino conta uma vez)
MAX_LOG = 1_000_000  # caracteres; um Battle Log real tem ~5–30 mil. Evita entradas absurdas (ex.: pela web).

SCHEMA = """
CREATE TABLE IF NOT EXISTS partidas (
    id INTEGER PRIMARY KEY,
    hash TEXT UNIQUE NOT NULL,
    registrada_em TEXT NOT NULL,
    log TEXT NOT NULL,
    deck_id INTEGER REFERENCES decks(id)
);
CREATE TABLE IF NOT EXISTS decks (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    lista TEXT NOT NULL,
    criado_em TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS progresso (
    id INTEGER PRIMARY KEY,
    treino TEXT NOT NULL,
    acertou INTEGER NOT NULL,
    feito_em TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS config (
    chave TEXT PRIMARY KEY,
    valor TEXT
);
"""


def _agora():
    return datetime.now().isoformat(timespec="seconds")


def conectar(caminho=DB_PADRAO):
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(caminho)
    con.executescript(SCHEMA)
    colunas = {c[1] for c in con.execute("PRAGMA table_info(partidas)")}
    if "deck_id" not in colunas:  # bancos criados antes dos decks
        con.execute("ALTER TABLE partidas ADD COLUMN deck_id INTEGER REFERENCES decks(id)")
    return con


# ---------- decks ----------

def definir_deck(con, nome: str, lista: str):
    """Torna (nome, lista) o deck atual. Devolve (deck_id, versao_nova)."""
    nome, lista = nome.strip(), lista.strip().replace("\r\n", "\n")
    ultima = con.execute("SELECT id, lista FROM decks WHERE nome = ? ORDER BY id DESC LIMIT 1", (nome,)).fetchone()
    if ultima and ultima[1] == lista:
        deck_id, nova = ultima[0], False
    else:
        deck_id = con.execute("INSERT INTO decks (nome, lista, criado_em) VALUES (?,?,?)",
                              (nome, lista, _agora())).lastrowid
        nova = True
    con.execute("INSERT OR REPLACE INTO config VALUES ('deck_atual', ?)", (str(deck_id),))
    con.commit()
    return deck_id, nova


def deck(con, deck_id):
    """(id, nome, lista, criado_em, versao) ou None."""
    linha = con.execute("SELECT id, nome, lista, criado_em FROM decks WHERE id = ?", (deck_id,)).fetchone()
    if not linha:
        return None
    versao = con.execute("SELECT COUNT(*) FROM decks WHERE nome = ? AND id <= ?", (linha[1], linha[0])).fetchone()[0]
    return (*linha, versao)


def deck_atual(con):
    linha = con.execute("SELECT valor FROM config WHERE chave = 'deck_atual'").fetchone()
    return deck(con, int(linha[0])) if linha else None


def listar_decks(con):
    """[(id, nome, versao, criado_em, n_partidas)]"""
    return [(d[0], d[1], d[4], d[3], n) for d, n in (
        (deck(con, i), n) for i, n in con.execute(
            "SELECT d.id, COUNT(p.id) FROM decks d LEFT JOIN partidas p ON p.deck_id = d.id GROUP BY d.id ORDER BY d.id"))]


def atribuir(con, deck_id, partida_ids):
    if not deck(con, deck_id):
        raise ValueError(f"Deck {deck_id} não existe.")
    con.executemany("UPDATE partidas SET deck_id = ? WHERE id = ?", [(deck_id, i) for i in partida_ids])
    con.commit()


# ---------- partidas ----------

def registrar(con, log: str):
    """Registra a partida ligada ao deck atual. Devolve (partida, nova); nova=False se o log já estava salvo."""
    if len(log) > MAX_LOG:
        raise ValueError(f"texto grande demais ({len(log)} caracteres; máximo {MAX_LOG}).")
    log = log.strip().replace("\r\n", "\n")
    p = parse(log)  # valida antes de salvar
    h = hashlib.sha256(log.encode()).hexdigest()
    atual = deck_atual(con)
    cur = con.execute(
        "INSERT OR IGNORE INTO partidas (hash, registrada_em, log, deck_id) VALUES (?,?,?,?)",
        (h, _agora(), log, atual[0] if atual else None),
    )
    con.commit()
    return p, cur.rowcount == 1


def id_do_log(con, log: str):
    """ID da partida que tem este log, ou None."""
    h = hashlib.sha256(log.strip().replace("\r\n", "\n").encode()).hexdigest()
    linha = con.execute("SELECT id FROM partidas WHERE hash = ?", (h,)).fetchone()
    return linha[0] if linha else None


def listar(con, nome_deck=None):
    """[(id, registrada_em, Partida)] em ordem de registro; nome_deck filtra por deck (todas as versões)."""
    sql = "SELECT p.id, p.registrada_em, p.log FROM partidas p LEFT JOIN decks d ON d.id = p.deck_id"
    args = ()
    if nome_deck is not None:
        sql, args = sql + " WHERE d.nome = ?", (nome_deck,)
    return [(i, data, parse(log)) for i, data, log in con.execute(sql + " ORDER BY p.id", args)]


def deck_da_partida(con, partida_id):
    linha = con.execute("SELECT deck_id FROM partidas WHERE id = ?", (partida_id,)).fetchone()
    return deck(con, linha[0]) if linha and linha[0] else None


# ---------- progresso nos treinos ----------

def registrar_treino(con, treino: str, acertou: bool, quando=None):
    """Guarda uma tentativa de treino. treino é o identificador do exercício (relatório#número)."""
    con.execute("INSERT INTO progresso (treino, acertou, feito_em) VALUES (?,?,?)",
                (treino, int(acertou), quando or _agora()))
    con.commit()


def progresso(con, hoje=None):
    """{xp, sequencia, certos, semana}. A sequência são os dias seguidos com treino, terminando hoje ou ontem.

    semana = {xp, anterior, faltam_dias}: o XP ganho nesta semana (segunda a domingo) e na anterior, para o
    placar semanal do time. Cada treino conta na semana do primeiro acerto, como no XP total.
    """
    certos = [t for (t,) in con.execute("SELECT DISTINCT treino FROM progresso WHERE acertou = 1 ORDER BY treino")]
    dias = {d for (d,) in con.execute("SELECT DISTINCT substr(feito_em, 1, 10) FROM progresso")}
    dia = date.fromisoformat(hoje) if hoje else date.today()
    if dia.isoformat() not in dias:  # hoje ainda não treinou: a sequência de ontem continua valendo
        dia -= timedelta(days=1)
    sequencia = 0
    while dia.isoformat() in dias:
        sequencia, dia = sequencia + 1, dia - timedelta(days=1)
    hoje_d = date.fromisoformat(hoje) if hoje else date.today()
    segunda = hoje_d - timedelta(days=hoje_d.weekday())
    primeiros = [date.fromisoformat(d[:10]) for (d,) in con.execute(
        "SELECT MIN(feito_em) FROM progresso WHERE acertou = 1 GROUP BY treino")]
    semana = {"xp": XP_POR_TREINO * sum(segunda <= d <= hoje_d for d in primeiros),
              "anterior": XP_POR_TREINO * sum(segunda - timedelta(days=7) <= d < segunda for d in primeiros),
              "faltam_dias": 6 - hoje_d.weekday()}
    return {"xp": XP_POR_TREINO * len(certos), "sequencia": sequencia, "certos": certos, "semana": semana}
