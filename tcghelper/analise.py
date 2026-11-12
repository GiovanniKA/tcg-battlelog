"""Painel de análise (M2): resume o histórico em texto, pronto para ler ou colar numa conversa com o Claude."""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DECK_PADRAO = RAIZ / "decks" / "kangaskhan-crustle.txt"
ARQUETIPOS_PADRAO = RAIZ / "arquetipos.txt"


def ler_deck(caminho=DECK_PADRAO):
    """Lista no formato do Live/Limitless ("4 Nome [SET 123]"). Devolve {carta: cópias}."""
    deck = {}
    for linha in Path(caminho).read_text(encoding="utf-8").splitlines():
        if m := re.match(r"^(\d+) (.+?)(?: [A-Z0-9-]{2,5} \d+)?$", linha.strip()):
            deck[m[2]] = deck.get(m[2], 0) + int(m[1])
    return deck


def ler_arquetipos(caminho=ARQUETIPOS_PADRAO):
    regras = []
    for linha in Path(caminho).read_text(encoding="utf-8").splitlines():
        if "=" in linha and not linha.lstrip().startswith("#"):
            chave, nome = linha.split("=", 1)
            regras.append((chave.strip(), nome.strip()))
    return regras


def arquetipo(pokemon, regras):
    for chave, nome in regras:
        if chave in pokemon:
            return nome
    return pokemon[0] if pokemon else "?"


def _vd(lista):
    v = sum(r == "vitoria" for r in lista)
    d = sum(r == "derrota" for r in lista)
    pct = f"{100 * v / (v + d):.0f}%" if v + d else "-"
    return f"{v}V {d}D ({pct})"


def painel(linhas, deck, regras):
    if not linhas:
        return "Nenhuma partida registrada."
    n = len(linhas)
    resultados = [r["resultado"] for r in linhas]
    out = [f"# Painel — {n} partida(s)", "", f"Geral: {_vd(resultados)}"]
    out.append(f"Indo em 1º: {_vd([r['resultado'] for r in linhas if r['comecei']])}")
    out.append(f"Indo em 2º: {_vd([r['resultado'] for r in linhas if not r['comecei']])}")
    out.append(f"Turnos por partida: média {sum(r['turnos'] for r in linhas) / n:.1f}, "
               f"máx {max(r['turnos'] for r in linhas)}")
    out.append(f"Prizes por partida: eu {sum(r['prizes_eu'] for r in linhas) / n:.1f}, "
               f"oponente {sum(r['prizes_oponente'] for r in linhas) / n:.1f}")
    out.append(f"Mulligans: {sum(r['mulligans_eu'] for r in linhas)} em {n} partida(s)")

    motivos = Counter(r["motivo"] or "?" for r in linhas)
    out += ["", "## Como as partidas terminaram"]
    out += [f"- {m}: {c}" for m, c in motivos.most_common()]

    por_arq = defaultdict(list)
    for r in linhas:
        por_arq[arquetipo(json.loads(r["pokemon_oponente"]), regras)].append(r["resultado"])
    out += ["", "## Matchups"]
    out += [f"- {a}: {_vd(rs)}" for a, rs in sorted(por_arq.items(), key=lambda x: -len(x[1]))]

    jogadas_total, partidas_com, na_mao = Counter(), Counter(), Counter()
    maos_conhecidas = 0
    for r in linhas:
        cartas = [c for _, c in json.loads(r["jogadas"])]
        jogadas_total.update(cartas)
        partidas_com.update(set(cartas))
        mao = json.loads(r["mao_inicial"])
        if mao is not None:
            maos_conhecidas += 1
            na_mao.update(set(mao))
    out += ["", f"## Uso das cartas do deck (mão inicial conhecida em {maos_conhecidas} partida(s))",
            "carta | cópias | jogada (vezes) | partidas em que foi jogada | na mão inicial"]
    for carta, copias in sorted(deck.items(), key=lambda x: (jogadas_total[x[0]], x[0])):
        out.append(f"{carta} | {copias} | {jogadas_total[carta]} | {partidas_com[carta]}/{n} | {na_mao[carta]}")
    fora = sorted(set(jogadas_total) - set(deck))
    if fora:
        out += ["", "Jogadas que não estão na lista do deck (lista desatualizada?): " + ", ".join(fora)]
    return "\n".join(out)
