# tcg-battlelog

Companheiro de partidas para o **Pokémon TCG Live**. Ele lê o Battle Log que o jogo exporta e faz quatro coisas:
- registra cada partida e liga ela ao deck que você estava usando;
- mostra estatísticas do deck (matchups, uso de cada carta, prizes, mulligans);
- reconstrói **o que você sabia em cada turno**, para revisar decisões sem viés de resultado;
- reúne um **conselho de análise** (agentes do Claude Code) que estuda as partidas e escreve relatórios de coaching.

Visão e decisões: [PROJETO.md](PROJETO.md) · Próximos passos: [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md) · Conselho: [docs/conselho.md](docs/conselho.md) · Formato do log: [docs/fase-0-investigacao.md](docs/fase-0-investigacao.md)

Requer só Python 3.10+, sem dependências externas. O leitor do Battle Log também existe como pacote independente: [battlelog-parser](https://github.com/GiovanniKA/battlelog-parser).

## Instalação

```bash
python3 -m pip install -e .   # opcional: cria o comando `tcghelper`
```

Sem instalar, use `python3 -m tcghelper` no lugar de `tcghelper`. O banco fica em `dados/historico.db` (fora do Git); a variável `TCGHELPER_DB` aponta para outro arquivo.

## Uso

**1. Defina o deck.** O Battle Log não diz qual deck você usou, então você informa uma vez:
```bash
tcghelper deck definir "Mega Kangaskhan ex / Crustle" decks/kangaskhan-crustle.txt
```
Mudou a lista? Rode de novo com a lista nova: nasce uma versão nova, e as partidas antigas ficam na versão em que foram jogadas. Também há `deck` (atual), `deck listar` e `deck atribuir`.

**2. Registre cada partida.** No fim da partida, copie o Battle Log no jogo e rode:
```bash
pbpaste | tcghelper registrar
```
O app avisa se o log mostrar cartas fora da sua lista ou um arquétipo do oponente que ele não conhece. O mesmo log registrado duas vezes não duplica.

**3. Analise.**

| Comando | O que faz |
|---|---|
| `tcghelper listar` | Histórico de partidas |
| `tcghelper painel` | Estatísticas do deck atual (`--deck "Nome"`, `--todos`) |
| `tcghelper estado ID [TURNO]` | O que você sabia no início de cada turno: mão, mesa, descarte, cartas desconhecidas, o que o oponente revelou |
| `tcghelper chance N K n` | Hipergeométrica: N cartas não vistas, K cópias, n compras (ou prizes restantes) |
| `tcghelper validar` | Checa a lista contra as regras: 60 cartas, 4 cópias, ACE SPEC |
| `tcghelper troca "-1 A" "+1 B"` | Testa uma mudança na lista antes de fazê-la |
| `tcghelper exportar [todas\|ID ...]` | Dossiê em Markdown para o conselho |

Arquétipos dos oponentes têm nome em [arquetipos.txt](arquetipos.txt). Editar esse arquivo vale também para as partidas antigas.

## Conselho de análise (Claude Code)

Dentro desta pasta, no Claude Code:
```
/analisar            # última partida
/analisar todas      # todas as partidas do deck atual
/analisar 3 5        # partidas específicas
```

O conselho tem estes membros:
- analista de jogadas;
- analista de deck;
- analista de matchups;
- professor;
- revisor.

Eles se apoiam na base de estudo em [conhecimento/](conhecimento/) e no texto das cartas em [cartas/](cartas/).

O padrão das análises:
- **Sem hindsight:** cada decisão é julgada só com a informação daquele turno.
- **Regras checadas pelo app.**
- **Mudança de lista** só com 5 partidas ou mais da versão do deck.
- **Leitura do oponente** a partir das cartas que ele revelou.

Os relatórios ficam em `relatorios/`.

## Desenvolvimento

```bash
python3 -m unittest
```

Cada log real novo vira amostra em `amostras/logs/` e ganha um teste em `tests/`.

## Licença

MIT, veja [LICENSE](LICENSE). A licença cobre o código. Marcas, nomes e imagens de cartas pertencem aos seus donos.

Feito com o [Claude Code](https://claude.com/claude-code): as decisões de produto e as regras são minhas, e o código foi escrito com a IA.

Projeto de fã, sem vínculo com The Pokémon Company. Os apelidos dos adversários foram trocados.
