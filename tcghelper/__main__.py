"""Uso:
  pbpaste | python3 -m tcghelper registrar     # registra o Battle Log copiado
  python3 -m tcghelper registrar arquivo.txt
  python3 -m tcghelper listar
"""

import json
import sys

from . import historico


def resumo(p):
    ordem = "1º" if p.comecou == p.eu else "2º"
    return (
        f"{p.resultado or '?'} vs {p.oponente} ({', '.join(p.pokemon_oponente) or '?'}) | "
        f"fui {ordem} | prizes {p.prizes[p.eu]}x{p.prizes[p.oponente]} | {p.turnos} turnos"
    )


def main(args):
    if not args or args[0] not in ("registrar", "listar"):
        print(__doc__)
        return 1
    con = historico.conectar()
    if args[0] == "registrar":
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
