"""Reconstrói, a partir do log, o que o jogador sabia em cada um dos seus turnos.

Serve para analisar decisões sem hindsight: em cada turno, mostra a mão, a mesa, o descarte, as
cartas ainda desconhecidas (deck + prizes), e o que o oponente tinha revelado até aquele momento.

O log não marca de onde vem cada carta; algumas origens são deduzidas (ver comentários). Quando a
contagem não fecha, o estado traz um aviso em vez de esconder a diferença.
"""

import re
from collections import Counter
from dataclasses import dataclass, field

from .parser import TURNO, parse

POKEMON_CAMPO = re.compile(r"^played (.+?) to the (Active Spot|Bench)\.$")
ESTADIO = re.compile(r"^played (.+?) to the Stadium spot\.$")
EVOLUIU = re.compile(r"^evolved (.+?) to (.+?) (?:on the Bench|in the Active Spot)\.$")
LIGOU = re.compile(r"^attached (.+?) to (.+?) (?:on the Bench|in the Active Spot)\.?$")
COMPROU_1 = re.compile(r"^drew (?!a card\.)(?!\d+ cards)(?!\d+ more card)(.+)\.$")
COMPROU_N = re.compile(r"^drew (\d+) cards?( and played them to the Bench)?\.$")
EMBARALHOU_N = re.compile(r"^shuffled (\d+) cards? into their deck\.$")
EMBARALHOU_1 = re.compile(r"^shuffled (?!their deck)(?!\d+ cards?)(.+) into their deck\.$")
# Special Red Card e afins: a mão vai para o fundo do deck ("put 6 cards on the bottom of their deck.").
FUNDO_DO_DECK = re.compile(r"^put (\d+) cards? on the bottom of their deck\.$")
DESCARTOU_N = re.compile(r"^discarded (\d+) cards?\.$")
DESCARTOU_1 = re.compile(r"^discarded (.+)\.$")
DESCARTADO_DE = re.compile(r"^(?:(\d+) cards were|(.+) was) discarded from (.+?)'s (.+)\.$")
KO = re.compile(r"^(.+?)'s (.+) was Knocked Out!$")
PRIZE = re.compile(r"^(.+) took (a|\d+) Prize cards?\.$")
ADICIONADA = re.compile(r"^(.+) was added to (.+)'s hand\.$")
ATIVO = re.compile(r"^(.+?)'s (.+) is now in the Active Spot\.$")
MOVEU_MAO = re.compile(r"^moved (.+?)'s (.+) to their hand\.$")


def _bullets(linha):
    return [c.strip() for c in linha.strip()[1:].split(",") if c.strip()]


def _menos(c: Counter, cartas):
    for x in cartas:
        if c[x] > 0:
            c[x] -= 1
    return +c


@dataclass
class Lado:
    mao: Counter = field(default_factory=Counter)
    mao_oculta: int = 0  # cartas na mão que o log não nomeia (após mulligan)
    campo: Counter = field(default_factory=Counter)  # Pokémon, Energias e Ferramentas em jogo
    descarte: Counter = field(default_factory=Counter)
    estadio: str | None = None
    ativo: str | None = None
    deck: int = 47  # 60 − 7 da mão − 6 prizes
    prizes: int = 6
    revelados: Counter = field(default_factory=Counter)  # para o oponente: tudo que já mostrou
    mao_n: int = 7  # tamanho da mão, contado jogada a jogada (para o oponente é a única informação)
    ocultas_usadas: list = field(default_factory=list)  # cartas que saíram da parte não nomeada da mão
    mao_deduzida: bool = False  # a parte escondida da mão foi reconstruída pelas jogadas posteriores


@dataclass
class Foto:
    turno: int
    eu: dict
    oponente: dict
    desconhecidas: Counter
    aviso: str | None
    acoes: list


# Treinadores que MOVEM Energia já em jogo (a ligação na sub-linha não vem do deck).
MOVEM_ENERGIA = ("Zinnia's Trust", "Energy Switch")

# Cartas que embaralham no deck cartas do DESCARTE, não da mão.
RECICLAM_DO_DESCARTE = ("Energy Recycler", "Super Rod", "Night Stretcher", "Pal Pad", "Sacred Ash")


