"""Uso:
  python3 -m tcghelper deck definir "Nome" [lista.txt]  # deck atual (lista do arquivo ou da entrada padrão)
  python3 -m tcghelper deck                     # mostra o deck atual
  python3 -m tcghelper deck listar              # decks e versões
  python3 -m tcghelper deck atribuir DECK_ID PARTIDA_ID ...  # corrige o deck de partidas já registradas

  pbpaste | python3 -m tcghelper registrar     # registra o Battle Log copiado (no deck atual)
  python3 -m tcghelper registrar arquivo.txt
  python3 -m tcghelper listar
  python3 -m tcghelper painel [--deck "Nome" | --todos]  # padrão: deck atual (todas as versões)
  python3 -m tcghelper exportar [todas|ID ...]  # dossiê em Markdown para o time de análise (padrão: última)
  python3 -m tcghelper chance N K n            # N desconhecidas, K cópias, n compras (ou prizes restantes)
  python3 -m tcghelper estado ID [TURNO]       # o que eu sabia no início de cada turno meu (sem hindsight)
  python3 -m tcghelper validar                 # checa a lista do deck atual contra as regras
  python3 -m tcghelper troca "-1 Carta A" "+1 Carta B"   # testa uma troca na lista atual (regras e 60 cartas)
"""

import sys

from . import analise, estado, historico, regras
from .probabilidade import exatamente, pelo_menos

COMANDOS = ("deck", "registrar", "listar", "painel", "chance", "exportar", "validar", "troca", "estado")


def resumo(p):
    ordem = "1º" if p.comecou == p.eu else "2º"
    return (
        f"{p.resultado or '?'} vs {p.oponente} ({', '.join(p.pokemon_oponente) or '?'}) | "
        f"fui {ordem} | prizes {p.prizes[p.eu]}x{p.prizes[p.oponente]} | {p.turnos} turnos"
    )


def nome_versao(d):
    return f"{d[1]} (v{d[4]})" if d else "sem deck"


def ultima_versao(con, nome):
    ids = [i for i, n, *_ in historico.listar_decks(con) if n == nome]
    return historico.deck(con, ids[-1]) if ids else None


def cmd_deck(con, args):
    if not args:
        d = historico.deck_atual(con)
        if not d:
            print('Nenhum deck definido. Use: deck definir "Nome" lista.txt')
            return 1
        print(f"Deck atual: {nome_versao(d)}, desde {d[3][:10]}\n\n{d[2]}")
    elif args[0] == "definir" and len(args) >= 2:
        lista = open(args[2], encoding="utf-8").read() if len(args) > 2 else sys.stdin.read()
        total = sum(analise.ler_lista(lista).values())
        if total == 0:
            print("Não encontrei cartas na lista (formato: '4 Nome da Carta').")
            return 1
        deck_id, nova = historico.definir_deck(con, args[1], lista)
        d = historico.deck(con, deck_id)
        aviso = "" if total == 60 else f" — atenção: {total} cartas, não 60"
        print(("Nova versão: " if nova else "Deck atual (lista igual à última versão): ") + nome_versao(d) + aviso)
    elif args[0] == "listar":
        atual = historico.deck_atual(con)
        for i, nome, versao, criado, n in historico.listar_decks(con):
            marca = " ← atual" if atual and atual[0] == i else ""
            print(f"#{i} {nome} (v{versao}) — criado {criado[:10]}, {n} partida(s){marca}")
    elif args[0] == "atribuir" and len(args) >= 3:
        historico.atribuir(con, int(args[1]), [int(a) for a in args[2:]])
        print(f"{len(args) - 2} partida(s) ligada(s) a {nome_versao(historico.deck(con, int(args[1])))}.")
    else:
        print(__doc__)
        return 1
    return 0


