# TCG Helper

Companheiro de partidas para o Pokémon TCG Live: registra partidas a partir do Battle Log e guarda o histórico localmente. Visão completa em [PROJETO.md](PROJETO.md); investigação do formato do log em [docs/fase-0-investigacao.md](docs/fase-0-investigacao.md).

Requer só Python 3.10+ (sem dependências).

## Deck atual

O Battle Log não diz qual deck você usou. Defina o deck uma vez e cada partida registrada fica ligada a ele:

```bash
python3 -m tcghelper deck definir "Mega Kangaskhan ex / Crustle" decks/kangaskhan-crustle.txt
```

Mudou a lista? Rode o mesmo comando com a lista nova: nasce uma versão nova, e as partidas antigas ficam na versão em que foram jogadas. `deck` mostra o atual, `deck listar` mostra todos e `deck atribuir` corrige partidas já registradas.

## Registrar uma partida

No jogo, copie o Battle Log e rode:

```bash
pbpaste | python3 -m tcghelper registrar
```

Ver o histórico:

```bash
python3 -m tcghelper listar
```

O histórico fica em `dados/historico.db` (SQLite, fora do Git). O log bruto é guardado junto, para reprocessar quando o parser melhorar. Registrar o mesmo log duas vezes não duplica.

## Painel de análise

```bash
python3 -m tcghelper painel                 # deck atual (todas as versões)
python3 -m tcghelper painel --deck "Nome"   # outro deck
python3 -m tcghelper painel --todos         # tudo junto
```

Vitórias por ordem de jogada e por matchup, duração, prizes, mulligans e uso de cada carta do deck. A saída é texto, pronta para colar numa conversa com o Claude.

- Lista do deck: [decks/kangaskhan-crustle.txt](decks/kangaskhan-crustle.txt) (formato do Live/Limitless, com ou sem código de coleção).
- Nomes de arquétipo do oponente: [arquetipos.txt](arquetipos.txt). Editar vale também para as partidas antigas.

## Probabilidades

```bash
python3 -m tcghelper chance 53 4 6
```

`N K n`: N cartas que você não viu (deck + prizes), K cópias da carta entre elas, n compras. Como os prizes são uma amostra aleatória, use n = prizes restantes para a chance de a carta estar nos prizes.

## Time de análise (pós-partida)

No Claude Code, dentro desta pasta:

```
/analisar            # última partida
/analisar todas      # histórico inteiro
/analisar 3 5        # partidas específicas (IDs do listar)
```

O treinador-chefe ([.claude/skills/analisar](.claude/skills/analisar/SKILL.md)) gera um dossiê com `python3 -m tcghelper exportar`, chama três analistas em paralelo ([.claude/agents](.claude/agents/)): jogadas, deck e matchups. Depois escreve o relatório em `relatorios/`. Os textos das cartas consultados ficam em `cartas/` para não buscar de novo.

## Testes

```bash
python3 -m unittest
```

Cada log real novo vai para `amostras/logs/` e ganha um teste em `tests/`.
