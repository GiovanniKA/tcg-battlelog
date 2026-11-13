# Estudo: kagd/pokemon-tcg-battle-replay (2026-11-13)

Repositório: https://github.com/kagd/pokemon-tcg-battle-replay. É TypeScript, de abril de 2025, tem 11 commits e 5 estrelas, e não tem licença (então não copiamos código nem amostras).

## O que é
Transforma o Battle Log do Live em JSON estruturado:
- um resumo (`battle.json`);
- uma linha do tempo por turno (`battle-by-turn.json`), pensada para "replay".

**O parser é um LLM** (Azure OpenAI): um prompt para o setup e outro por turno, ambos com temperatura 0,7. Uma segunda chamada ao modelo confere se nenhuma ação ficou de fora. Ele tenta até 3 vezes, com espera crescente entre as tentativas.

## Comparação com o TCG Helper
| Ponto | battle-replay | TCG Helper |
|---|---|---|
| Parser | LLM, 2 chamadas por turno e até 3 tentativas | Determinístico, só biblioteca padrão, testado com 8 logs reais |
| Custo por partida | Tokens a cada log (dezenas de chamadas numa partida longa) | Zero para registrar; o LLM só entra no julgamento (conselho) |
| Reprodutibilidade | Varia entre execuções (temperatura 0,7); no exemplo, `cardsInHandEndOfTurn` saiu 0/0, o que está errado | Mesmo resultado sempre; a conta do estado fecha em todos os logs |
| Mão do oponente | Pede ao modelo e erra | Contada jogada a jogada (`estado`), conferida com o Powerful Hand |
| Formato de saída | JSON tipado (ações, local, prizes por turno) | Objetos Python e Markdown; ainda sem JSON de eventos |

**Conclusão:** a nossa escolha (parser determinístico e IA só para analisar) é mais barata, mais rápida e mais confiável. O lado deles que vale copiar é a forma, não o método.

## O que aprendemos e aplicamos
1. **Logs antigos numeram o turno** (`Turn # 1 - Fulano's Turn`). O `estado` não reconhecia esse formato e deixaria de montar o que o jogador sabia em cada turno, sem dar erro.
   - Corrigido no `parser` e no `estado`, com teste.
2. **Economia no conselho.** Eles quebram o log por turno para caber no limite do modelo. O equivalente para nós: cada analista de jogadas recebe só o dossiê da sua partida (cerca de 440 linhas, contra cerca de 2.400 do dossiê completo de 8 partidas).
   - Aplicado na skill `analisar`.

## O que vale fazer (registrado em PROXIMOS-PASSOS.md)
1. **Exportar JSON de eventos** (`tcghelper exportar --json`): uma linha do tempo tipada por turno, com ação, carta, local, alvo e prizes, mais o estado de cada turno. Alimenta a API da beta e uma aba **Replay** no site.
2. **Aba Replay no site:** avançar turno a turno pela partida, mostrando a mesa e as mãos (a sua e a contagem da dele) com os snapshots que o `estado` já produz.
3. **Cobertura do log:** um contador de linhas que nem o parser nem o `estado` entenderam, mostrado no `registrar`. É a versão determinística do "validador de completude" deles. Avisa quando o Live mudar o formato do log ou aparecer uma carta com texto novo.
4. **Bug conhecido do Live:** segundo eles, quando o Iono é jogado, o log mostra a compra duas vezes para o mesmo jogador, em vez de uma para cada. Ainda não temos log com Iono; quando aparecer, conferir e tratar como as outras armadilhas em `docs/fase-0-investigacao.md`.
