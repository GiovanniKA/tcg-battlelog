"""Painel de análise (M2): resume o histórico em texto, pronto para ler ou colar numa conversa com o Claude."""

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


def painel(partidas, deck, regras):
    """partidas: lista de Partida (do parser)."""
    if not partidas:
        return "Nenhuma partida registrada."
    n = len(partidas)
    out = [f"# Painel — {n} partida(s)", "", f"Geral: {_vd([p.resultado for p in partidas])}"]
    out.append(f"Indo em 1º: {_vd([p.resultado for p in partidas if p.comecou == p.eu])}")
    out.append(f"Indo em 2º: {_vd([p.resultado for p in partidas if p.comecou != p.eu])}")
    out.append(f"Turnos por partida: média {sum(p.turnos for p in partidas) / n:.1f}, "
               f"máx {max(p.turnos for p in partidas)}")
    out.append(f"Prizes por partida: eu {sum(p.prizes[p.eu] for p in partidas) / n:.1f}, "
               f"oponente {sum(p.prizes[p.oponente] for p in partidas) / n:.1f}")
    out.append(f"Mulligans: {sum(p.mulligans[p.eu] for p in partidas)} em {n} partida(s)")

    motivos = Counter(f"{p.motivo or '?'} ({p.resultado})" for p in partidas)
    out += ["", "## Como as partidas terminaram"]
    out += [f"- {m}: {c}" for m, c in motivos.most_common()]

    por_arq = defaultdict(list)
    for p in partidas:
        por_arq[arquetipo(p.pokemon_oponente, regras)].append(p.resultado)
    out += ["", "## Matchups"]
    out += [f"- {a}: {_vd(rs)}" for a, rs in sorted(por_arq.items(), key=lambda x: -len(x[1]))]

    jogadas_total, partidas_com, na_mao, nos_prizes = Counter(), Counter(), Counter(), Counter()
    maos_conhecidas = 0
    for p in partidas:
        cartas = [c for _, c in p.jogadas]
        jogadas_total.update(cartas)
        partidas_com.update(set(cartas))
        nos_prizes.update(p.meus_prizes)
        if p.mao_inicial is not None:
            maos_conhecidas += 1
            na_mao.update(set(p.mao_inicial))
    out += ["", f"## Uso das cartas do deck (mão inicial conhecida em {maos_conhecidas} partida(s))",
            "Prizes: só os que eu peguei (o log não mostra os que sobram).",
            "carta | cópias | jogada (vezes) | partidas em que foi jogada | na mão inicial | saiu nos prizes"]
    for carta, copias in sorted(deck.items(), key=lambda x: (jogadas_total[x[0]], x[0])):
        out.append(f"{carta} | {copias} | {jogadas_total[carta]} | {partidas_com[carta]}/{n} | "
                   f"{na_mao[carta]} | {nos_prizes[carta]}")

    vistas = set().union(*(p.cartas_vistas for p in partidas))
    fora = sorted(vistas - set(deck))
    if fora:
        out += ["", "Cartas que apareceram nas partidas mas não estão na lista do deck "
                "(lista desatualizada?): " + ", ".join(fora)]
    return "\n".join(out)
