"""TCG Helper — linha de comando.

Uso:
  python3 -m tcghelper deck definir "Nome" [lista.txt]  # deck atual (lista do arquivo ou da entrada padrão)
  python3 -m tcghelper deck                     # mostra o deck atual
  python3 -m tcghelper deck listar              # decks e versões
  python3 -m tcghelper deck atribuir DECK_ID PARTIDA_ID ...  # corrige o deck de partidas já registradas

  pbpaste | python3 -m tcghelper registrar     # registra o Battle Log copiado (no deck atual)
  python3 -m tcghelper registrar arquivo.txt
  python3 -m tcghelper listar
  python3 -m tcghelper painel [--deck "Nome" | --todos]  # padrão: deck atual (todas as versões)
  python3 -m tcghelper exportar [todas|ID ...]  # dossiê para o conselho (padrão: última; todas = do deck atual)
  python3 -m tcghelper estado ID [TURNO]       # o que eu sabia no início de cada turno meu (sem hindsight)
  python3 -m tcghelper chance N K n            # N desconhecidas, K cópias, n compras (ou prizes restantes)
  python3 -m tcghelper validar                 # checa a lista do deck atual contra as regras
  python3 -m tcghelper troca "-1 Carta A" "+1 Carta B"   # testa uma troca na lista atual (regras e 60 cartas)
  python3 -m tcghelper web [--porta N] [--sem-abrir]     # site local "Professor de Bolso" (só em 127.0.0.1)
"""

import os
import sqlite3
import sys
import webbrowser
from contextlib import closing
from pathlib import Path

from . import analise, estado, historico, regras, web
from .probabilidade import exatamente, pelo_menos

SEM_DECK = 'Nenhum deck definido. Use: deck definir "Nome" lista.txt'


class ErroDeUso(Exception):
    """Erro de entrada do usuário: vira mensagem curta, sem traceback."""


# ---------- formatação ----------

def resumo(p):
    ordem = "1º" if p.comecou == p.eu else "2º"
    return (
        f"{p.resultado or '?'} vs {p.oponente} ({', '.join(p.pokemon_oponente) or '?'}) | "
        f"fui {ordem} | prizes {p.prizes[p.eu]}x{p.prizes[p.oponente]} | {p.turnos} turnos"
    )


def nome_versao(d):
    """d é a tupla de historico.deck(): (id, nome, lista, criado_em, versao)."""
    return f"{d[1]} (v{d[4]})" if d else "sem deck"


# ---------- auxiliares ----------

def _inteiro(texto, o_que):
    try:
        return int(texto)
    except ValueError:
        raise ErroDeUso(f"{o_que} precisa ser um número inteiro (recebi '{texto}').") from None


def _ler_texto(args, indice):
    """Texto do arquivo em args[indice] ou, se não houver, da entrada padrão."""
    if len(args) > indice:
        try:
            return Path(args[indice]).read_text(encoding="utf-8")
        except OSError as e:
            raise ErroDeUso(f"Não consegui ler '{args[indice]}': {e.strerror}.") from None
    return sys.stdin.read()


def _ultima_versao(con, nome):
    ids = [i for i, n, *_ in historico.listar_decks(con) if n == nome]
    return historico.deck(con, ids[-1]) if ids else None


def _deck_atual_ou_erro(con):
    d = historico.deck_atual(con)
    if not d:
        raise ErroDeUso(SEM_DECK)
    return d


# ---------- comandos ----------

