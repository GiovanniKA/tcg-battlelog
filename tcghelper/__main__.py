"""Uso:
  pbpaste | python3 -m tcghelper registrar     # registra o Battle Log copiado
  python3 -m tcghelper registrar arquivo.txt
  python3 -m tcghelper listar
  python3 -m tcghelper painel                  # estatísticas (texto pronto para colar no Claude)
  python3 -m tcghelper chance N K n            # N desconhecidas, K cópias, n compras (ou prizes restantes)
"""

import json
import sys

from . import analise, historico
from .probabilidade import exatamente, pelo_menos


def resumo(p):
    ordem = "1º" if p.comecou == p.eu else "2º"
    return (
        f"{p.resultado or '?'} vs {p.oponente} ({', '.join(p.pokemon_oponente) or '?'}) | "
        f"fui {ordem} | prizes {p.prizes[p.eu]}x{p.prizes[p.oponente]} | {p.turnos} turnos"
    )


def main(args):
    if not args or args[0] not in ("registrar", "listar", "painel", "chance"):
        print(__doc__)
        return 1
    if args[0] == "chance":
        N, K, n = map(int, args[1:4])
        print(f"Pelo menos 1: {100 * pelo_menos(N, K, n):.1f}%")
        for k in range(min(K, n) + 1):
            print(f"  exatamente {k}: {100 * exatamente(N, K, n, k):.1f}%")
        return 0
    con = historico.conectar()
    if args[0] == "painel":
        print(analise.painel(historico.listar(con), analise.ler_deck(), analise.ler_arquetipos()))
    elif args[0] == "registrar":
        log = open(args[1], encoding="utf-8").read() if len(args) > 1 else sys.stdin.read()
        p, nova = historico.registrar(con, log)
        print(("Registrada: " if nova else "Já estava registrada: ") + resumo(p))
    else:
        for r in historico.listar(con):
            ordem = "1º" if r["comecei"] else "2º"
            pokes = ", ".join(json.loads(r["pokemon_oponente"]))
            print(f"#{r['id']} {r['registrada_em'][:10]} {r['resultado']:8} vs {r['oponente']} ({pokes}) | "
                  f"fui {ordem} | prizes {r['prizes_eu']}x{r['prizes_oponente']} | {r['turnos']} turnos")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
