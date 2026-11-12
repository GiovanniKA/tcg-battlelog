# O conselho de análise

O conselho é o time de agentes do Claude Code que revisa as partidas depois que elas acabam. Ele é coordenado pela skill `/analisar` (o treinador-chefe). Cada membro tem um papel estreito e um padrão de qualidade comum. O app fornece os fatos (log, estado por turno, chances, validação de regras); os agentes fornecem o julgamento.

## Membros

| Membro | Arquivo | Papel |
|---|---|---|
| Treinador-chefe | `.claude/skills/analisar/SKILL.md` | Gera o dossiê, chama o time, resolve divergências, passa pelo revisor e entrega o relatório |
| Analista de jogadas | `.claude/agents/analista-jogadas.md` | Decisões turno a turno, sem hindsight, com leitura do oponente |
| Analista de deck | `.claude/agents/analista-deck.md` | Lista: sinais, consistência, mudanças (só com 5 partidas ou mais, validadas) |
| Analista de matchups | `.claude/agents/analista-matchups.md` | Arquétipos, lista provável do oponente, plano de jogo |
| Professor | `.claude/agents/professor.md` | Transforma as análises num relatório que ensina: 3 lições com regra prática, perguntas e acompanhamento entre relatórios (`relatorios/padroes.md`) |
| Revisor | `.claude/agents/revisor.md` | Reprova erro de regra, hindsight, conta errada, conselho genérico e falta de amostra |

## Fluxo

```
tcghelper exportar → dossiê (lista, painel, estado de cada turno, log)
        │
        ├─ analista-jogadas (um por partida)
        ├─ analista-deck
        └─ analista-matchups
        │
   treinador-chefe: junta, confere divergências no dossiê
        │
   professor: escreve o relatório para o jogador
        │
   revisor: APROVADO / REPROVADO (até 2 rodadas de correção)
        │
   relatorios/<data>-<escopo>.md
```

## Fontes de verdade
1. O log e o estado reconstruído (`tcghelper estado`).
2. O texto das cartas (`cartas/`, sempre com URL).
3. A base de conhecimento (`conhecimento/`): regras, regras avançadas, fundamentos, teoria de jogo, estatística, meta, guia do deck, jogadas de pros, como analisar e ensinar.
4. Ferramentas do app: `chance`, `troca`, `validar`, `painel`.

Opinião sem uma dessas fontes não entra no relatório.

## Como acrescentar um membro
1. Crie `.claude/agents/<nome>.md`, com frontmatter `name`, `description` e `tools` e as seções "Antes de opinar", "Regras de trabalho" e "O que entregar".
2. Inclua-o no fluxo da skill `analisar` e nesta tabela.
3. Rode `/analisar` numa partida já analisada e compare com o relatório anterior.
