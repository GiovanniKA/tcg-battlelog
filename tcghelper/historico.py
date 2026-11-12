"""Histórico local de partidas em SQLite.

Guarda só o log bruto; tudo o mais é extraído pelo parser na hora de ler. Assim, quando o parser
melhora, as partidas antigas melhoram junto, sem migração de banco.
"""

import hashlib
import sqlite3
from datetime import datetime
from pathlib import Path

from .parser import parse

DB_PADRAO = Path(__file__).resolve().parent.parent / "dados" / "historico.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS partidas (
    id INTEGER PRIMARY KEY,
    hash TEXT UNIQUE NOT NULL,
    registrada_em TEXT NOT NULL,
    log TEXT NOT NULL
)
"""


def conectar(caminho=DB_PADRAO):
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(caminho)
    con.execute(SCHEMA)
    return con


def registrar(con, log: str):
    """Registra a partida. Devolve (partida, nova); nova=False se o mesmo log já estava salvo."""
    log = log.strip().replace("\r\n", "\n")
    p = parse(log)  # valida antes de salvar
    h = hashlib.sha256(log.encode()).hexdigest()
    cur = con.execute(
        "INSERT OR IGNORE INTO partidas (hash, registrada_em, log) VALUES (?,?,?)",
        (h, datetime.now().isoformat(timespec="seconds"), log),
    )
    con.commit()
    return p, cur.rowcount == 1


def listar(con):
    """[(id, registrada_em, Partida)] em ordem de registro."""
    return [(i, data, parse(log)) for i, data, log in
            con.execute("SELECT id, registrada_em, log FROM partidas ORDER BY id")]
