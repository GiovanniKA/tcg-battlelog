# Como analisar partidas e ensinar o jogador

Atualizado em 2026-11-12. Base de conhecimento para o conselho de analistas do tcghelper e para o treinador-chefe (`/analisar`).

**Por que este arquivo existe.** O jogador reprovou os primeiros relatórios por quatro motivos: eram **genéricos**, **inconsistentes** entre seções, usavam **hindsight** e tinham **erros de regra**. `fundamentos.md` e `jogadas-de-pros.md` ensinam **o que** é uma boa jogada. Este arquivo ensina **como** revisar uma partida, **como** transformar a revisão em melhora do jogador e **como** escrever o relatório. A pesquisa veio do coaching de Pokémon TCG e Magic, da tradição de revisão do xadrez e do poker e da pesquisa em feedback e aprendizagem.

**Como ler.** Mesmos níveis de fonte de `jogadas-de-pros.md`:
- **[A]** pesquisa revisada por pares ou fonte primária;
- **[B]** artigo de jogador, coach ou curso com raciocínio próprio;
- **[C]** blog comercial ou genérico: só ideia geral.

"**Síntese minha**" marca o que deduzi juntando fontes, sem que uma fonte diga exatamente aquilo.

---

## Fontes

**Revisão de partidas (jogos)**
- **G1** [B] Roeland Pruijssers (GM), "How to analyze your own chess games correctly", Chess.com. https://www.chess.com/blog/GMRoelandPruijssers/how-to-analyze-your-own-chess-games-correctly
- **G2** [B] "How To Annotate Your Games To Improve At Chess", Chess.com. https://www.chess.com/article/view/how-to-annotate-your-games-for-chess-improvers
- **G3** [B] Ross Merriam, "The Art Of Self-Evaluation", StarCityGames, 25/06/2015. https://articles.starcitygames.com/articles/the-art-of-self-evaluation/
- **G4** [B] Collins Mullen, "Coach Collins: How To Find The Best Line", StarCityGames, 17/04/2018. https://articles.starcitygames.com/articles/coach-collins-how-to-find-the-best-line/
- **G5** [B] Robert "DoggertQBones" Lee, "How to Think in Game Plans", MTG Arena Zone, 07/07/2022. https://mtgazone.com/required-reading-the-best-magic-advice-youll-ever-get-how-to-think-in-game-plans/
- **G6** [B] Aaron Zheng, "How to Analyze a Battle", VGC Guide (Pokémon VGC). https://vgcguide.com/how-to-analyze-a-battle
- **G7** [B] Erik Nance, "'And I'll Pass…' A Detailed, Honest Look at Misplays", SixPrizes, 13/12/2012. https://sixprizes.com/2012/12/13/and-ill-pass-a/
- **G8** [B] Luke Morsa (Celio's Network), "The fallacy of winning = playing well", 23/01/2026. https://celiosnetwork.substack.com/p/the-fallacy-of-winning-playing-well · e "Reach your Pokémon TCG goals": https://celiosnetwork.substack.com/p/reach-your-pokemon-tcg-goals
- **G9** [B] Adam Capriola, "The Proper Way to Practice the Pokémon Trading Card Game", SixPrizes, 06/08/2009 (anotar erros dos dois lados nos testes; não mudar a lista depois de 1 ou 2 jogos). https://sixprizes.com/2009/08/06/the-proper-way-to/
- **G10** [B] Riichi Book, "Topic 29: Review skills" (revisão em jogo de informação oculta). https://riichi.neocities.org/topic-29-review-skills.html
- **G11** [C] DeucesCracked, "Poker hand history review routine", 02/11/2026 (marcar mãos por **incerteza**, não por resultado; transformar cada revisão em uma regra e um treino). https://www.deucescracked.com/blog/poker-hand-history-review-routine-find-leaks-2026 · e "hand reading: narrow ranges street by street": https://www.deucescracked.com/blog/poker-hand-reading-narrow-ranges-street-by-street-2026
- **G12** [B] Annie Duke, *Thinking in Bets* (2018): "resulting" e a tabela 2×2 decisão × resultado. https://www.annieduke.com/books/

**Feedback e aprendizagem**
- **P1** [A] Kluger & DeNisi (1996), "The effects of feedback interventions on performance", *Psychological Bulletin* 119, 254–284. 607 efeitos: o feedback melhora em média (d = 0,41), mas **mais de 1/3 das intervenções piorou o desempenho**; o efeito cai quando a atenção sai da tarefa e vai para a pessoa. https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/
- **P2** [A] Wisniewski, Zierer & Hattie (2020), "The Power of Feedback Revisited", *Frontiers in Psychology* 10:3087. Efeito médio d = 0,48. Feedback **rico em informação** (tarefa + processo) d = 0,99; recompensa/punição d = 0,24. "Quanto mais informação, mais efeito." https://www.frontiersin.org/articles/10.3389/fpsyg.2019.03087/full
- **P3** [A] Hattie & Timperley (2007), "The Power of Feedback", *Review of Educational Research*: as três perguntas — *para onde vou* (feed up), *como estou indo* (feed back), *qual o próximo passo* (feed forward). Resumo: https://sites.google.com/ed.act.edu.au/feedback-on-student-learning-w/the-hattie-and-timperley-model
- **P4** [A] Valerie Shute (2008), "Focus on Formative Feedback", *Review of Educational Research* 78, 153–189: feedback ligado a aspectos específicos do trabalho, com sugestão de como melhorar, em unidades manejáveis, sem ser controlador nem crítico da pessoa. https://myweb.fsu.edu/vshute/pdf/shute%202008_b.pdf
- **P5** [A] Mueller & Dweck (1998), "Praise for intelligence can undermine children's motivation and performance", *JPSP*: elogio à pessoa ("você é bom") piora a persistência; elogio ao processo ajuda. https://www.columbia.edu/cu/psychology/courses/3615/Readings/Mueller_Dweck.pdf
- **P6** [B] K. A. Ericsson, prática deliberada: um aspecto específico por vez, focado em fraqueza, com feedback rápido. Comentário do próprio Ericsson (2016): https://scottbarrykaufman.com///wp-content/uploads/2016/06/Ericsson-2016-commentary.pdf · resumo de *Peak* (Ericsson & Pool): https://notes.andymatuschak.org/z9uHnUB5sQeGcEmmmqEGqBV
- **P7** [A] Gollwitzer & Sheeran (2006), intenções de implementação ("se X, então Y"): d = 0,65 em 94 testes. Atualização de 2024 (Sheeran, Listrom & Gollwitzer, 642 testes) com correção de viés: d entre 0,15 e 0,35. **Ajuda, mas menos do que se dizia.** Resumo: https://www.thebehavioralscientist.com/glossary/implementation-intentions
- **P8** [A] Rus et al. (2021), autoexplicação livre × tutoria socrática (ensaio controlado, SIGCSE): ganho de 30% contra 59%. Perguntas guiadas ajudam quando o aluno tem base para responder. https://par.nsf.gov/biblio/10301173
- **P9** [B] Center for Creative Leadership, modelo **SBI** (Situação–Comportamento–Impacto) e SBI-I (+ Intenção). https://prime.mindtools.com/pages/article/situation-behavior-impact-feedback.htm
- **P10** [A] Baron & Hershey (1988), "Outcome bias in decision evaluation", *JPSP* 54(4): as pessoas avaliam a mesma decisão como pior quando o resultado foi ruim. https://doi.org/10.1037/0022-3514.54.4.569 · e viés retrospectivo (Fischhoff, 1975): https://en.wikipedia.org/wiki/Hindsight_bias

**Escrita técnica**
- **W1** [B] Google, "Technical Writing One": termos consistentes, voz ativa, verbos específicos, uma ideia por frase, saber quem é o leitor. https://developers.google.com/tech-writing/one/summary
- **W2** [B] Governo dos EUA, Federal Plain Language Guidelines: o principal primeiro, frases curtas, listas, cabeçalhos úteis. https://www.plainlanguage.gov/guidelines/

---

## Parte 1 — Método de revisão de uma partida

### 1.1 O que todas as tradições têm em comum
- **Julgar a decisão, não o resultado.** Poker (G12), Magic (G3), VGC (G6) e Pokémon TCG (G7, G8) dizem o mesmo: uma vitória não prova que o jogo foi bom, e uma derrota não prova erro. A pesquisa confirma que isso é difícil: quem conhece o resultado julga a **mesma** decisão como pior quando ele foi ruim (P10).
- **Análise própria primeiro, ferramenta depois.** O xadrez é a tradição mais clara: o jogador marca os momentos críticos e escreve o próprio raciocínio **antes** de ligar a engine. Depois compara a sua avaliação com a da engine e estuda **a diferença**, não as linhas decoradas (G1, G2).
  - **No app não há engine.** Os equivalentes são: `regras.md` (legalidade), `cartas/*.md` (texto exato), `tcghelper chance` (probabilidades), a conta de dano com HP e fraqueza, e as listas típicas da Limitless (o que o oponente pode ter).
  - **Regra para o analista (síntese minha):** forme o juízo, **depois** verifique cada fato com essas ferramentas. Quando a ferramenta discordar da intuição, a ferramenta vence e o juízo muda.
- **Poucos momentos, bem analisados.** Xadrez: 3 a 6 momentos críticos por partida e 2 a 4 lições (G1, G2). Pokémon: 3 a 5 pontos (fundamentos §6). Comentar cada carta dilui o que importa.
- **Revisar também as vitórias,** porque erros não punidos se repetem (G3, G8).
- **A sorte é a última explicação** (G6, G7, fundamentos §6).

### 1.2 Os passos

**Passo 0 — Feed up: qual era o plano?**
Antes de julgar qualquer turno, escreva em 2 ou 3 linhas o **conceito do matchup** (G8): o que cada deck quer fazer nos turnos 1 a 3, o mapa de prizes ideal dos dois lados e as linhas arriscadas a evitar. Use o guia do deck (`decks/`) e o analista de matchups. A revisão compara a partida com esse plano. Sem plano, toda crítica vira opinião solta.

**Passo 1 — Primeira passada, sem julgar: a história da corrida.**
- Para cada turno, anote os prizes restantes dos dois lados e, quando der, **quantos turnos cada um precisa** para chegar a 0.
- **Ache o turno decisivo:** o turno em que um lado ganhou uma vantagem que o outro não conseguia mais reverter. Ele raramente é o último turno (G6).
- **Ache os turnos de virada:** onde a contagem de "turnos até 0" de algum lado mudou.
- Os pontos de decisão que importam ficam **no turno decisivo ou antes dele**. Um erro depois que o jogo já estava decidido vale pouco para o relatório.

**Passo 2 — Marcar os pontos de decisão candidatos.**
Gatilhos para marcar um turno (síntese a partir de G1, G6, G11 e fundamentos):
1. **Compromisso irreversível:** bancar um ex ou um Mega, ligar Energia num atacante, escolher o Ativo, evoluir, nocautear ou não nocautear.
2. **Recurso finito gasto ou guardado:** Boss's Orders, Ultra Ball, ACE SPEC, Switch, a única cópia de algo.
3. **Turno passivo:** passou sem atacar, não jogou Apoiador, não ligou Energia. "Não fazer" também é decisão.
4. **Escolha de alvo:** quem nocautear, quem trazer com Boss, onde pôr contadores.
5. **Primeiro turno de setup** (mão inicial, Ativo, primeiro Apoiador). Erros de abertura costumam decidir partidas de Mega contra Mega.
6. **Momentos de incerteza:** onde havia duas linhas parecidas. No poker se marca a mão por **incerteza**, não por resultado (G11).

**Poda:** descarte o ponto se todas as alternativas levavam ao mesmo lugar. Se a decisão não mudava a corrida, ela não vai para o relatório (G5 fala em podar ramos que dão no mesmo).

**Ordem de prioridade:** impacto estimado na chance de vitória × quanto aquilo se repete × quão treinável é. Fique com **no máximo 6** por partida no trabalho do analista e **no máximo 3** no texto que o jogador lê primeiro.

**Passo 3 — Congelar o estado.**
Use **apenas** a seção "O que eu sabia no início de cada turno meu" do dossiê: mão, mesa dos dois, descarte, cartas desconhecidas (N), prizes conhecidos e o que o oponente já tinha revelado. Feche mentalmente o resto do log. Se uma informação entrar, diga em que turno o jogador ficou sabendo dela.

**Passo 4 — Perguntar "como eu ganho este jogo?" antes de "qual a melhor jogada?"**
Jogadas boas no turno perdem jogos quando ignoram o plano de vários turnos (G5). Comece pelo papel no matchup (quem é o agressor, quem é o muro) e pelo mapa de prizes. Depois pergunte **como o oponente ganha** e escolha a linha que avança o seu plano e corta os outs dele (G4, G5).

**Passo 5 — Gerar 2 ou 3 linhas candidatas, todas legais.**
- Não pare na primeira linha razoável (G4). Inclua a jogada feita e pelo menos uma alternativa **não óbvia**.
- Cada linha é uma **sequência exata** de cartas e ações, na ordem, possível com aquela mão. Confira cada passo em `regras.md`: restrições do primeiro turno, 1 Apoiador por turno, 1 Energia da mão por turno, evolução, trava de Itens, recuo, Estádio.

**Passo 6 — Modelar o oponente como uma faixa, não como uma mão.**
É assim que o poker avalia sem ver as cartas (G11) e é o maior antídoto contra hindsight.
- **Ponto de partida:** a lista típica da variante (Limitless), menos o que já saiu (descarte, mesa, prizes pegos).
- **Atualize com o comportamento:** não jogou Apoiador num turno em que claramente queria → provavelmente não tinha. Buscou X → o plano dele no próximo turno usa X (fundamentos §5).
- **A faixa só estreita ou muda de peso com informação do momento.** Ela não "alarga" porque mais tarde ele mostrou uma carta (G11). A carta revelada depois serve para calibrar o próximo relatório, não para julgar este turno.
- **Probabilidade grosseira basta.** Exemplo: a lista típica roda 3 Boss's Orders, nenhum visto, ele tem 5 cartas na mão e 38 desconhecidas para o jogador → `tcghelper chance 38 3 5` dá **35%** de ao menos 1 na mão agora. Isso é um **piso**: a mão do oponente não é aleatória, e ele ainda compra e busca no turno dele. Diga as duas coisas.

**Passo 7 — Comparar as linhas por cenário.**
Para cada linha, 2 a 4 cenários (ele tem Boss / não tem; a moeda dá cara / coroa; a carta está nos prizes / não está), com probabilidade grosseira e o que acontece em cada um. A linha melhor é a que vence em mais cenários ponderados, **no jogo**, não no turno (fundamentos §6).
- **Diferença pequena = decisão difícil, não erro.** Use "Discutível".
- **Margem clara e explicável = "Erro claro".**

**Passo 8 — Separar decisão e resultado.**
Classifique cada ponto na tabela 2×2 (G12, `jogadas-de-pros.md` Parte 3):

| | Resultado bom | Resultado ruim |
|---|---|---|
| **Decisão boa** | Mereceu | Azar: **não** vira lição |
| **Decisão ruim** | Sorte: **ainda é erro** | Mereceu |

Teste útil, com cuidado: "O que o oponente fez depois era uma possibilidade **razoável** no turno T?"
- Se era, a pergunta certa é "devia ter respeitado?", julgada **com a chance que se tinha em T**. A maioria dos erros vem de nem considerar uma possibilidade (G3).
- Se não era (carta fora da lista típica, compra improvável), o que aconteceu é variância. Não vira crítica.

**Passo 9 — Diagnosticar o tipo de erro, porque o tipo diz o remédio.**
| Tipo | Exemplo no deck | Remédio |
|---|---|---|
| **Técnico** (G7) | Esqueceu o Run Errand antes do Apoiador; conta de dano errada | Hábito e checklist de turno |
| **Desenvolvimento** (G7) | Bancou o 2º Mega Kangaskhan sem uso no turno seguinte | Planejar 2 turnos; mapa de prizes |
| **Conhecimento** (G8) | Não sabia que contadores de habilidade passam pelo Crustle | Estudo: carta, regra, matchup |
| **Execução** (G8) | Sabia guardar o Boss e gastou por pressa | Treino com tempo, rotina |
| **Lista** (G8) | A carta que faltava nem estava no deck | Vai para o analista de deck |
| **Psicológico** (G7) | Jogadas apressadas no fim do relógio | Rotina, pausa, gestão de tempo |

**Passo 10 — Procurar padrões entre partidas.**
Um erro isolado é anedota (`jogadas-de-pros.md` Parte 3). O mesmo erro em 2 ou mais partidas vira **prioridade de treino**. O poker usa um registro de "leaks" com status (G11). Ver Parte 2.7.

### 1.3 Avaliar sem saber a mão do oponente: resumo prático
1. Faixa provável a partir da lista típica, com contagens do que já saiu.
2. O que o comportamento dele até o turno T revela (busca, Apoiador não jogado, tamanho de mão).
3. Probabilidade grosseira das cartas que mudam a decisão (Boss, Switch, a resposta ao Crustle), com N, K e n, e dizendo se é piso ou teto.
4. Para cada linha: "e se ele tiver?" e "e se não tiver?" — quanto se perde em cada caso (fundamentos §5, "jogar ao redor de Boss's Orders").
5. Veredito com grau de certeza. Se a resposta depende de uma leitura que o log não mostra (ex.: o jogador viu o oponente hesitar), **pergunte**.

---

## Parte 2 — Feedback que melhora o jogador

### 2.1 O que a pesquisa diz, em 6 linhas
1. **Feedback pode piorar o desempenho.** Mais de 1/3 das intervenções da maior meta-análise clássica piorou o resultado. O fator principal: feedback que puxa a atenção para a **pessoa** em vez da **tarefa** (P1).
2. **Informação é o que funciona.** Feedback rico (o que, como e por quê) tem efeito cerca de 4× maior que recompensa ou bronca (d = 0,99 contra 0,24) (P2).
3. **Três perguntas:** para onde vou, como estou indo e **qual o próximo passo**. O "próximo passo" (feed forward) é o mais raro e o mais útil (P3).
4. **Específico, manejável e não controlador** (P4).
5. **Elogie o processo, não a pessoa** (P5).
6. **Um aspecto por vez, mirando uma fraqueza** (P6).

### 2.2 Priorização: as 1 a 3 coisas que mais valem
- **O jogador lê primeiro, no máximo, 3 lições.** O resto vai para a revisão detalhada. Muitas correções ao mesmo tempo competem pela atenção e nenhuma vira hábito (P4, P6).
- **Critério de escolha** (síntese minha): `custo em chance de vitória × frequência (aparece em quantas partidas?) × treinabilidade (dá para virar regra simples?)`.
  - Um erro grande, que se repete e cabe numa regra simples, vem primeiro.
  - Um erro grande e raro, de situação única, vai para a revisão detalhada.
  - Um erro técnico (esquecer o Run Errand) pode ser a lição nº 1 mesmo sendo "pequeno", se aparece em toda partida.
- **Pelo menos uma das 3 pode ser um acerto** que o jogador deve repetir com intenção.

### 2.3 Concretude: turno, jogada, alternativa, porquê, regra
Adaptação do SBI (P9) para o Pokémon TCG. Todo ponto de feedback tem **cinco peças**:
1. **Turno e situação:** "T6, você com 6 prizes e ele com 4, Dragapult ex no Ativo dele com 2 Energias."
2. **Jogada feita**, na ordem.
3. **Alternativa legal**, como sequência exata.
4. **Porquê**, com o cenário e a conta: o que a alternativa ganha, o que arrisca, a chance.
5. **Regra prática** para levar (2.6).

Se faltar qualquer uma das cinco, o ponto é genérico e não entra.

### 2.4 Tom
- **Sobre a jogada, nunca sobre a pessoa** (P1, P5). "A Ultra Ball do T10 custou 2 cartas sem alvo crítico", e não "você desperdiça recursos".
- **Sem adjetivos que julgam:** "óbvio", "claramente", "básico", "inexplicável". Se fosse óbvio, ele teria feito.
- **Calibrado:** a força da frase acompanha a confiança. "Erro claro (confiança alta)" só com margem explicável. O resto é "Discutível" ou "Pergunta".
- **Sem "sanduíche" automático.** Elogio genérico em volta de crítica não ensina nada. Elogio só quando é específico e verdadeiro (2.5).
- **Considere a intenção (o "I" do SBI-I, P9):** antes de chamar de erro, liste os motivos plausíveis do jogador (thinning, guardar recurso, informação, jogar ao redor). Muitas vezes a jogada tinha alvo.
- **Direto e curto.** Respeito é não fazer o jogador cavar a lição no meio do texto.

### 2.5 Reforçar acertos
- O elogio útil diz **o que foi feito, por que funcionou e quando repetir**. É feedback de processo (P5), não "boa partida".
- **Ruim:** "Boa jogada com a Zinnia's Trust."
- **Bom:** "T10, boa sequência: Run Errand primeiro (2 cartas a mais antes de decidir), depois Zinnia's Trust trocando o Kangaskhan ferido pelo Dwebble. Você preservou 3 prizes que estavam a um ataque de cair e pôs o Crustle no caminho. **Repita** sempre que o Mega estiver ao alcance de um nocaute e houver um 1-prizer para pôr na frente."
- Acerto também é dado: se uma regra prática da partida anterior foi aplicada, diga isso com o turno. É a prova de que o treino funciona.

### 2.6 Transformar o erro em regra prática reutilizável
Uma lição só vale se o jogador consegue usá-la **na próxima partida, sob pressão de tempo**. Escreva no formato **"Se <gatilho visível na mesa>, então <ação>, exceto <condição>"**. O formato se-então tem efeito comprovado, embora menor do que os estudos antigos diziam (P7). Ele também força o analista a ser concreto.

Critérios de uma boa regra:
- O **gatilho é observável** na mesa, sem precisar saber a mão do oponente.
- A **ação é uma jogada**, não uma atitude.
- Tem **exceção**, porque quase toda regra de Pokémon tem.
- Cabe em **uma linha**.

| Ruim | Bom |
|---|---|
| "Gerencie melhor os recursos." | "Se a Ultra Ball não busca algo que muda **este** turno ou o próximo, guarde-a. Exceção: checar prizes na primeira busca da partida." |
| "Cuidado com o Budew." | "Se o oponente tem Budew no Ativo ou no Banco, jogue todos os Itens úteis **neste** turno, porque o próximo pode estar travado." |
| "Proteja o Banco." | "Se o oponente joga Boss's Orders e você está à frente na corrida, deixe no Banco no máximo 1 Mega Kangaskhan ex. Exceção: quando ele vai atacar no turno seguinte." |
| "Pense antes de nocautear." | "Se nocautear um 1-prizer deixa o oponente com 3 prizes ou menos sem você estar perto de fechar, confira se ele joga Special Red Card / Unfair Stamp antes de atacar." |

### 2.7 Perguntas socráticas quando falta contexto
- **Quando perguntar:** quando o veredito **depende** de algo que o log não mostra: a intenção, uma leitura da mesa, o relógio, uma informação que o jogador tinha e o log não registra.
- **Quando não perguntar:** quando o log responde. Perguntar o que o dossiê já diz parece preguiça do analista.
- **Como perguntar:** pergunta curta, com as hipóteses que mudam o veredito, para o jogador responder em uma linha. A pergunta guiada ensina mais que a autoexplicação livre quando o jogador tem base para responder (P8).
  - **Ruim:** "O que você estava pensando no T8?"
  - **Bom:** "T8: você guardou o Boss's Orders com o Drakloak dele no Banco. Foi para (a) usar no Dragapult ex no turno seguinte, (b) esperar a Ascension, ou (c) não viu o Drakloak como alvo? Se foi (c), a regra prática é a da lição 2; se foi (a) ou (b), foi decisão razoável."
- **Também como exercício:** antes da resposta, a pergunta "o que você faria se o oponente tivesse 1 Boss's Orders sobrando?" faz o jogador gerar a linha. Use **no máximo 1 ou 2** por relatório, sempre com a resposta logo abaixo (perguntar sem dar a base não ensina, P8).
- **No máximo 3 perguntas** por relatório, numeradas, para o jogador responder antes da próxima análise.

### 2.8 Acompanhamento entre partidas
- **Feed up com memória:** cada relatório começa conferindo as regras práticas do relatório anterior. "A regra 'Itens antes da trava do Budew' foi aplicada no T2 da #8; não foi aplicada no T4 da #9."
- **Registro de padrões** (síntese de G1, G11, fundamentos §6): uma tabela com padrão, partidas em que apareceu, status e a regra prática.
  - **Status:** `novo` (1 partida) → `recorrente` (2 ou mais) → `em treino` (virou lição principal) → `corrigido` (3 partidas seguidas sem aparecer, com a situação presente).
  - **Corrigido só conta se a situação apareceu.** Um padrão de "Budew" não se corrige em partidas sem Budew.
- **Uma lição principal por vez** até ela mudar de status (P6). Só depois troque.
- **Mesmo critério de amostra da lista vale para padrões:** com 1 partida, chame de "sinal"; com 2 ou mais, de "padrão".

---

## Parte 3 — Como escrever o relatório

### 3.1 Princípios de escrita
- **O principal primeiro** (W2). Quem lê só a primeira tela deve sair com o veredito e as 3 lições.
- **Uma ideia por frase, voz ativa, verbo específico** (W1). "O Boss no Duskull custou só 1 Energia ao oponente", e não "foi observado que o uso do Boss poderia ter tido um impacto reduzido".
- **Termos consistentes** (W1). Use sempre o mesmo nome: "prize" (nunca "prêmio" numa seção e "prize" noutra), "Ativo", "Banco", "Mega Kangaskhan ex" na primeira vez e "Kangaskhan" depois. Nomes de cartas em inglês, como no jogo.
- **Números com origem.** Toda probabilidade traz N, K e n do `tcghelper chance`; toda conta de dano traz HP, dano, fraqueza e modificadores; toda afirmação sobre a lista do oponente traz "visto no log" ou "lista típica (URL)".
- **Certeza explícita.** Cada veredito traz confiança alta, média ou baixa. Dedução é marcada como dedução.
- **Listas e tabelas** para o que é paralelo; prosa curta para o porquê.

### 3.2 Tamanho
- **Primeira tela (Veredito + 3 lições + perguntas):** no máximo ~300 palavras. É o que o jogador precisa ler.
- **Por ponto de decisão:** ~80 a 150 palavras. Mais que isso costuma ser narrativa da partida, não análise.
- **Uma partida:** ~800 a 1.500 palavras no total. Várias partidas: a primeira tela continua com ~300; o detalhe por partida vai em seções separadas.
- **Corte primeiro** o que não muda nenhuma decisão futura: narrativa do log, cartas que funcionaram como esperado, variância sem lição.

### 3.3 Estrutura recomendada
1. **Veredito** (3 linhas): resultado, o que decidiu a partida (o turno decisivo) e se a decisão ou a variância pesou mais.
2. **As 3 lições** (cada uma: turno, jogada, alternativa, porquê, regra prática, confiança). Pode incluir 1 acerto.
3. **Perguntas para o jogador** (no máximo 3, com as hipóteses).
4. **Acompanhamento:** as regras práticas anteriores, aplicadas ou não, e o registro de padrões atualizado.
5. **Revisão detalhada das decisões** (por partida, no formato dos analistas).
6. **Matchups e leitura dos oponentes.**
7. **A lista** (sinais, chances; mudanças só com 5 ou mais partidas e saída do validador).
8. **Limites desta análise.**

### 3.4 Exemplos bons e ruins

Os turnos, contagens e listas típicas abaixo são **ilustrativos**, para mostrar a forma. Num relatório real, cada número vem do dossiê, do `tcghelper chance` e de uma lista com URL.

**Genérico × concreto**
- **Ruim:** "Você precisa gerenciar melhor o Banco contra Dragapult."
- **Bom:** "T6 (você 6 prizes, ele 5): você baixou o 2º Mega Kangaskhan ex no Banco sem plano de usá-lo no T8. Com Phantom Dive (6 contadores no Banco) e Boss's Orders na lista típica, ele virou o alvo de 3 prizes mais fácil da mesa. Alternativa: manter o Kangaskhan na mão e baixar só no turno em que vai ao Ativo. Regra: 'Se o oponente tem dano no Banco, só banque um Mega no turno anterior ao uso.' Confiança: média (não sei se você precisava de um Básico para não perder por Banco vazio — ver pergunta 1)."

**Hindsight × sem hindsight**
- **Ruim:** "No T8 você devia ter jogado ao redor do Boss's Orders, que ele usou no T9."
- **Bom:** "T8: a lista típica de Dragapult roda 2 Boss's Orders e nenhum tinha aparecido. Com 5 cartas na mão dele e 38 desconhecidas, a chance de ele ter ao menos 1 na mão era ~25% (`chance 38 2 5`), mais o que ele compra e busca no turno. Jogar ao redor custava só não bancar o Kangaskhan; não jogar custava 3 prizes se ele tivesse. Com custo tão desigual, jogar ao redor era melhor **mesmo que ele não tivesse o Boss**."

**Regra errada × checada**
- **Ruim:** "No T1 (você foi primeiro), jogue Lillie's Determination para achar o Dwebble."
- **Bom:** "No T1 indo primeiro, você não pode jogar Apoiador (`regras.md` §3, 'Primeiro turno do jogo'). A fonte extra de cartas era o Run Errand, se o Kangaskhan estivesse no Ativo. Por isso a escolha do Ativo na mão inicial é a decisão-chave da abertura."
- **Nota:** o TCG Live aplica as regras sozinho (`regras.md` §8), então o **jogador** não comete jogada ilegal. Quem erra regra é o **analista**, ao propor uma alternativa que o jogo não permitiria. Toda alternativa precisa ser conferida.

**Excesso de confiança × calibrado**
- **Ruim:** "O Hammer no T5 decidiu o jogo; sem ele você ganhava."
- **Bom:** "O Crushing Hammer do T5 (cara, 50%) atrasou seu primeiro ataque em 1 turno. Isso pesou, mas no T7 você ainda tinha uma linha de 2 turnos até o nocaute no Dragapult ex. A variância explica parte da derrota; a decisão do T7 explica o resto."

**Conselho impraticável × executável**
- **Ruim:** "Você precisava ter um Boss's Orders na mão no T9." (Isso é desejo, não decisão.)
- **Bom:** "No T7 você tinha Pokégear 3.0 e escolheu guardar. Com 8 Apoiadores entre 40 desconhecidas, ele achava um Apoiador nas 7 cartas do topo em ~82% dos casos (`chance 40 8 7`), e o Boss's Orders era um dos alvos possíveis. Se houve erro, foi no T7 (não cavar), e não a falta de carta no T9." (Números ilustrativos: no relatório real, N e K vêm do estado do turno.)

**Inconsistência entre seções × alinhado**
- **Ruim:** a seção de lições diz "a Jumbo Ice Cream é carta morta" e a seção da lista diz "a Jumbo ficou; curou 80 na #7".
- **Bom:** uma única afirmação, repetida igual nas duas seções, com a mesma evidência. Se os analistas discordam, o relatório diz qual posição venceu e por quê.

**Elogio vago × elogio de processo**
- **Ruim:** "Partida bem jogada."
- **Bom:** "T12: Boss's Orders no Dragapult ex com 1 Energia, que não fere o Crustle. Você prendeu no Ativo um Pokémon sem resposta ao seu muro e ganhou 2 turnos. Repita quando o oponente tiver só atacantes ex no Banco."

### 3.5 Checklist antes de entregar
**Regras e fatos**
- [ ] Toda alternativa de jogada é legal (`regras.md`: 1º turno, 1 Apoiador, 1 Energia, evolução, trava, recuo, Estádio).
- [ ] Todo texto de carta citado veio de `cartas/*.md` com URL.
- [ ] Toda probabilidade tem N, K, n e foi refeita com `tcghelper chance`.
- [ ] Toda conta de dano tem HP, dano, fraqueza e modificadores.
- [ ] Toda mudança de lista tem a saída "OK, legal" do `troca` e ≥5 partidas da versão.

**Sem hindsight**
- [ ] Cada crítica a um turno T usa só o que estava em "O que eu sabia" de T, e diz quando o jogador soube de cada fato citado.
- [ ] Nenhum veredito usa "ele tinha" como prova; usa "ele podia ter, com chance X".

**Ensino**
- [ ] A primeira tela tem veredito + no máximo 3 lições + no máximo 3 perguntas.
- [ ] Cada lição tem turno, jogada, alternativa, porquê e regra prática "se…, então…, exceto…".
- [ ] Cada "Erro claro" considerou os motivos plausíveis do jogador.
- [ ] Há pelo menos 1 acerto específico, se existir.
- [ ] As regras práticas do relatório anterior foram conferidas.

**Consistência e escrita**
- [ ] Nenhuma carta, turno ou número aparece com valores diferentes em seções diferentes.
- [ ] Cada afirmação tem fonte: linha do log, carta ou URL.
- [ ] Termos iguais em todo o texto; nenhum adjetivo de julgamento ("óbvio", "básico").
- [ ] Toda frase da primeira tela seria útil se o jogador lesse só ela.

---

## Parte 4 — Armadilhas dos analistas e como evitar

| Armadilha | Como aparece | Por que acontece | Antídoto |
|---|---|---|---|
| **Genericidade** | "Gerencie recursos", "proteja o Banco" | Falta reconstruir o estado e gerar alternativas | As 5 peças (2.3); sem turno + alternativa, a frase sai |
| **Hindsight** | Crítica que usa carta revelada depois | O analista lê o log inteiro antes | Passo 3 (congelar estado); faixa do oponente (Passo 6); dizer o turno em que cada fato ficou conhecido |
| **Resulting** | "Perdeu, então foi erro"; "ganhou, então foi bom" | Viés de resultado (P10) | Tabela 2×2 (Passo 8); revisar as vitórias com o mesmo rigor |
| **Excesso de confiança** | "Isso decidiu o jogo", "sem dúvida" | Uma linha parece óbvia depois | Probabilidade por cenário; "Discutível" quando a margem é pequena; confiança explícita |
| **Conselho impraticável** | "Devia ter o Boss na mão"; regra que exige saber a mão do oponente | Confundir desejo com decisão | A alternativa tem de ser executável com aquela mão; o gatilho da regra tem de ser visível na mesa |
| **Inconsistência entre seções** | Lição diz uma coisa, seção da lista diz outra | Analistas diferentes, juntados sem conferência | Uma afirmação por fato; o treinador-chefe decide divergências e diz por quê; o revisor cruza seções |
| **Regra errada** | Apoiador no T1 indo primeiro; duas Energias da mão; "Mega dá 2 prizes" | Memória em vez de consulta | Toda alternativa conferida em `regras.md`; texto de carta só de `cartas/`; fonte de terceiros com erro conhecido marcada (fundamentos F6) |
| **Narrativa em vez de análise** | Contar a partida turno a turno | É mais fácil descrever que julgar | No máximo 6 pontos; poda (Passo 2); 80–150 palavras por ponto |
| **Sobrecarga** | 12 lições de uma vez | Querer mostrar tudo | No máximo 3 na primeira tela (2.2) |
| **Feedback sobre a pessoa** | "Você joga afobado" | Atalho de julgamento | Descrever a jogada e o efeito (P1, P9) |
| **Culpar a sorte cedo** | "Azar nos Hammers" como conclusão | Proteção do ego | Checar lista, ordem e risco antes (fundamentos §6, G6) |
| **Conclusão com amostra pequena** | "Esta carta não funciona" depois de 2 partidas | Ver padrão no ruído | "Sinal" com 1 partida, "padrão" com 2+; lista só com 5+; `chance` para "nunca apareceu" |

---

## Parte 5 — Propostas de melhoria para os agentes e o template

> Bloco de proposta: nada abaixo foi aplicado. Cada item diz o arquivo e a mudança.

### 5.1 Todos os analistas (`analista-jogadas`, `analista-deck`, `analista-matchups`)
1. **Ler este arquivo.** Acrescentar `conhecimento/como-analisar-e-ensinar.md` ao passo "Antes de opinar".
2. **Etiqueta de origem em toda afirmação:** `[log Tn]`, `[carta: cartas/X.md]`, `[lista típica: URL]`, `[dedução]`, `[chance N K n]`. Isso torna o revisor capaz de conferir tudo mecanicamente.

### 5.2 `analista-jogadas.md`
1. **Passo 0 obrigatório:** antes dos pontos de decisão, escrever em 3 linhas o plano do matchup (do guia do deck) e a **tabela da corrida**: por turno, prizes restantes dos dois lados e o **turno decisivo**. Só marcar pontos no turno decisivo ou antes, salvo erro técnico recorrente.
2. **Gatilhos de ponto de decisão** (Passo 2 deste arquivo) e a **poda**: "se todas as alternativas levam ao mesmo lugar, o ponto sai".
3. **Faixa do oponente com número:** no campo "Leitura do oponente", exigir a contagem das cartas-chave restantes (lista típica − já vistas) e a chance com `tcghelper chance`, dizendo se é piso.
4. **Cenários:** no campo "Alternativas legais", exigir de 2 a 4 cenários com probabilidade e desfecho para cada linha.
5. **Novos campos por ponto:** `Tipo do erro` (técnico / desenvolvimento / conhecimento / execução / lista / psicológico), `Decisão × resultado` (quadrante 2×2) e `Regra prática` no formato "Se…, então…, exceto…".
6. **Final da resposta:** trocar "o padrão em 3 linhas" por: "As 3 lições candidatas, ordenadas por custo × frequência × treinabilidade, cada uma com a regra prática".

### 5.3 `analista-deck.md`
1. **Ligar sinal de lista a ponto de jogo:** quando a lição de jogo for "faltou carta X no turno T", o analista de deck deve dizer se é problema de lista (contagem) ou de jogo (busca gasta antes), com a chance calculada. Evita as duas seções culparem coisas diferentes.
2. **Mesmo vocabulário de amostra:** "sinal" (1 partida), "padrão" (2+), "evidência para mudar a lista" (5+ da versão).

### 5.4 `analista-matchups.md`
1. **Entregar o "conceito do matchup" no formato do Passo 0** (tabuleiro ideal T1–T2 dos dois lados, mapa de prizes dos dois lados, linhas a evitar), para o analista de jogadas usar como feed up.
2. **Cartas-chave com contagem** na lista provável (ex.: "Boss's Orders: 2 típicos, 0 vistos"), no mesmo formato usado pelo analista de jogadas.

### 5.5 `revisor.md`
Acrescentar à lista de reprovação:
8. **Primeira tela:** mais de 3 lições, lição sem as 5 peças, ou regra prática sem gatilho observável → reprova.
9. **Calibração:** "Erro claro" sem cenários com probabilidade, ou linguagem absoluta ("decidiu o jogo", "óbvio") sem conta → rebaixar.
10. **Impraticável:** alternativa que não era executável com a mão do turno, ou regra que exige conhecer a mão do oponente → reprova.
11. **Cruzamento de seções:** listar cada carta, turno e número citado em mais de uma seção e conferir que são iguais.
12. **Tom:** frase sobre a pessoa e não sobre a jogada, ou adjetivos de julgamento → correção.
13. **Acompanhamento:** se existe relatório anterior, conferir que as regras práticas dele foram verificadas.
E pedir no formato de saída uma linha **"Nota da primeira tela: útil / genérica"**, já que é ela que o jogador lê.

### 5.6 `.claude/skills/analisar/SKILL.md`
1. **Passo 1b — memória:** antes de chamar o time, ler o relatório anterior e o arquivo de padrões (proposta: `relatorios/padroes.md`, a tabela da Parte 2.8) e passar os dois aos analistas.
2. **Passo 3 — rascunho:** o treinador-chefe escolhe as 3 lições pelo critério custo × frequência × treinabilidade, entre as candidatas dos analistas, e resolve divergências explicitamente ("analista A dizia X, B dizia Y; fica Y porque [log Tn]").
3. **Passo 5 — atualizar `relatorios/padroes.md`** com status novo / recorrente / em treino / corrigido.
4. **Novo template do relatório:**
   ```
   # Relatório — <escopo> (<data>) — deck <nome vN>, <n> partidas

   ## Veredito
   <3 linhas: resultado; turno decisivo e por quê; decisão ou variância pesou mais>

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

   ## Acompanhamento
   - Regras práticas do relatório anterior: aplicada (Tn, partida #) / não aplicada / situação não apareceu
   - Padrões: <tabela padrão | partidas | status>

   ## Revisão detalhada das decisões (por partida)
   ## Matchups e leitura dos oponentes
   ## A lista (sinais, chances; mudanças só com ≥5 partidas da versão; saída do validador)
   ## Limites desta análise
   ```
5. **Passo 6 — resposta ao jogador:** mostrar só a primeira tela (veredito, as 3 lições e as perguntas) e o link. Hoje a resposta repete padrões e lista; isso alonga e dilui.