def reconstruir(texto: str, lista: dict):
    """Devolve [Foto] — uma por turno do jogador, tirada logo depois da compra do turno.

    Se o jogador deu mulligan, o log não nomeia a nova mão. Toda carta que ele jogou dessa parte
    escondida estava nela desde o começo, então uma segunda passada já começa com essas cartas na mão.
    Isso não é hindsight: o jogador conhecia a própria mão.
    """
    fotos, ocultas = _reconstruir(texto, lista, None)
    if ocultas:
        fotos, _ = _reconstruir(texto, lista, ocultas)
    return fotos


def _reconstruir(texto, lista, ocultas_iniciais):
    p = parse(texto)
    eu, op = p.eu, p.oponente
    L = {eu: Lado(), op: Lado()}
    linhas = texto.replace("’", "'").splitlines()
    fotos, turno, foto_pendente, acoes = [], 0, False, None
    ko_pendente = {}  # dono -> nome do Pokémon nocauteado (para mover o próprio Pokémon ao descarte)
    contexto = ""  # última linha principal, para deduzir a origem de efeitos

    def proxima_lista(i):
        return _bullets(linhas[i + 1]) if i + 1 < len(linhas) and linhas[i + 1].strip().startswith("•") else []

    def foto():
        d = Counter(lista)
        for c in (L[eu].mao, L[eu].campo, L[eu].descarte):
            d.subtract(c)
        d = +d
        esperado = L[eu].deck + L[eu].prizes + L[eu].mao_oculta
        aviso = None
        if sum(d.values()) != esperado:
            aviso = (f"Contagem não fecha: lista − cartas conhecidas = {sum(d.values())}, mas deck + prizes"
                     f"{' + mão oculta' if L[eu].mao_oculta else ''} = {esperado}. Lista desatualizada ou evento não entendido.")
        if L[eu].mao_n != sum(L[eu].mao.values()) + L[eu].mao_oculta:
            aviso = (aviso + " " if aviso else "") + (
                f"Tamanho da mão não fecha: contado {L[eu].mao_n}, nomeado "
                f"{sum(L[eu].mao.values()) + L[eu].mao_oculta}.")
        resumo = lambda s: {"mao": dict(s.mao), "mao_oculta": s.mao_oculta, "campo": dict(s.campo),
                            "descarte": dict(s.descarte), "estadio": s.estadio, "ativo": s.ativo,
                            "deck": s.deck, "prizes": s.prizes, "revelados": dict(s.revelados),
                            "mao_n": s.mao_n, "mao_deduzida": s.mao_deduzida}
        return Foto(turno, resumo(L[eu]), resumo(L[op]), d, aviso, [])

    for i, linha in enumerate(linhas):
        if linha.strip().startswith("•"):
            if acoes is not None:
                acoes.append(linha)
            continue
        if not linha.strip():
            continue
        sub = linha.startswith("- ")
        t = linha[2:] if sub else linha
        if not sub:
            contexto = t

        if m := TURNO.match(t):
            turno += 1
            acoes = None
            foto_pendente = m[1] == eu
            continue

        # quem é o ator
        ator = next((j for j in sorted((eu, op), key=len, reverse=True) if t.startswith(j + " ")), None)
        acao = t[len(ator) + 1:] if ator else None
        S = L[ator] if ator else None

        if ator and acao.startswith("drew 7 cards for the opening hand"):
            if ator == eu and (cs := _bullets(linhas[i + 2]) if i + 2 < len(linhas) and linhas[i + 2].strip().startswith("•") else []):
                S.mao = Counter(cs)
            continue
        if ator and acao == "took a mulligan.":
            if ator == eu:
                S.mao, S.mao_oculta = Counter(), 7
                if ocultas_iniciais:
                    S.mao = Counter(ocultas_iniciais)
                    S.mao_oculta = 7 - len(ocultas_iniciais)
                    S.mao_deduzida = True
            continue
        if ator and acao.startswith("drew 1 more card because"):
            continue  # a carta vem na sub-linha seguinte

        if m := PRIZE.match(t):
            L[m[1]].prizes -= 1 if m[2] == "a" else int(m[2])
        elif m := ADICIONADA.match(t):
            L[m[2]].mao_n += 1
            if m[1] != "A card":
                L[m[2]].mao[m[1]] += 1
        elif m := KO.match(t):
            dono = m[1]
            ko_pendente[dono] = m[2]
            L[dono].campo = _menos(L[dono].campo, [m[2]])
            L[dono].descarte[m[2]] += 1
        elif m := DESCARTADO_DE.match(t):
            dono = m[3]
            cartas = proxima_lista(i) if m[1] else [m[2]]
            L[dono].campo = _menos(L[dono].campo, cartas)
            L[dono].descarte.update(cartas)
        elif m := ATIVO.match(t):
            L[m[1]].ativo = m[2]
        elif ator:
            if m := re.match(r"^drew (.+) and played it to the (Bench|Active Spot)\.$", acao):
                S.deck -= 1  # busca que põe o Pokémon direto em jogo
                S.campo[m[1]] += 1
                S.revelados[m[1]] += 1
            elif m := COMPROU_1.match(acao):
                S.mao[m[1]] += 1
                S.mao_n += 1
                S.deck -= 1
                S.revelados[m[1]] += 1
            elif m := COMPROU_N.match(acao):
                n, cs = int(m[1]), proxima_lista(i)
                S.deck -= n
                if m[2]:
                    S.campo.update(cs)
                else:
                    S.mao_n += n
                    if ator == eu:
                        S.mao.update(cs)
                S.revelados.update(cs)
            elif acao == "drew a card.":
                S.deck -= 1
                S.mao_n += 1
            elif m := EMBARALHOU_N.match(acao):
                n, cs = int(m[1]), proxima_lista(i)
                S.deck += n
                if any(r in contexto for r in RECICLAM_DO_DESCARTE):
                    S.descarte = _menos(S.descarte, cs)  # veio do descarte (ex.: Energy Recycler)
                elif ((hab := re.match(rf"^{re.escape(ator)} played (.+)\.$", contexto)
                       or re.match(rf"^{re.escape(ator)}'s (.+?) used ", contexto)) and S.campo[hab[1]]):
                    # habilidade de um Pokémon em jogo que embaralha ele mesmo (ex.: Dudunsparce)
                    S.campo = _menos(S.campo, cs)
                else:
                    S.mao_n -= n  # Lillie's, Judge, Unfair Stamp: a mão volta ao deck
                    for c in cs:  # da mão nomeada; senão da parte não nomeada
                        if S.mao[c] > 0:
                            S.mao[c] -= 1
                        elif S.mao_oculta > 0:
                            S.mao_oculta -= 1
                            S.ocultas_usadas.append(c)
                    S.mao = +S.mao
                    if not cs and ator == eu:
                        S.mao_oculta = max(0, S.mao_oculta - n)
            elif m := FUNDO_DO_DECK.match(acao):
                n, cs = int(m[1]), proxima_lista(i)
                S.deck += n
                S.mao_n -= n
                for c in cs:
                    if S.mao[c] > 0:
                        S.mao[c] -= 1
                    elif S.mao_oculta > 0:
                        S.mao_oculta -= 1
                        S.ocultas_usadas.append(c)
                S.mao = +S.mao
            elif m := EMBARALHOU_1.match(acao):
                S.deck += 1
                if S.campo[m[1]]:
                    S.campo = _menos(S.campo, [m[1]])  # ex.: Teleporter do Abra
                elif S.mao[m[1]] or S.mao_oculta:
                    _tira_da_mao(S, m[1])
                else:
                    S.descarte = _menos(S.descarte, [m[1]])
            elif m := DESCARTOU_N.match(acao):
                cs = proxima_lista(i)
                S.mao_n -= int(m[1])
                if ator == eu:
                    for c in cs:
                        if S.mao[c] > 0:
                            S.mao[c] -= 1
                        elif S.mao_oculta > 0:
                            S.mao_oculta -= 1
                            S.ocultas_usadas.append(c)
                    S.mao = +S.mao
                S.descarte.update(cs)
                S.revelados.update(cs)
            elif m := DESCARTOU_1.match(acao):
                # Estádio substituído (sai da mesa) — único caso visto com uma carta só
                if S.estadio == m[1]:
                    S.estadio = None
                S.descarte[m[1]] += 1
            elif m := MOVEU_MAO.match(acao):
                L[m[1]].descarte = _menos(L[m[1]].descarte, [m[2]])
                L[m[1]].mao[m[2]] += 1
                L[m[1]].mao_n += 1
            elif m := POKEMON_CAMPO.match(acao):
                carta = m[1]
                if not sub:
                    _tira_da_mao(S, carta)
                else:
                    S.deck -= 1
                S.campo[carta] += 1
                S.revelados[carta] += 1
                if m[2] == "Active Spot":
                    S.ativo = carta
            elif m := ESTADIO.match(acao):
                _tira_da_mao(S, m[1])
                for lado in L.values():  # o Estádio anterior sai via "discarded X"
                    if lado.estadio and lado is not S:
                        lado.estadio = None
                S.estadio = m[1]
                S.campo[m[1]] += 1
                S.revelados[m[1]] += 1
            elif m := EVOLUIU.match(acao):
                if sub:
                    S.deck -= 1  # evolução por efeito (ex.: Ascension) busca no deck
                else:
                    _tira_da_mao(S, m[2])
                S.campo[m[2]] += 1
                S.revelados[m[2]] += 1
                if acao.endswith("in the Active Spot."):
                    S.ativo = m[2]
            elif not sub and (m := re.match(r"^attached (.+) to (.+)\.$", acao)) and m[1] == m[2]:
                _tira_da_mao(S, m[1])  # Estádio Lendário: junta as duas metades (2 cartas saem da mão)
            elif m := LIGOU.match(acao):
                carta = m[1]
                if not sub:
                    _tira_da_mao(S, carta)
                    S.campo[carta] += 1
                elif re.match(rf"^{re.escape(ator)}'s .+ used ", contexto) or (
                        (tr := re.match(rf"^{re.escape(ator)} played (.+)\.$", contexto))
                        and tr[1] not in MOVEM_ENERGIA and not S.campo[tr[1]]):
                    # do deck: habilidade/ataque (Azurill, Burning Charge) ou Treinador (Crispin)
                    S.deck -= 1
                    S.campo[carta] += 1
                # demais casos (Handheld Fan, Zinnia's Trust, Energy Switch): Energia movida dentro do campo
                S.revelados[carta] += 1
            elif acao.startswith("played ") and acao.endswith("."):
                carta = acao[len("played "):-1]
                if S.campo[carta] and carta not in S.mao:
                    pass  # habilidade de Pokémon/Estádio em jogo mostrada como "played"
                elif S.estadio == carta and not S.mao[carta]:
                    pass
                else:
                    _tira_da_mao(S, carta)
                    S.descarte[carta] += 1
                    S.revelados[carta] += 1
            # Recuo não muda a contagem: a Energia descartada vem na linha "discarded from".

        if turno and foto_pendente and t.startswith(f"{eu} drew") and not sub:
            fotos.append(foto())
            acoes = fotos[-1].acoes
            foto_pendente = False
            continue
        if acoes is not None and linha.strip():
            acoes.append(linha)
    return fotos, L[eu].ocultas_usadas[:7]