def cmd_deck(con, args):
    if not args:
        d = _deck_atual_ou_erro(con)
        print(f"Deck atual: {nome_versao(d)}, desde {d[3][:10]}\n\n{d[2]}")
    elif args[0] == "definir" and len(args) >= 2:
        lista = _ler_texto(args, 2)
        cartas = analise.ler_lista(lista)
        if not cartas:
            raise ErroDeUso("Não encontrei cartas na lista (formato: '4 Nome da Carta').")
        deck_id, nova = historico.definir_deck(con, args[1], lista)
        print(("Nova versão: " if nova else "Deck atual (lista igual à última versão): ")
              + nome_versao(historico.deck(con, deck_id)))
        for problema in regras.validar(cartas):
            print(f"Atenção: {problema}")
    elif args[0] == "listar":
        atual = historico.deck_atual(con)
        for i, nome, versao, criado, n in historico.listar_decks(con):
            marca = " ← atual" if atual and atual[0] == i else ""
            print(f"#{i} {nome} (v{versao}) — criado {criado[:10]}, {n} partida(s){marca}")
    elif args[0] == "atribuir" and len(args) >= 3:
        deck_id = _inteiro(args[1], "DECK_ID")
        ids = [_inteiro(a, "PARTIDA_ID") for a in args[2:]]
        try:
            historico.atribuir(con, deck_id, ids)
        except ValueError as e:
            raise ErroDeUso(str(e)) from None
        print(f"{len(ids)} partida(s) ligada(s) a {nome_versao(historico.deck(con, deck_id))}.")
    else:
        raise ErroDeUso(__doc__)


def cmd_registrar(con, args):
    try:
        p, nova = historico.registrar(con, _ler_texto(args, 0))
    except ValueError as e:
        raise ErroDeUso(f"Não parece um Battle Log do Live: {e}") from None
    atual = historico.deck_atual(con)
    print(("Registrada: " if nova else "Já estava registrada: ") + resumo(p) + f" | deck: {nome_versao(atual)}")
    if not atual:
        print(f"Aviso: {SEM_DECK} (e deck atribuir para esta partida).")
    elif fora := sorted(p.cartas_vistas - set(analise.ler_lista(atual[2]))):
        print(f"Aviso: cartas fora da lista do deck atual ({', '.join(fora)}). Trocou de deck ou de lista?")
    arquetipos = analise.ler_arquetipos()
    if p.pokemon_oponente and not any(chave in p.pokemon_oponente for chave, _ in arquetipos):
        print(f"Dica: arquétipo do oponente não reconhecido ({', '.join(p.pokemon_oponente)}). "
              f"Para nomeá-lo, acrescente ao arquetipos.txt uma linha como: {p.pokemon_oponente[-1]} = <Nome do deck>")


def cmd_listar(con, args):
    for i, data, p in historico.listar(con):
        print(f"#{i} {data[:10]} {resumo(p)} | {nome_versao(historico.deck_da_partida(con, i))}")


def cmd_painel(con, args):
    if args[:1] == ["--todos"]:
        d = historico.deck_atual(con)
        partidas, titulo = [p for _, _, p in historico.listar(con)], "todos os decks"
    else:
        nome = args[1] if args[:1] == ["--deck"] and len(args) > 1 else _deck_atual_ou_erro(con)[1]
        d = _ultima_versao(con, nome)
        if not d:
            raise ErroDeUso(f"Deck '{nome}' não encontrado (veja: deck listar).")
        partidas, titulo = [p for _, _, p in historico.listar(con, nome)], nome
    print(f"Deck: {titulo} — uso de cartas comparado com {nome_versao(d)}\n")
    print(analise.painel(partidas, analise.ler_lista(d[2]) if d else {}, analise.ler_arquetipos()))


def cmd_exportar(con, args):
    atual = historico.deck_atual(con)
    if args == ["todas"]:
        itens = historico.listar(con, atual[1]) if atual else historico.listar(con)
    elif args:
        ids = {_inteiro(a, "ID") for a in args}
        itens = [x for x in historico.listar(con) if x[0] in ids]
    else:
        itens = historico.listar(con)[-1:]
    if not itens:
        raise ErroDeUso("Nenhuma partida encontrada para exportar.")
    d = historico.deck_da_partida(con, itens[-1][0]) or atual
    print(analise.dossie(itens, analise.ler_lista(d[2]) if d else {}, analise.ler_arquetipos(), nome_versao(d)))


