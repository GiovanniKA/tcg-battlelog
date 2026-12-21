# tcg-battlelog

Companheiro de partidas do **Pokémon TCG Live**. Lê o Battle Log que o jogo exporta e:
- registra cada partida no deck que você usou;
- mostra as estatísticas do deck: matchups, uso de cada carta, prizes e mulligans;
- reconstrói **o que você sabia em cada turno**, para revisar decisões sem o viés do resultado;
- reúne um **conselho de análise** (agentes do Claude Code) que estuda as partidas e escreve relatórios.

Python 3.10+, sem dependências. O leitor do log também existe como pacote à parte: [battlelog-parser](https://github.com/GiovanniKA/battlelog-parser). Mais: [visão e decisões](PROJETO.md), [próximos passos](PROXIMOS-PASSOS.md) e [formato do log](docs/fase-0-investigacao.md).

## Usar

```bash
python3 -m pip install -e .    # opcional: cria o comando `tcghelper` (sem instalar, use python3 -m tcghelper)
tcghelper deck definir "Mega Kangaskhan ex / Crustle" decks/kangaskhan-crustle.txt
pbpaste | tcghelper registrar  # no fim de cada partida, com o Battle Log copiado
```

O log não diz qual deck você usou, então o deck é definido uma vez; mudou a lista, rode de novo e nasce uma versão nova. Registrar o mesmo log duas vezes não duplica. O banco fica em `dados/historico.db`.

| Comando | O que faz |
|---|---|
| `tcghelper painel` | Estatísticas do deck atual |
| `tcghelper estado ID [TURNO]` | O que você sabia no início de cada turno |
| `tcghelper chance N K n` | Chance hipergeométrica: N cartas não vistas, K cópias, n compras |
| `tcghelper validar` | Checa a lista: 60 cartas, 4 cópias, ACE SPEC |
| `tcghelper troca "-1 A" "+1 B"` | Testa uma mudança na lista |
| `tcghelper exportar [todas\|ID ...]` | Dossiê em Markdown para o conselho |

## Conselho de análise

No Claude Code, dentro desta pasta: `/analisar`, `/analisar todas` ou `/analisar 3 5`. Cinco agentes (jogadas, deck, matchups, professor e revisor) usam a base de estudo em [conhecimento/](conhecimento/). Cada decisão é julgada só com o que se sabia naquele turno, e uma mudança de lista só é sugerida com 5 partidas ou mais. Relatórios em `relatorios/`; mais em [docs/conselho.md](docs/conselho.md).

## Testes

```bash
python3 -m unittest
```

Cada log real novo vira amostra em `amostras/logs/` e ganha um teste.

## Licença

MIT, veja [LICENSE](LICENSE). Cobre o código; marcas, nomes e imagens de cartas pertencem aos seus donos. Projeto de fã, sem vínculo com The Pokémon Company.

Feito em conjunto com o [Claude Code](https://claude.com/claude-code), usado como ferramenta de desenvolvimento.