def _tira_da_mao(S: Lado, carta):
    """Uma carta sai da mão: da parte nomeada, ou da parte escondida (e então fica registrada)."""
    S.mao_n -= 1
    if S.mao[carta] > 0:
        S.mao[carta] -= 1
        S.mao = +S.mao
    elif S.mao_oculta > 0:
        S.mao_oculta -= 1
        S.ocultas_usadas.append(carta)


def formatar(f: Foto, eu: str, op: str):
    def cartas(d):
        return ", ".join(f"{n}x {c}" if n > 1 else c for c, n in sorted(d.items())) or "—"
    E, O = f.eu, f.oponente
    mao_n = sum(E["mao"].values()) + E["mao_oculta"]
    out = [
        f"### T{f.turno} — início do turno de {eu} (depois da compra)",
        f"- Prizes restantes: {eu} {E['prizes']} · {op} {O['prizes']}",
        f"- Minha mão ({mao_n}){' [parte deduzida das jogadas, após mulligan]' if E['mao_deduzida'] else ''}: "
        f"{cartas(E['mao'])}" + (f" + {E['mao_oculta']} não nomeadas (mulligan)" if E["mao_oculta"] else ""),
        f"- Meu Ativo: {E['ativo'] or '?'} · Em jogo: {cartas(E['campo'])}",
        f"- Meu descarte: {cartas(E['descarte'])}",
        f"- Deck: {E['deck']} cartas · Desconhecidas (deck + prizes): {sum(f.desconhecidas.values())} → {cartas(f.desconhecidas)}",
        f"- Oponente: Ativo {O['ativo'] or '?'} · em jogo: {cartas(O['campo'])} · Estádio: {O['estadio'] or E['estadio'] or '—'}",
        f"- Mão do oponente: {O['mao_n']} cartas (contadas jogada a jogada)",
        f"- Oponente já revelou (nomes): {', '.join(sorted(O['revelados'])) or '—'}",
        f"- Oponente descarte: {cartas(O['descarte'])}",
    ]
    if f.aviso:
        out.append(f"- ⚠ {f.aviso}")
    out += ["- O que eu fiz neste turno:"] + [f"    {a}" for a in f.acoes if not a.endswith("'s Turn")]
    return "\n".join(out)
