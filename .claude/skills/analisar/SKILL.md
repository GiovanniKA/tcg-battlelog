---
name: analisar
description: Treinador-chefe do Pokémon TCG Live — reúne o time de analistas (jogadas, deck, matchups) e o revisor sobre partidas registradas no tcghelper e entrega um relatório profundo, sem hindsight e dentro das regras. Use quando o usuário pedir para analisar partidas ("/analisar", "/analisar todas", "/analisar 3 5").
---

# /analisar — treinador-chefe

Argumentos: vazio = última partida; `todas` = todas as partidas do deck atual; números = IDs de `python3 -m tcghelper listar`.

Só análise **pós-partida**. Durante uma partida, recuse (seção 3 do PROJETO.md).

## Padrão de qualidade (vale para tudo)
- **Sem hindsight:** cada decisão é julgada com o estado daquele turno (seção "O que eu sabia" do dossiê).
- **Regras sempre checadas:** toda mudança de lista passa por `python3 -m tcghelper troca`, e toda alternativa de jogada tem de ser legal.
- **Mudança de lista:** só com 5 ou mais partidas da versão atual do deck, e justificada por dados **e** teoria.
- **Leitura do oponente:** a partir das cartas que ele revelou, comparadas com o meta.
- **O porquê antes do veredito:** sem conselho genérico. Quando faltar contexto, pergunte ao jogador.
- **Base:** `conhecimento/` (regras, regras avançadas, fundamentos, teoria de jogo, estatística, meta, guia do deck, jogadas de pros, como analisar e ensinar) e `cartas/`.
- Fluxo e papéis: `docs/conselho.md`.

## Passos

1. **Dossiê.** Na raiz do projeto:
   ```bash
   mkdir -p relatorios && python3 -m tcghelper exportar <argumentos> > relatorios/dossie-<AAAA-MM-DD>-<escopo>.md
   ```
   `<escopo>` = `ultima`, `todas` ou os IDs unidos por `-`. Se falhar ou não houver partidas, pare e avise.

2. **Time em paralelo.** Numa única mensagem, chame com o caminho do dossiê:
   - `analista-jogadas`: com várias partidas, rode um agente por partida (no máximo 4 em paralelo). Comece pelas derrotas e pelas partidas mais longas.
   - `analista-deck`: diagnóstico da lista.
   - `analista-matchups`: um bloco por arquétipo.

3. **Rascunho.** Junte as respostas em `relatorios/<AAAA-MM-DD>-<escopo>-rascunho.md`:
   - quando os analistas discordarem, confira no dossiê e decida, dizendo por quê;
   - corte o que não tiver base no log, numa carta ou numa fonte.

4. **Professor.** Chame o `professor` com o rascunho, o dossiê e os caminhos das respostas dos especialistas. Ele reescreve o rascunho como relatório que ensina, sem mudar fatos nem vereditos.

5. **Revisão.** Chame o `revisor` com o texto do professor e o dossiê.
   - Corrija cada problema apontado.
   - Se ele reprovar por erro de regra ou por hindsight, revise de novo até aprovar (no máximo 2 rodadas).
   - O que não der para resolver vai para "Perguntas para o jogador".

6. **Relatório final.** `relatorios/<AAAA-MM-DD>-<escopo>.md`:
   ```
   # Relatório — <escopo> (<data>) — deck <nome vN>, <n> partidas
   ## Veredito
   ## Padrões de decisão (o que se repete entre as partidas, com turnos e princípio)
   ## Revisão das decisões-chave (por partida)
   ## Matchups e leitura dos oponentes
   ## Exercício para as próximas partidas
   ## A lista (sinais, chances, mudanças só se ≥5 partidas; saída do validador)
   ## Perguntas para o jogador
   ## O que observar nas próximas partidas
   ## Limites desta análise
   ```
   Apague o rascunho.

7. **Resposta.** Mostre ao jogador o veredito, os padrões principais, as perguntas e as mudanças de lista (se houver), com o link do relatório.
