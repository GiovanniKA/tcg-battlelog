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

## Testes

```bash
python3 -m unittest
```

Cada log real novo vai para `amostras/logs/` e ganha um teste em `tests/`.
