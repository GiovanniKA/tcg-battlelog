---
name: analisar
description: Treinador-chefe do Pokémon TCG Live — reúne o conselho (analistas de jogadas, deck e matchups, professor e revisor) sobre partidas registradas no tcghelper e entrega um relatório que ensina, sem hindsight e dentro das regras. Use quando o usuário pedir para analisar partidas ("/analisar", "/analisar todas", "/analisar 3 5").
---

# /analisar — treinador-chefe

Argumentos: vazio = última partida; `todas` = todas as partidas do deck atual; números = IDs de `python3 -m tcghelper listar`.

Só análise **pós-partida**. Durante uma partida, recuse (seção 3 do PROJETO.md). Papéis e fluxo: `docs/conselho.md`.

## Padrão de qualidade (vale para tudo)
- **Sem hindsight:** cada decisão é julgada com o estado daquele turno (seção "O que eu sabia" do dossiê).
- **Regras sempre checadas:** toda mudança de lista passa por `python3 -m tcghelper troca`, e toda alternativa de jogada tem de ser legal.
- **Mudança de lista:** só com 5 ou mais partidas da versão atual do deck, e justificada por dados **e** teoria.
- **Leitura do oponente:** a partir das cartas reveladas, comparadas com o meta (`conhecimento/meta/`).
- **O porquê antes do veredito:** nada genérico. Quando faltar contexto, pergunte ao jogador.
- **Etiqueta de origem** em toda afirmação factual.
- **Base:** `conhecimento/` (regras, regras avançadas, fundamentos, teoria de jogo, estatística, meta, guia do deck, jogadas de pros, como analisar e ensinar) e `cartas/`.

## Passos

1. **Dossiê.** Na raiz do projeto:
   ```bash
   mkdir -p relatorios && python3 -m tcghelper exportar <argumentos> > relatorios/dossie-<AAAA-MM-DD>-<escopo>.md
   ```
   `<escopo>` = `ultima`, `todas` ou os IDs unidos por `-`. Se falhar ou não houver partidas, pare e avise.
   **Economia de contexto:** para cada partida que vai para um `analista-jogadas`, gere também um dossiê só dela:
   ```bash
   python3 -m tcghelper exportar <ID> > relatorios/dossie-<AAAA-MM-DD>-<ID>.md
   ```
   Passe ao analista de jogadas só esse arquivo. O dossiê completo fica para o `analista-deck` e o `analista-matchups`, que precisam ver todas as partidas.

2. **Memória.** Leia o relatório anterior mais recente em `relatorios/` e `relatorios/padroes.md`. Se `padroes.md` não existir, crie-o com o cabeçalho `| Padrão | Partidas (turno) | Regra prática | Status |`. Passe os dois caminhos aos analistas.

3. **Especialistas em paralelo.** Numa única mensagem, chame com o caminho do dossiê:
   - `analista-matchups`: um bloco por arquétipo, com o conceito de cada matchup;
   - `analista-jogadas`: um agente por partida, cada um com o dossiê só da sua partida. No máximo 4 em paralelo, começando pelas derrotas e pelas mais longas. Junte as partidas curtas (até 6 turnos) num agente só, com os dossiês delas;
   - `analista-deck`: diagnóstico da lista.

4. **Rascunho do treinador-chefe:** `relatorios/<AAAA-MM-DD>-<escopo>-rascunho.md`.
   - Escolha as **3 lições** entre as candidatas dos analistas, por custo × frequência × treinabilidade.
   - Resolva cada divergência de forma explícita: "o analista A dizia X, o B dizia Y; fica Y porque [log Tn]".
   - Corte o que não tiver etiqueta de origem.

5. **Professor.** Chame o `professor` com o rascunho, o dossiê, o relatório anterior e `padroes.md`. Ele escreve o relatório no template abaixo, com o bloco de treinos no fim, sem mudar fatos nem vereditos.

6. **Revisão.** Chame o `revisor` com o texto do professor e o dossiê.
   - Corrija cada problema apontado.
   - Se ele reprovar por erro de regra ou por hindsight, revise de novo até aprovar (no máximo 2 rodadas).
   - O que não der para resolver vira pergunta ao jogador.

7. **Entrega.**
   - Grave `relatorios/<AAAA-MM-DD>-<escopo>.md` e apague o rascunho.
   - Atualize `relatorios/padroes.md`: cada padrão com o status novo, recorrente, em treino ou corrigido, e as partidas e turnos de onde saiu.

8. **Resposta ao jogador:** só a primeira tela (veredito, as 3 lições e as perguntas) e o link do relatório.

