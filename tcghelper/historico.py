"""Histórico local de partidas em SQLite. Guarda o log bruto para poder reprocessar quando o parser melhorar."""

import hashlib
import json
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
    oponente TEXT,
    pokemon_oponente TEXT,
    comecei INTEGER,
    resultado TEXT,
    motivo TEXT,
    turnos INTEGER,
    prizes_eu INTEGER,
    prizes_oponente INTEGER,
    mulligans_eu INTEGER,
    mao_inicial TEXT,
    jogadas TEXT,
    log TEXT NOT NULL
)
"""


def conectar(caminho=DB_PADRAO):
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(caminho)
    con.row_factory = sqlite3.Row
    con.execute(SCHEMA)
    return con


def registrar(con, log: str):
    """Registra a partida. Devolve (partida, nova); nova=False se o mesmo log já estava salvo."""
    log = log.strip().replace("\r\n", "\n")
    p = parse(log)
    h = hashlib.sha256(log.encode()).hexdigest()
    cur = con.execute(
        "INSERT OR IGNORE INTO partidas (hash, registrada_em, oponente, pokemon_oponente, comecei, resultado,"
        " motivo, turnos, prizes_eu, prizes_oponente, mulligans_eu, mao_inicial, jogadas, log)"
        " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (
            h, datetime.now().isoformat(timespec="seconds"), p.oponente, json.dumps(p.pokemon_oponente),
            int(p.comecou == p.eu), p.resultado, p.motivo, p.turnos, p.prizes[p.eu], p.prizes[p.oponente],
            p.mulligans[p.eu], json.dumps(p.mao_inicial), json.dumps(p.jogadas), log,
        ),
    )
    con.commit()
    return p, cur.rowcount == 1


def listar(con):
    return con.execute("SELECT * FROM partidas ORDER BY id").fetchall()