def main(args):
    if not args or args[0] not in COMANDOS:
        print(__doc__)
        return 1
    if args[0] == "chance":
        N, K, n = map(int, args[1:4])
        print(f"Pelo menos 1: {100 * pelo_menos(N, K, n):.1f}%")
        for k in range(min(K, n) + 1):
            print(f"  exatamente {k}: {100 * exatamente(N, K, n, k):.1f}%")
        return 0
    con = historico.conectar()
    arq = analise.ler_arquetipos()
    if args[0] == "deck":
        return cmd_deck(con, args[1:])

    if args[0] in ("validar", "troca"):
        d = historico.deck_atual(con)
        if not d:
            print('Nenhum deck definido. Use: deck definir "Nome" lista.txt')
            return 1
        lista = analise.ler_lista(d[2])
        problemas = []
        if args[0] == "troca":
            lista, problemas = regras.aplicar_troca(lista, args[1:])
        problemas += regras.validar(lista)
        print(f"{nome_versao(d)}{' com a troca ' + ' '.join(args[1:]) if args[0] == 'troca' else ''}:")
        print("OK, legal." if not problemas else "\n".join(f"- {p}" for p in problemas))
        return 1 if problemas else 0

    if args[0] == "registrar":
        log = open(args[1], encoding="utf-8").read() if len(args) > 1 else sys.stdin.read()
        p, nova = historico.registrar(con, log)
        atual = historico.deck_atual(con)
        print(("Registrada: " if nova else "Já estava registrada: ") + resumo(p) + f" | deck: {nome_versao(atual)}")
        if not atual:
            print('Aviso: nenhum deck definido. Use: deck definir "Nome" lista.txt (e deck atribuir para esta partida).')
        elif fora := sorted(p.cartas_vistas - set(analise.ler_lista(atual[2]))):
            print(f"Aviso: cartas fora da lista do deck atual ({', '.join(fora)}). Trocou de deck ou de lista?")
        return 0

    if args[0] == "estado":
        pid = int(args[1])
        achada = [p for i, _, p in historico.listar(con) if i == pid]
        if not achada:
            print(f"Partida {pid} não encontrada.")
            return 1
        d = historico.deck_da_partida(con, pid) or historico.deck_atual(con)
        p = achada[0]
        for f in estado.reconstruir(p.log, analise.ler_lista(d[2]) if d else {}):
            if len(args) < 3 or f.turno == int(args[2]):
                print(estado.formatar(f, p.eu, p.oponente) + "\n")
        return 0

    if args[0] == "listar":
        for i, data, p in historico.listar(con):
            print(f"#{i} {data[:10]} {resumo(p)} | {nome_versao(historico.deck_da_partida(con, i))}")
        return 0

    if args[0] == "painel":
        if args[1:2] == ["--todos"]:
            d = historico.deck_atual(con)
            partidas, titulo = [p for _, _, p in historico.listar(con)], "todos os decks"
        else:
            nome = args[2] if args[1:2] == ["--deck"] and len(args) > 2 else (historico.deck_atual(con) or [0, None])[1]
            if nome is None:
                print('Nenhum deck definido. Use: deck definir "Nome" lista.txt, ou painel --todos.')
                return 1
            d = ultima_versao(con, nome)
            partidas, titulo = [p for _, _, p in historico.listar(con, nome)], nome
        print(f"Deck: {titulo} — uso de cartas comparado com {nome_versao(d)}\n")
        print(analise.painel(partidas, analise.ler_lista(d[2]) if d else {}, arq))
        return 0

    # exportar
    todas = historico.listar(con)
    if not todas:
        print("Nenhuma partida registrada.")
        return 1
    if args[1:] == ["todas"]:
        itens = todas
    elif args[1:]:
        ids = {int(a) for a in args[1:]}
        itens = [x for x in todas if x[0] in ids]
    else:
        itens = todas[-1:]
    d = historico.deck_da_partida(con, itens[-1][0]) or historico.deck_atual(con)
    print(analise.dossie(itens, analise.ler_lista(d[2]) if d else {}, arq, nome_versao(d)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
