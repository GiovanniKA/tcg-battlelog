"""Análise em texto do histórico (M2) e dossiê para o conselho de análise.

- ler_lista / ler_deck: leem listas no formato do Live/Limitless.
- ler_arquetipos / arquetipo: dão nome ao deck do oponente pelos Pokémon que ele jogou.
- painel: estatísticas de um conjunto de partidas.
- dossie: tudo o que os analistas precisam (lista, painel, estado por turno e log de cada partida).
"""

import re
from collections import Counter, defaultdict
from pathlib import Path

from . import estado

RAIZ = Path(__file__).resolve().parent.parent
DECK_PADRAO = RAIZ / "decks" / "kangaskhan-crustle.txt"
ARQUETIPOS_PADRAO = RAIZ / "arquetipos.txt"


def ler_lista(texto):
    """Lista no formato do Live/Limitless ("4 Nome [SET 123]"). Devolve {carta: cópias}."""
    deck = {}
    for linha in texto.splitlines():
        if m := re.match(r"^(\d+) (.+?)(?: [A-Z0-9-]{2,5} \d+)?$", linha.strip()):
            deck[m[2]] = deck.get(m[2], 0) + int(m[1])
    return deck


def ler_deck(caminho=DECK_PADRAO):
    return ler_lista(Path(caminho).read_text(encoding="utf-8"))


def ler_arquetipos(caminho=ARQUETIPOS_PADRAO):
    """Lê arquetipos.txt: linhas "Pokémon-chave = Nome do arquétipo", em ordem de prioridade."""
    arquetipos = []
    for linha in Path(caminho).read_text(encoding="utf-8").splitlines():
        if "=" in linha and not linha.lstrip().startswith("#"):
            chave, nome = linha.split("=", 1)
            arquetipos.append((chave.strip(), nome.strip()))
    return arquetipos


def arquetipo(pokemon, arquetipos):
    """Primeira regra cujo Pokémon-chave apareceu; sem regra, o primeiro Pokémon visto."""
    for chave, nome in arquetipos:
        if chave in pokemon:
            return nome
    return pokemon[0] if pokemon else "?"


def _vd(lista):
    """"3V 2D (60%)" a partir de uma lista de resultados."""
    v = sum(r == "vitoria" for r in lista)
    d = sum(r == "derrota" for r in lista)
    pct = f"{100 * v / (v + d):.0f}%" if v + d else "-"
    return f"{v}V {d}D ({pct})"


def numeros(partidas, arquetipos):
    """Os números do painel como dados (para o site): placar geral, por ordem e por matchup."""
    def vd(lista):
        return {"vitorias": sum(p.resultado == "vitoria" for p in lista),
                "derrotas": sum(p.resultado == "derrota" for p in lista)}
    por_arq = defaultdict(list)
    for p in partidas:
        por_arq[arquetipo(p.pokemon_oponente, arquetipos)].append(p)
    return {
        "partidas": len(partidas), **vd(partidas),
        "primeiro": vd([p for p in partidas if p.comecou == p.eu]),
        "segundo": vd([p for p in partidas if p.comecou != p.eu]),
        "matchups": [{"arquetipo": a, **vd(ps)} for a, ps in sorted(por_arq.items(), key=lambda x: (-len(x[1]), x[0]))],
    }


def painel(partidas, deck, arquetipos):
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
        por_arq[arquetipo(p.pokemon_oponente, arquetipos)].append(p.resultado)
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


def ficha(i, data, p, arquetipos, deck=None):
    """Resumo de uma partida + log completo, em Markdown."""
    por_turno = defaultdict(list)
    for t, c in p.jogadas:
        por_turno[t].append(c)
    out = [
        f"## Partida #{i} ({data[:10]}) — {p.resultado} vs {p.oponente}",
        f"- Arquétipo do oponente: {arquetipo(p.pokemon_oponente, arquetipos)} "
        f"({', '.join(p.pokemon_oponente)})",
        f"- Eu fui {'1º' if p.comecou == p.eu else '2º'}; {p.turnos} turnos; "
        f"prizes {p.prizes[p.eu]}x{p.prizes[p.oponente]}; mulligans meus {p.mulligans[p.eu]}",
        f"- Fim: {p.motivo}",
        f"- Mão inicial: {', '.join(p.mao_inicial) if p.mao_inicial else 'desconhecida (mulligan)'}",
        f"- Prizes que eu peguei: {', '.join(p.meus_prizes) or 'nenhum'}",
        "- Cartas que joguei da mão, por turno (turno 0 = Setup):",
    ]
    out += [f"  - T{t}: {', '.join(cs)}" for t, cs in sorted(por_turno.items())]
    if deck:
        out += ["", "### O que eu sabia no início de cada turno meu (sem hindsight)",
                "Reconstruído do log e da lista. Use isto para julgar cada decisão só com a informação do momento.", ""]
        out += [estado.formatar(f, p.eu, p.oponente) + "\n" for f in estado.reconstruir(p.log, deck)]
    out += ["", "### Log completo", "```", p.log.strip(), "```"]
    return "\n".join(out)


def dossie(itens, deck, arquetipos, nome_deck="?"):
    """itens: [(id, data, Partida)] a analisar; o painel usa só esses itens.
    deck: lista usada nessas partidas; nome_deck: nome e versão, para o time saber o que está analisando."""
    lista = "\n".join(f"{c} {n}" for n, c in deck.items())
    out = ["# Dossiê para análise", "", f"## Deck do jogador: {nome_deck}",
           f"Lista ({sum(deck.values())} cartas):", "```", lista, "```", ""]
    if len(itens) > 1:
        out += [painel([p for _, _, p in itens], deck, arquetipos), ""]
    out += [ficha(i, d, p, arquetipos, deck) + "\n" for i, d, p in itens]
    return "\n".join(out)
