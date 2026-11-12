# TCG Helper

Companheiro de partidas para o Pokémon TCG Live: registra partidas a partir do Battle Log e guarda o histórico localmente. Visão completa em [PROJETO.md](PROJETO.md); investigação do formato do log em [docs/fase-0-investigacao.md](docs/fase-0-investigacao.md).

Requer só Python 3.10+ (sem dependências).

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
python3 -m tcghelper painel
```

Vitórias por ordem de jogada e por matchup, duração, prizes, mulligans e uso de cada carta do deck. A saída é texto, pronta para colar numa conversa com o Claude.

- Lista do deck: [decks/kangaskhan-crustle.txt](decks/kangaskhan-crustle.txt) (formato do Live/Limitless, com ou sem código de coleção).
- Nomes de arquétipo do oponente: [arquetipos.txt](arquetipos.txt). Editar vale também para as partidas antigas.

## Probabilidades

```bash
python3 -m tcghelper chance 53 4 6
```

`N K n`: N cartas que você não viu (deck + prizes), K cópias da carta entre elas, n compras. Como os prizes são uma amostra aleatória, use n = prizes restantes para a chance de a carta estar nos prizes.

## Testes

```bash
python3 -m unittest
```

Cada log real novo vai para `amostras/logs/` e ganha um teste em `tests/`.
