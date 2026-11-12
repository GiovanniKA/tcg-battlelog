"""Parser do Battle Log do Pokémon TCG Live (texto colado do jogo, em inglês)."""

import re
from dataclasses import dataclass, field

ABERTURA = re.compile(r"^(.+) drew 7 cards for the opening hand\.$")
MULLIGAN = re.compile(r"^(.+) took a mulligan\.$")
PRIMEIRO = re.compile(r"^(.+) decided to go (first|second)\.$")
TURNO = re.compile(r"^(.+)'s Turn$")
PRIZE = re.compile(r"^(.+) took (a|\d+) Prize cards?\.$")
VITORIA = re.compile(r"^(.*?)\s*(\S+) wins\.$")
POKEMON_NO_CAMPO = re.compile(r"^(.+?) to the (?:Active Spot|Bench)\.$")
EVOLUCAO = re.compile(r"^.+? to (.+?) (?:on the Bench|in the Active Spot)\.$")
POSSESSIVO = re.compile(r"^(.+?) (?:used |is now in the Active Spot\.)")


@dataclass
class Partida:
    eu: str | None = None
    oponente: str | None = None
    comecou: str | None = None
    vencedor: str | None = None
    motivo: str | None = None
    turnos: int = 0
    prizes: dict = field(default_factory=dict)
    mulligans: dict = field(default_factory=dict)
    mao_inicial: list | None = None
    jogadas: list = field(default_factory=list)  # (turno, carta) que saíram da minha mão; turno 0 = Setup
    pokemon_oponente: list = field(default_factory=list)

    @property
    def resultado(self):
        if self.vencedor is None:
            return None
        return "vitoria" if self.vencedor == self.eu else "derrota"


def _bullets(linha):
    return [c.strip() for c in linha.strip()[1:].split(",") if c.strip()]


def parse(texto: str) -> Partida:
    linhas = texto.replace("’", "'").splitlines()
    p = Partida()

    # 1ª passada: quem sou eu (a única mão inicial listada) e quem é o oponente.
    jogadores = []
    for i, linha in enumerate(linhas):
        m = ABERTURA.match(linha)
        if m:
            jogadores.append(m[1])
            if i + 2 < len(linhas) and linhas[i + 2].strip().startswith("•"):
                p.eu = m[1]
                p.mao_inicial = _bullets(linhas[i + 2])
    if p.eu is None or len(jogadores) != 2:
        raise ValueError("Não encontrei a mão inicial listada de um dos jogadores.")
    p.oponente = next(j for j in jogadores if j != p.eu)
    p.prizes = {p.eu: 0, p.oponente: 0}
    p.mulligans = {p.eu: 0, p.oponente: 0}

    turno = 0
    meus_pokemon = set()  # para distinguir habilidade ("played Dudunsparce.") de carta jogada

    def ver_pokemon_oponente(nome):
        if nome not in p.pokemon_oponente:
            p.pokemon_oponente.append(nome)

    for linha in linhas:
        if not linha.strip() or linha.startswith(" "):
            continue  # linha em branco ou lista de cartas (tratadas acima)
        sub = linha.startswith("- ")
        texto_linha = linha[2:] if sub else linha

        if m := TURNO.match(linha):
            turno += 1
            p.turnos = turno
            continue
        if m := PRIMEIRO.match(linha):
            p.comecou = m[1] if m[2] == "first" else next(j for j in jogadores if j != m[1])
            continue
        if m := MULLIGAN.match(linha):
            p.mulligans[m[1]] += 1
            if m[1] == p.eu:
                p.mao_inicial = None  # o log não mostra a nova mão
            continue
        if m := PRIZE.match(linha):
            p.prizes[m[1]] += 1 if m[2] == "a" else int(m[2])
            continue
        if m := VITORIA.match(linha):
            p.motivo, p.vencedor = m[1] or None, m[2]
            continue

        for jogador in (p.eu, p.oponente):
            if texto_linha.startswith(jogador + " "):
                ator, acao = jogador, texto_linha[len(jogador) + 1:]
                break
            if texto_linha.startswith(jogador + "'s "):
                ator, acao = jogador, None
                if jogador == p.oponente and (m := POSSESSIVO.match(texto_linha[len(jogador) + 3:])):
                    ver_pokemon_oponente(m[1])
                break
        else:
            continue
        if acao is None:
            continue

        carta = None
        if acao.startswith("played "):
            resto = acao[len("played "):]
            if m := POKEMON_NO_CAMPO.match(resto):
                carta = m[1]
                (meus_pokemon.add if ator == p.eu else ver_pokemon_oponente)(carta)
            elif resto.endswith(" to the Stadium spot."):
                carta = resto[: -len(" to the Stadium spot.")]
            else:
                carta = resto.rstrip(".")
                if ator == p.eu and carta in meus_pokemon:
                    carta = None  # habilidade mostrada como "played"
        elif acao.startswith("attached "):
            carta = acao[len("attached "):].split(" to ")[0]
        elif acao.startswith("evolved ") and (m := EVOLUCAO.match(acao)):
            carta = m[1]
            (meus_pokemon.add if ator == p.eu else ver_pokemon_oponente)(carta)
            if sub:
                carta = None  # evolução por efeito (ex.: Ascension): a carta veio do deck

        if carta and ator == p.eu and not sub:
            p.jogadas.append((turno, carta))

    return p
