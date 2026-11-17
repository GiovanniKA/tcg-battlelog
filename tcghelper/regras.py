"""Regras de construção de deck (Standard) checadas por código, para nenhuma sugestão sair ilegal.

- 60 cartas exatas.
- No máximo 4 cópias com o mesmo nome, exceto Energia básica (Energia Especial conta no limite).
- No máximo 1 carta ACE SPEC. O app não tem banco de cartas: uma carta conta como ACE SPEC quando o
  resumo dela em cartas/<Nome>.md diz "ACE SPEC".
"""

import re
from pathlib import Path

CARTAS = Path(__file__).resolve().parent.parent / "cartas"
TIPOS_BASICOS = ("Grass", "Fire", "Water", "Lightning", "Psychic", "Fighting", "Darkness", "Metal")


def energia_basica(nome):
    nome = re.sub(r"^Basic ", "", nome)
    return nome in {f"{t} Energy" for t in TIPOS_BASICOS}


def arquivo_da_carta(nome):
    """Caminho de cartas/<nome>.md, ou None se o nome tentar sair da pasta (ex.: "../x")."""
    if not nome or "/" in nome or "\\" in nome or nome.startswith("."):
        return None
    f = (CARTAS / f"{nome}.md").resolve()
    return f if f.parent == CARTAS.resolve() else None


# Palavra que denuncia o tipo no começo do arquivo da carta, em ordem de prioridade.
_PISTAS = (("apoiador", ("apoiador", "supporter")), ("estadio", ("estádio", "stadium")),
           ("ferramenta", ("ferramenta", "pokémon tool")), ("item", ("item",)),
           ("pokemon", (" hp", "básico", "basic pokémon", "estágio", "stage ", "evolui", "habilidade", "ataque")))


def tipo_da_carta(nome, pokemon=()):
    """'pokemon', 'apoiador', 'item', 'ferramenta', 'estadio', 'energia' ou None (carta sem arquivo ou sem pista).

    pokemon: nomes que já se sabe serem Pokémon (seção "Pokémon:" da lista, Pokémon que o log pôs em jogo).
    Para o resto, lê o começo de cartas/<nome>.md. Serve só para desenhar a carta no site; não decide regra.
    """
    if nome in pokemon:
        return "pokemon"
    if nome.endswith(" Energy"):
        return "energia"
    f = arquivo_da_carta(nome)
    if not f or not f.is_file():
        return None
    linhas = f.read_text(encoding="utf-8").lower().splitlines()
    for trecho in (linhas[0] if linhas else "", "\n".join(linhas[:4])):  # o título manda; depois, as primeiras linhas
        for tipo, pistas in _PISTAS:
            if any(pista in trecho for pista in pistas):
                return tipo
    return None


def pokemon_da_lista(lista: str):
    """Nomes da seção "Pokémon:" de uma lista de deck no formato do Live."""
    nomes, dentro = set(), False
    for linha in lista.splitlines():
        if re.match(r"^\s*\w[\wé ]*:\s*\d*\s*$", linha):
            dentro = linha.strip().lower().startswith("pok")
        elif dentro and (m := re.match(r"^\s*\d+\s+(.+?)\s*$", linha)):
            nomes.add(m[1])
    return nomes


def ace_spec(nome):
    f = arquivo_da_carta(nome)
    return bool(f and f.exists()) and "ACE SPEC" in f.read_text(encoding="utf-8").upper()


def validar(deck: dict):
    """Devolve a lista de problemas (vazia = deck legal)."""
    problemas = []
    total = sum(deck.values())
    if total != 60:
        problemas.append(f"O deck tem {total} cartas; precisa ter exatamente 60.")
    for carta, n in deck.items():
        if n > 4 and not energia_basica(carta):
            problemas.append(f"{carta}: {n} cópias; o máximo é 4 (só Energia básica não tem limite).")
    aces = [c for c in deck if ace_spec(c)]
    if sum(deck[c] for c in aces) > 1:
        problemas.append(f"Mais de 1 ACE SPEC: {', '.join(aces)}.")
    return problemas


def aplicar_troca(deck: dict, trocas):
    """trocas: ["-1 Jumbo Ice Cream", "+1 Dwebble", ...]. Devolve (deck_novo, problemas da troca)."""
    novo, problemas = dict(deck), []
    for t in trocas:
        m = re.match(r"^([+-])(\d+) (.+)$", t.strip())
        if not m:
            problemas.append(f"Troca mal escrita: '{t}' (use '-1 Nome' ou '+1 Nome').")
            continue
        sinal, n, carta = m[1], int(m[2]), m[3].strip()
        if sinal == "-":
            if novo.get(carta, 0) < n:
                problemas.append(f"Não dá para tirar {n} {carta}: a lista tem {novo.get(carta, 0)}.")
                continue
            novo[carta] -= n
            if novo[carta] == 0:
                del novo[carta]
        else:
            novo[carta] = novo.get(carta, 0) + n
    return novo, problemas
