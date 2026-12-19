# tcg-battlelog

Companheiro de partidas do **Pokémon TCG Live**. Lê o Battle Log que o jogo exporta e:
- registra cada partida e liga ela ao deck usado;
- mostra estatísticas do deck: matchups, uso de cada carta, prizes e mulligans;
- reconstrói **o que você sabia em cada turno**, para revisar decisões sem viés de resultado;
- reúne um **conselho de análise** (agentes do Claude Code) que estuda as partidas e escreve relatórios de coaching.

Python 3.10+, sem dependências. O leitor do log também existe como pacote independente: [battlelog-parser](https://github.com/GiovanniKA/battlelog-parser). Mais: [visão e decisões](PROJETO.md), [próximos passos](PROXIMOS-PASSOS.md), [formato do log](docs/fase-0-investigacao.md).

## Usar

```bash
python3 -m pip install -e .    # opcional: cria o comando `tcghelper` (sem instalar, use python3 -m tcghelper)
tcghelper deck definir "Mega Kangaskhan ex / Crustle" decks/kangaskhan-crustle.txt
pbpaste | tcghelper registrar  # no fim de cada partida, com o Battle Log copiado
```

O log não diz qual deck você usou, por isso o deck é definido uma vez; mudou a lista, rode de novo e nasce uma versão nova. O mesmo log registrado duas vezes não duplica. O banco fica em `dados/historico.db` (fora do Git; `TCGHELPER_DB` troca o arquivo).

| Comando | O que faz |
|---|---|
| `tcghelper listar` | Histórico de partidas |
| `tcghelper painel` | Estatísticas do deck atual (`--deck "Nome"`, `--todos`) |
| `tcghelper estado ID [TURNO]` | O que você sabia no início de cada turno |
| `tcghelper chance N K n` | Hipergeométrica: N cartas não vistas, K cópias, n compras |
| `tcghelper validar` | Checa a lista: 60 cartas, 4 cópias, ACE SPEC |
| `tcghelper troca "-1 A" "+1 B"` | Testa uma mudança na lista |
| `tcghelper exportar [todas\|ID ...]` | Dossiê em Markdown para o conselho |

Os nomes dos arquétipos dos oponentes ficam em [arquetipos.txt](arquetipos.txt).

## Conselho de análise

No Claude Code, dentro desta pasta: `/analisar` (última partida), `/analisar todas` ou `/analisar 3 5`. Cinco agentes (jogadas, deck, matchups, professor e revisor) usam a base de estudo em [conhecimento/](conhecimento/) e o texto das cartas em [cartas/](cartas/). Cada decisão é julgada só com a informação daquele turno, as regras são checadas pelo app e uma mudança de lista exige 5 partidas ou mais. Relatórios em `relatorios/`; detalhes em [docs/conselho.md](docs/conselho.md).

## Desenvolvimento

```bash
python3 -m unittest
```

Cada log real novo vira amostra em `amostras/logs/` e ganha um teste.

## Licença e avisos

MIT, veja [LICENSE](LICENSE). Cobre o código; marcas, nomes e imagens de cartas pertencem aos seus donos. Projeto de fã, sem vínculo com The Pokémon Company. Os apelidos dos adversários foram trocados.

Feito em conjunto com o [Claude Code](https://claude.com/claude-code), usado como ferramenta de desenvolvimento.