## Template do relatório

```
# Relatório — <escopo> (<data>) — deck <nome vN>, <n> partidas

## Veredito
<3 linhas: resultado; turno decisivo e por quê; o que pesou mais, decisão ou variância>

## As 3 lições
### 1. <regra prática em uma linha: "Se…, então…, exceto…">
- **Onde:** partida #, T<n>, situação (prizes, mesa, mão relevante) [log Tn]
- **Feito:** <sequência>
- **Alternativa:** <sequência legal>
- **Por quê:** <cenários, chance (N K n), conta de dano>
- **Tipo / confiança:** <tipo do erro> / <alta|média|baixa>
### 2. …
### 3. … (pode ser um acerto para repetir)

## Perguntas para o jogador (até 3, com as hipóteses que mudam o veredito)

## Exercício para as próximas partidas

## Acompanhamento
- Regras práticas do relatório anterior: aplicada (Tn, partida #) / não aplicada / situação não apareceu
- Padrões: <tabela padrão | partidas | status>

## Revisão detalhada das decisões (por partida)
## Matchups e leitura dos oponentes
## A lista (sinais, chances; mudanças só com 5 ou mais partidas da versão; saída do validador)
## Limites desta análise
## Treinos
<bloco ```json com os exercícios do site; formato abaixo>
```

### Bloco de treinos (alimenta a aba Treino do site)
A última seção do relatório é `## Treinos`, com um bloco ```json. Cada ponto de decisão das lições que tenha uma alternativa clara vira um exercício:

```json
[{"partida": 4, "turno": 8, "licao": 1,
  "contexto": "<o que o estado não mostra: HP restante, Energias em cada Pokémon, o que já foi revelado>",
  "alternativas": [
    {"texto": "<sequência legal>", "certo": false, "explicacao": "<o porquê, com a conta>"},
    {"texto": "<sequência legal>", "certo": true, "explicacao": "<o porquê, com a conta>",
     "jogadas": [["Festival Grounds", "Pokégear 3.0"], ["Pokégear 3.0", "Festival Grounds"]]}]}]
```

- `partida` e `turno` têm de existir em `python3 -m tcghelper estado ID TURNO`: o site monta a mão e a mesa a partir dele.
- De 2 a 4 alternativas, **todas legais** naquele estado, e exatamente uma com `"certo": true`. A linha jogada entra como alternativa.
- Nada de hindsight no `contexto` nem nas explicações. Só entra o que o relatório já sustenta com etiqueta de origem.
- `jogadas` (opcional): as sequências de cartas **jogadas da mão**, na ordem, que contam como aquela alternativa (nomes exatos do log; inclua as ordens equivalentes). Quando todas as alternativas têm `jogadas`, o site deixa o jogador montar a linha tocando nas cartas, sem ver as alternativas. Uma linha que começa por uma dessas sequências e joga mais cartas depois conta como ela. Decisões que não são cartas da mão (ir em 1º ou 2º, qual ataque usar) ficam sem `jogadas` e viram múltipla escolha.
- `buscas` (opcional, no treino): para cartas que olham o topo do deck, como o Pokégear 3.0. Formato:
  `"buscas": [{"carta": "Pokégear 3.0", "olha": 7, "pega": "apoiador", "ramos": [{"se": "A Hilda está nas 7 cartas.", "carta": "Hilda", "melhor": "…"}, {"se": "A Hilda não está.", "melhor": "…"}]}]`.
  Quando o jogador põe a carta na linha, o site sorteia o que ela mostra entre as cartas desconhecidas do turno (simulação) e deixa pegar só o tipo de `pega`. Depois da resposta, mostra cada ramo com a chance, calculada pelo servidor (hipergeométrica), e a melhor jogada nele. Exatamente um ramo fica sem `carta` (o "nenhuma das anteriores"). `melhor` é julgado com o estado do turno, sem hindsight.
- `discutivel` e `estilos` (opcionais, no treino): só quando há mais de uma linha razoável e o conselho não consegue apontar uma melhor com confiança alta. Formato: `"discutivel": true, "estilos": {"faisca": "…", "aurora": "…"}`. O Faísca comenta pelo lado da pressão e da velocidade; o Aurora, pelo da paciência, da leitura e do controle. Cada comentário diz a linha que o time escolheria e o porquê em uma ou duas frases, sem contradizer o veredito (`certo` continua sendo um só, e não muda com o time). Decisão com resposta clara fica sem esses campos; aí o site diz que os dois times jogam igual.
- Sem ponto de decisão claro, o bloco fica `[]`.
- O revisor confere o bloco como confere as lições.