def cmd_estado(con, args):
    if not args:
        raise ErroDeUso("Uso: estado ID [TURNO]")
    pid = _inteiro(args[0], "ID")
    turno = _inteiro(args[1], "TURNO") if len(args) > 1 else None
    achada = [p for i, _, p in historico.listar(con) if i == pid]
    if not achada:
        raise ErroDeUso(f"Partida {pid} não encontrada.")
    p, d = achada[0], historico.deck_da_partida(con, pid) or historico.deck_atual(con)
    for f in estado.reconstruir(p.log, analise.ler_lista(d[2]) if d else {}):
        if turno is None or f.turno == turno:
            print(estado.formatar(f, p.eu, p.oponente) + "\n")


def cmd_chance(con, args):
    if len(args) != 3:
        raise ErroDeUso("Uso: chance N K n")
    N, K, n = (_inteiro(a, nome) for a, nome in zip(args, "NKn"))
    try:
        print(f"Pelo menos 1: {100 * pelo_menos(N, K, n):.1f}%")
        for k in range(min(K, n) + 1):
            print(f"  exatamente {k}: {100 * exatamente(N, K, n, k):.1f}%")
    except ValueError as e:
        raise ErroDeUso(str(e)) from None


def cmd_validar_ou_troca(con, args, troca):
    d = _deck_atual_ou_erro(con)
    lista, problemas = analise.ler_lista(d[2]), []
    if troca:
        lista, problemas = regras.aplicar_troca(lista, args)
    problemas += regras.validar(lista)
    print(f"{nome_versao(d)}{' com a troca ' + ' '.join(args) if troca else ''}:")
    print("OK, legal." if not problemas else "\n".join(f"- {p}" for p in problemas))
    return 1 if problemas else 0


def cmd_web(con, args):
    porta, abrir = web.PORTA_PADRAO, "--sem-abrir" not in args
    args = [a for a in args if a != "--sem-abrir"]
    if args[:1] == ["--porta"] and len(args) == 2:
        porta = _inteiro(args[1], "A porta")
    elif args:
        raise ErroDeUso("Uso: web [--porta N] [--sem-abrir]")
    caminho_db = con.execute("PRAGMA database_list").fetchone()[2]  # o mesmo banco que o CLI abriu
    try:
        srv = web.criar_servidor(caminho_db, porta)
    except (OSError, OverflowError) as e:
        raise ErroDeUso(f"Não consegui abrir a porta {porta}: {e}. Tente: web --porta 8766") from None
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    print(f"Professor de Bolso em {url} (Ctrl+C para encerrar)")
    if abrir:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nEncerrado.")
    finally:
        srv.server_close()


COMANDOS = {
    "deck": cmd_deck,
    "registrar": cmd_registrar,
    "listar": cmd_listar,
    "painel": cmd_painel,
    "exportar": cmd_exportar,
    "estado": cmd_estado,
    "chance": cmd_chance,
    "validar": lambda con, args: cmd_validar_ou_troca(con, args, troca=False),
    "troca": lambda con, args: cmd_validar_ou_troca(con, args, troca=True),
    "web": cmd_web,
}


def main(args, caminho_db=historico.DB_PADRAO):
    if not args or args[0] not in COMANDOS:
        print(__doc__)
        return 1
    try:
        with closing(historico.conectar(caminho_db)) as con:
            return COMANDOS[args[0]](con, args[1:]) or 0
    except ErroDeUso as e:
        print(e, file=sys.stderr)
        return 2
    except sqlite3.Error as e:
        print(f"Erro no banco de dados ({caminho_db}): {e}", file=sys.stderr)
        return 3
    except BrokenPipeError:
        # A saída foi fechada antes do fim (ex.: "| head"). Não é erro do usuário.
        sys.stdout = open(os.devnull, "w")
        return 0


def run():
    """Ponto de entrada do comando `tcghelper` (instalado com pip install -e .)."""
    sys.exit(main(sys.argv[1:]))


if __name__ == "__main__":
    run()
