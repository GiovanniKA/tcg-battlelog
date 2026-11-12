# Teoria de jogo aplicada ao Pokémon TCG

Atualizado em 2026-11-12. Base de conhecimento para os analistas do tcghelper.

Este arquivo cobre o **raciocínio por trás das decisões**: papel na partida, tempo contra valor, outs, risco, informação oculta, leitura do oponente e erros de pensamento. Ele **não repete** o que já está em outros arquivos. Para esses temas, veja:
- `fundamentos.md`: mapa e corrida de prizes (§2), ordem de operações (§3), jogar ao redor de Boss's Orders (§5), resulting e método de revisão (§6).
- `jogadas-de-pros.md`: situações concretas S1 a S13 e os princípios da Parte 2.
- `estatistica.md`: todas as contas citadas aqui, com fórmulas.

Grande parte da teoria vem do Magic: The Gathering, que tem duas décadas de escrita estratégica a mais. O Pokémon TCG tem as mesmas estruturas: recursos, turnos, informação oculta e variância. A tradução para o Pokémon é minha e está marcada como **[adaptação]** quando a fonte não fala de Pokémon.

## Fontes

Níveis como em `jogadas-de-pros.md`: **[A]** oficial ou verificável, **[B]** artigo de jogador ou coach com raciocínio próprio, **[C]** genérico ou só trecho de busca.

- **T1** [B] Mike Flores, "Who's the Beatdown?", StarCityGames (a página data de 1999). https://articles.starcitygames.com/articles/whos-the-beatdown/
- **T2** [B] Reid Duke, "Tempo & Card Advantage: A Delicate Balance", site oficial do Magic, 18/11/2014. https://magic.wizards.com/en/news/feature/tempo-card-advantage-delicate-balance-2014-11-17
- **T3** [B] Matt Severa, "Learning to Truly Play to Your Outs", StarCityGames, 11/07/2018. https://articles.starcitygames.com/articles/learning-to-truly-play-to-your-outs/
- **T4** [B] Brian DeMars, "When the Wrong Play Is the Only Play", StarCityGames, 09/10/2012. https://articles.starcitygames.com/articles/when-the-wrong-play-is-the-only-play/
- **T5** [B] Allen Wu, "Using Hypergeometric Distribution to Improve Your Decisions", Hareruya Pros Blog, 07/01/2019. https://article.hareruyamtg.com/article/18357/?lang=en
- **T6** [B] Michael Martin, "Decoding Magic: Reading Intentions & Hand Contents", StarCityGames, 12/08/2013. https://articles.starcitygames.com/articles/decoding-magic-reading-intentions-hand-contents/
- **T7** [B] Erik Nance, "Play It Out — In-Game Skill, Part 2: Thinking Strategically", SixPrizes, 11/11/2014. https://sixprizes.com/2014/11/11/play-it-out/
- **T8** [B] Erik Nance, "Autopilot Off: The Dangers of Passive Play", SixPrizes, 23/07/2013. https://sixprizes.com/2013/07/23/autopilot-off-the-dangers/
- **T9** [C] PokéBeach, "The Player with a Plan" (prize mapping e as duas perguntas de cada turno). https://pokebeach.com/?p=289280. O site bloqueou a leitura (403). Uso só o trecho do mecanismo de busca.
- **T10** [C] PokéBeach, "Finding Your Path — How To Win at the Pokémon TCG" (definição de troca de prizes). https://pokebeach.com/?p=216586. Mesmo bloqueio: só o trecho de busca.
- **T11** [B] Ross Merriam, "The Role of Math in Magic", StarCityGames, 06/12/2017. https://articles.starcitygames.com/articles/the-role-of-math-in-magic/
- **T12** [B] Robert "DoggertQBones" Lee, "Trade Secrets: The Secrets to Pros' Success", MTG Arena Zone, 18/06/2021 (resultado contra processo). https://mtgazone.com/required-reading-the-secrets-to-pros-success/
- **T13** [B] Teoria de blefe na teoria dos jogos (frequência de blefe, indiferença do oponente): "The Mathematics of Bluffing", IB Maths Resources, 08/02/2014, https://ibmathsresources.com/2014/02/08/the-mathematics-of-bluffing/ ; "Poker Strategy", Brilliant, https://brilliant.org/wiki/poker-strategy/
- **T14** [C] Fórum PokéBeach, "Is there bluffing in Pokemon TCG?". https://www.pokebeach.com/forums/threads/is-there-bluffing-in-pokemon-tcg.109949 (só trecho de busca)
- **T15** [A] Vieses cognitivos, visões gerais: falácia do jogador https://en.wikipedia.org/wiki/Gambler%27s_fallacy · viés de confirmação https://en.wikipedia.org/wiki/Confirmation_bias · viés de resultado https://en.wikipedia.org/wiki/Outcome_bias · viés retrospectivo https://en.wikipedia.org/wiki/Hindsight_bias
- **T16** [C] Craig Wescoe, "Understanding How and When to Play Around a Card", TCGplayer, 26/07/2012. Só consegui ler o título e a abertura, via https://library-of-leng.com/articles/tcgplayer-10607. Citado só como referência do tema.
- **Projeto:** `regras.md` (R), `fundamentos.md` (F), `jogadas-de-pros.md` (S1–S13), `decks/mega-kangaskhan-crustle.md` (D) e a lista em `decks/kangaskhan-crustle.txt`.

---

## 1. Papel na partida: quem é o agressor?

### A ideia original
- Flores (T1): quando dois decks se enfrentam, **um deve ser o agressor (beatdown) e o outro o controle**. O jogador que assume o papel errado normalmente perde. A frase do artigo é "atribuição errada de papel = derrota".
- **Como decidir** (T1, três perguntas):
  1. Quem causa mais dano, mais rápido? Esse tende a ser o agressor.
  2. Quem tem mais respostas (remoção)? Esse tende a ser o controle.
  3. Quem tem mais compra e recursos a longo prazo? Esse quase sempre é o controle.
- **O papel depende do matchup, não do deck.** O mesmo deck pode ser agressor contra um e controle contra outro (T1, exemplo do Suicide Black contra Sligh).

### Tradução para o Pokémon TCG [adaptação]
No Pokémon, "dano ao jogador" vira **prizes por turno**. As perguntas ficam:
1. **Quem pega 6 prizes em menos turnos** se ninguém atrapalhar? Esse é o agressor.
2. **Quem tem mais formas de negar prizes ou atrasar o oponente?** Muro, cura, disrupção de mão, remoção de Energia, lock. Esse é o controle.
3. **Quem ganha o jogo longo?** Mais compra recorrente, mais recursos, mais condições de vitória alternativas (deck-out, lock).

**O agressor** quer que o jogo seja curto. Ele aceita trocas de prizes pares, ignora valor marginal e monta o turno de vários prizes antes que o controle se estabilize.

**O controle** quer que o jogo seja longo. Ele troca prizes de forma desigual (1 prize dele contra 2 ou 3 do oponente), nega recursos e só fecha quando o oponente não tem mais resposta.

### O deck do projeto
- **Mega Kangaskhan ex / Crustle é, na maioria dos matchups, o controle.** O plano é o muro (Crustle contra ex), cura (Jumbo Ice Cream, Tasty Rice Ball) e disrupção (Eri, Xerosic). A Labs registra muitos empates por tempo, um perfil típico de deck lento (D §1).
- **Contra decks de ex que não têm resposta ao Crustle**, ele é controle puro: não precisa de pressa. Pressa só cria brecha, como bancar Kangaskhan sem necessidade.
- **Contra decks de 1 prize ou com dano por contadores** (Dragapult com Dusknoir, Alakazam), o muro funciona pior e o deck pode precisar **trocar de papel**:
  - se o oponente monta dano que passa pelo Crustle mais rápido do que você nega, ficar parado perde;
  - aí o Kangaskhan vira o atacante (Rapid-Fire Combo, 200+) e o deck joga a corrida.
- **O papel muda durante a partida.** Uma abertura ruim do oponente pode transformar o controle em agressor: se ele não tem resposta agora, pressione antes que ele monte. Reavalie o papel quando a corrida de prizes mudar de lado (F §2.5).

### Pergunta para o analista
Em cada ponto crítico: **"neste momento, quem é o agressor?"** O erro de papel aparece como:
- **Controle jogando como agressor:** nocauteia um 1-prizer qualquer, gasta Boss's Orders cedo, banca Kangaskhan "para comprar mais" e expõe 3 prizes.
- **Agressor jogando como controle:** cura em vez de atacar, segura Boss "para depois", deixa o oponente montar.
- **Nenhum papel:** alterna entre os dois sem plano (T8 chama isso de "piloto automático").

## 2. Tempo contra valor

### Definições
- **Valor (vantagem de cartas):** ter mais recursos úteis que o oponente: cartas na mão, Pokémon em jogo, Energias ligadas, cópias de cartas-chave restantes.
- **Tempo:** ter mais **turnos úteis** que o oponente, ou chegar ao objetivo em menos turnos. Duke (T2) descreve tempo como estar à frente no tabuleiro enquanto os recursos ainda são escassos.
- **Os dois competem.** Ganhar um costuma custar o outro (T2). Não há taxa fixa de conversão entre os dois. O que muda é **qual importa mais naquele momento**.

### Quando cada um importa [adaptação de T2]
| Fase | Mais importante | Por quê |
|---|---|---|
| **Início (T1–T2)** | Tempo | Quem monta primeiro dita o ritmo. Um turno de atraso no Stage 2 do oponente vale mais que uma carta |
| **Meio** | Os dois, avaliados pela corrida de prizes | A pergunta é se o recurso gasto agora muda quantos turnos cada lado precisa |
| **Fim (≤ 2 prizes de algum lado)** | Tempo, quase sempre | Cartas na mão não valem nada se o oponente fecha no próximo turno |
| **Jogo de controle longo** | Valor | Quem tem a última resposta vence. Mas cuidado com o deck-out (F §1) |

### Converter vantagem em prizes
Vantagem de cartas **não vence o jogo**. Prizes vencem. Uma vantagem só vale se você conseguir convertê-la.
- **Sinal de vantagem não convertida:** mão cheia, tabuleiro montado e a contagem de turnos até 6 prizes não melhorou.
- **Exemplo no deck do projeto.** O Run Errand compra 2 por turno. Depois de alguns turnos com o Kangaskhan no Ativo, a mão está cheia. Essa vantagem se converte em:
  - Boss's Orders num Pokémon de recuo alto ou num 2-prizer ferido;
  - Eri ou Xerosic para tirar o recurso que o oponente precisava;
  - cura no momento em que ela força o oponente a precisar de um turno a mais (F §4).
  Se nada disso muda a corrida, a vantagem está só "parada na mão", e uma Unfair Stamp ou Special Red Card do oponente a destrói (F §3).
- **Vantagem que vira tempo:** forçar o oponente a gastar o turno respondendo, sem pegar prize. O Crustle no Ativo contra um ex sem resposta é isso: o oponente perde turnos inteiros (D §1).
- **Tempo que vira vantagem:** um nocaute cedo no Pokémon de suporte (o motor de compra do oponente) tira cartas de todos os turnos seguintes. É o S6 (Boss no Drakloak).

### Erro típico [adaptação]
- **"Jogada de valor" que perde tempo:** gastar o turno buscando peças, curando ou afinando quando o oponente vai fechar o jogo antes de essas peças importarem.
- **"Jogada de tempo" que entrega valor demais:** pegar um prize rápido e abrir Unfair Stamp, Fezandipiti ex ou a faixa de 3 prizes da Special Red Card (princípio 1 de `jogadas-de-pros.md`).

## 3. Outs e contagem de outs

### Definição
Um **out** é qualquer carta (ou sequência) que, comprada a tempo, transforma uma posição perdida ou ruim numa posição vencedora. Contar outs é perguntar: **"quais cartas me salvam e qual a chance de vê-las a tempo?"**

### Como contar
1. **Defina o que precisa acontecer.** Exemplo: "nocautear o Dragapult ex no próximo turno".
2. **Liste as cartas que resolvem diretamente.** Exemplo: Boss's Orders, se o alvo está no Banco.
3. **Some as cartas que buscam essas cartas.** Exemplo: Pokégear 3.0 olha 7 cartas atrás de um Apoiador. A Petrel busca qualquer Treinador, mas ela é Apoiador: se o out é o Boss (outro Apoiador), a Petrel **não** serve no mesmo turno.
4. **Desconte o que está fora de alcance:** cópias já usadas, no descarte ou nos prizes (o que a primeira busca revelou).
5. **Conte quantas cartas você vai ver:** compra do turno + Run Errand (+2) + compra de Apoiador.
6. **Calcule** com a hipergeométrica (`python3 -m tcghelper chance N K n`; contas em `estatistica.md` §3).

**Exemplo:** deck de 30 cartas, 2 Boss's Orders restantes, você verá 3 cartas (compra + Run Errand). A chance de achar um Boss é **19%**. Com uma Pokégear na mão depois dessas 3 compras, ela olha 7 das 27 restantes e a chance sobe para **56%** (`estatistica.md` §3).

### Usar os outs na decisão
- **Wu (T5):** o custo de arriscar o jogo é o valor dos outs que você abre mão. **Com poucos ou nenhum out, a agressão fica mais razoável.** Exemplo dele: 2 outs em 22 cartas e 3 compras dão 26%. Ataque se você acha que a chance de o oponente ter a resposta é menor que isso.
- **Jogue para os seus outs** (T3): se a linha segura não vence, escolha a linha que **maximiza os outs**, mesmo que pareça arriscada. Severa: às vezes, para vencer, é preciso aceitar perder.
- **Crie outs** (T3): antes de precisar, monte o tabuleiro de modo que mais cartas do deck se tornem vencedoras. Por exemplo, deixe um segundo atacante com Energia no Banco: assim, além do Boss, uma Switch também vira out.
- **Não desista enquanto houver outs** (S8 em `jogadas-de-pros.md`). Antes de conceder, conte.

### Outs do oponente
Conte também as cartas que salvam **o oponente**. Se ele tem 1 out em 25 cartas e vai ver 3, ele tem 12%. Se jogar ao redor desse out custa muito, ignore-o (§6).

## 4. Jogar para vencer contra jogar para não perder

- **Jogar para vencer** é escolher a linha com maior chance de **vitória**, mesmo que tenha mais chance de derrota rápida.
- **Jogar para não perder** é escolher a linha que minimiza o pior caso, mesmo que reduza a chance de vencer.
- **Não são a mesma coisa** quando existe empate (fim de tempo) ou quando o "pior caso" é raro.

### Quando cada uma é certa [adaptação]
| Situação | Linha certa | Motivo |
|---|---|---|
| Você está **à frente** na corrida e o oponente precisa de algo específico | Não perder: negue os outs dele | Sua vitória vem sozinha se nada der errado (F §2.5) |
| Você está **atrás** e a linha segura perde com certeza | Vencer: linha de variância | Uma linha com 25% vale mais que uma com 0% (S4) |
| Vitória **vale 3** e empate **vale 1** (suíça em Bo3) | Em geral, jogar para vencer | Empatar duas vezes vale menos que vencer uma e perder outra |
| No Ranked do Live (Bo1), perder por tempo é derrota (R §8) | Ritmo de quem quer terminar | O empate não salva |
| No fim do tempo, **à frente em prizes** | Não perder: segure o placar | Pela regra usual, quem pegou mais prizes vence o jogo inacabado (R §8, conferir a regra do torneio) |

- **DeMars (T4):** não troque uma vitória quase certa por um ganho marginal. Se você vence em 95% das linhas, a jogada certa é a que protege esses 95%, mesmo que outra vença "mais bonito".
- **Exemplo no deck do projeto:** o oponente tem 3 prizes e você tem 1 Kangaskhan no Ativo e outro na mão.
  - Bancar o segundo Kangaskhan dá Run Errand de reserva, mas abre **3 + 3 prizes** ao alcance de Boss's Orders.
  - Se você está à frente, isso é jogar para perder: a carta extra não muda sua corrida e o risco é a derrota imediata.

## 5. Quando arriscar: linhas de alta variância

**Regra:** compare as linhas pela **chance de vencer o jogo**, nunca pela chance de "dar certo neste turno".

- Se a **linha segura perde** (você conta os turnos e o oponente fecha antes), qualquer linha com chance maior que 0 é melhor, por mais arriscada que pareça. Esse é o S4 (Dusknoir duas vezes).
- Se a **linha segura vence com alta chance**, a linha arriscada só se justifica se vencer com chance ainda maior.
- **Quanto pior a sua posição, mais variância você quer.** Quanto melhor, menos [adaptação de T3 e T5].

### Exemplos com Rapid-Fire Combo
O ataque causa 200 + 50 por cara, jogando moedas até sair coroa (`estatistica.md` §6).
- **Alvo de 250 HP:** precisa de 1 cara ou mais. **50%.**
- **Alvo de 300 HP:** precisa de 2 caras ou mais. **25%.**
- **Situação:** o oponente tem um ex de 280 HP no Ativo e vai fechar o jogo no próximo turno. A alternativa é recuar e curar, o que só adia um turno sem mudar a corrida. Então os 25% do ataque são a melhor linha, porque a linha "segura" tem perto de 0%.
- **Situação oposta:** você está à frente e o Crustle segura o ex do oponente sem resposta. Atacar com Kangaskhan para "tentar o nocaute" de 25% expõe 3 prizes sem necessidade. A linha segura vence.

### Variância boa e ruim
- **Boa:** a que você escolhe quando está atrás.
- **Ruim:** a que você aceita sem precisar, quando está à frente. Exemplos: Ultra Ball descartando recurso escasso, bancar Pokémon de vários prizes, depender de moeda quando havia linha determinística.

## 6. Jogar ao redor de cartas contra jogar para o que mais importa

`fundamentos.md` §5 já cobre o caso do Boss's Orders. Aqui vai a regra geral.

**Jogar ao redor** de uma carta vale a pena quando **as três** condições valem [síntese de T3, T4 e T16]:
1. **A carta é provável.** Use a contagem (cópias restantes, cartas vistas) e a inferência (§9). Uma carta de 1 cópia que ainda não apareceu tem chance baixa, como mostra `estatistica.md` §3.
2. **Ela muda o resultado.** Se você perde de qualquer jeito quando ele tem a carta, não jogue ao redor dela. Severa (T3): não jogue ao redor do que você não consegue vencer de qualquer jeito.
3. **O custo de jogar ao redor é pequeno.** Se jogar ao redor custa o turno, o nocaute ou o seu plano, provavelmente não vale.

**Forma de conta:** compare
- **Jogar normal:** P(ele não tem) × P(vencer | não tem) + P(tem) × P(vencer | tem);
- **Jogar ao redor:** a mesma soma com os valores da linha defensiva.

**Exemplo (números ilustrativos):** o oponente tem 30% de chance de ter Boss's Orders na mão.
- **Linha rápida:** vence 80% se ele não tem e 10% se tem. Total: 0,7 × 0,8 + 0,3 × 0,1 = **59%**.
- **Linha ao redor:** vence 60% se não tem e 50% se tem. Total: 0,7 × 0,6 + 0,3 × 0,5 = **57%**.
- **Conclusão:** quase empate. É decisão difícil, não erro. Se a chance de Boss fosse 50%, a linha ao redor venceria (55% contra 45%).

**Jogar para o que mais importa:** em vez de se defender de tudo, pergunte qual carta do oponente **mais muda o jogo** e jogue ao redor só dela. Contra Dragapult, por exemplo, o que importa é o dano que passa pelo Crustle (Dusknoir, Munkidori), não o Dragapult ex em si (S12).

## 7. Planejamento de vários turnos

### As duas perguntas de cada turno
Um artigo da PokéBeach (T9, só o trecho público) resume o hábito em duas perguntas:
1. **Como está o meu mapa de prizes?** Quem vai atacar, em quem, com quais recursos.
2. **O que o oponente vai fazer?**

O mesmo artigo avisa: um nocaute grande de 2 prizes é ótimo, mas se você não consegue continuar no turno seguinte, a posição desmorona.

### Plano de dois turnos [adaptação]
Antes de agir, escreva mentalmente:
- **Este turno:** o que faço, o que isso deixa no tabuleiro e na mão.
- **Turno do oponente:** a melhor resposta dele, e a resposta provável.
- **Meu próximo turno:** com que cartas vou continuar, se a resposta dele for a melhor.

Se o próximo turno depende de comprar uma carta específica, conte essa carta como out (§3) e compare com uma linha que não dependa dela.

### Contar prizes como relógio
- Transforme prizes em **turnos**. "Faltam 4 prizes" não é informação suficiente. O que importa é: "faltam 2 nocautes de 2 prizes, e eu tenho atacante para os 2 turnos seguintes?" (F §2.5)
- **Troca de prizes** (T10, só o trecho público): a troca deixa de ser troca quando um lado perde um ataque, por falta de carta ou por disrupção. Normalmente isso acontece no meio do jogo, por volta do turno 3 ou 4. O turno em que você força o oponente a "pular" um ataque vale um turno inteiro na corrida.
- **No deck do projeto**, a conta é especial: dois nocautes no Kangaskhan encerram o jogo (3 + 3). Então o relógio do oponente é "quantos turnos até ele alcançar dois Kangaskhan", não "quantos turnos até 6 prizes".

### Planejar com o deck do oponente
- Contar cartas restantes no deck do oponente também é planejamento. O S1 (Hedrick vencendo por deck-out) só foi possível porque ele contou o deck adversário.
- **Contra o deck do projeto**, que joga partidas longas, conte o **seu** deck também. Run Errand compra 2 por turno. Num jogo de 15 turnos, isso são 30 cartas a mais.

## 8. Informação oculta: o que o oponente sabe de você

### O que é público
Tamanho da mão, descarte, tabuleiro, prizes restantes, cartas reveladas por efeitos e, no Live, tudo o que o log mostra. Também a lista do arquétipo: o meta é público e as listas de torneio estão na Limitless (D §2). **O oponente provavelmente sabe as suas contagens** com boa precisão.

### O que ele deduz
- **Cada busca revela o plano.** Buscar um Dwebble com Poffin anuncia Crustle no próximo turno.
- **O que você não fez também revela** (§9 vale para os dois lados).
- **A ordem de jogadas revela a mão.** Jogar a Energia antes do Apoiador sugere que a Energia não depende do que você vai comprar.

### Como esconder informação [adaptação de T6 e de F §3]
- **Energia e Pokémon o mais tarde possível** (F §3). Além de preservar opções, isso não anuncia o atacante.
- **Não revele cartas sem necessidade.** Algumas buscas revelam a carta escolhida (quando o texto manda revelar). Confira no log do Live o que o oponente viu. Se duas buscas resolvem, prefira a que mostra menos, desde que o custo seja igual.
- **Busque o que é ambíguo.** Uma Pokégear revela que você precisava de um Apoiador, mas não qual. Uma busca direta do Boss's Orders anuncia que ele vem.
- **Mantenha opções na mão.** Uma mão com Boss's Orders guardado ameaça todo o Banco do oponente. Ele precisa jogar ao redor de uma carta que talvez você nem tenha (§10).
- **Ritmo uniforme.** No Live, o tempo que você leva para agir é visível. Jogadas rápidas quando "não há nada" e longas quando "há algo" vazam informação. Isso é marginal e nunca vale o risco de estourar o relógio (§11).

### Quanto esconder custa
Esconder informação vale menos que fazer a jogada certa. Se ligar a Energia agora é o que garante o ataque no próximo turno, ligue. A ocultação é desempate entre linhas parecidas, como o afinamento em F §1.

## 9. Leitura do oponente: inferência a partir de jogadas e de não-jogadas

### Toda ação é informação (T6)
- **Jogadas e não-jogadas contam.** Passar sem jogar uma carta que podia jogar diz algo sobre a mão.
- **O que ele deixou de fazer revela prioridades.** Cada ação foi escolhida em vez de outras.
- **Pese possibilidades por probabilidade e relevância.** Pergunte se uma leitura errada mudaria a sua jogada. Se não muda, não gaste tempo nela.
- **Atualize conforme o jogo muda.** Se você sabia que ele não tinha uma carta no turno 3 e depois ele comprou 6 cartas com Lillie's Determination, a leitura antiga envelheceu.

### O que significa ele NÃO ter jogado Boss's Orders
Situação: o oponente tinha um nocaute disponível via Boss's Orders no seu Kangaskhan do Banco, que fecharia ou quase fecharia o jogo, e não fez.

**Leituras possíveis, da mais para a menos provável:**
1. **Ele não tinha Boss's Orders nem forma de buscar.** É a leitura padrão quando a jogada era claramente boa.
2. **Ele tinha, mas precisava do Apoiador do turno para outra coisa.** Exemplo: precisava de Lillie's Determination para não ficar sem mão. Isso indica uma mão fraca.
3. **Ele tinha e está guardando** para um turno de vários prizes (S10). Pouco provável quando o nocaute disponível valia 3 prizes.
4. **Erro dele.** Acontece, mas não é a hipótese de trabalho.

**Quanto isso muda a estimativa?** Com 2 Boss's Orders entre 35 cartas desconhecidas e mão de 6, a chance de ele ter pelo menos 1 era de 32%. Se um jogador com Boss na mão deixa de jogá-lo nessa situação só 15% das vezes, a chance cai para **6,5%** depois de ele não jogar (conta em `estatistica.md` §4.3). A não-jogada é forte evidência, mas não prova.

**Cuidado (T6 e o artigo de Legacy citado na pesquisa):** inferência por não-jogada nunca é segura. O oponente pode ser fraco, pode ter outra teoria ou pode estar blefando (§10). Use como probabilidade, não como certeza.

### Outras não-jogadas que informam
| Não-jogada | Leitura provável |
|---|---|
| Não ligou Energia no turno | Não tinha Energia ou está escondendo o atacante. Mão sem Energia é mais comum no começo do jogo |
| Não jogou Apoiador | Não tinha, ou só tinha Apoiador que não queria usar (por exemplo, Boss's Orders sem alvo bom) |
| Não evoluiu o Básico que estava pronto | Não tinha a evolução nem Rare Candy. No turno seguinte, as chances mudam com a compra |
| Não usou Stadium contra o seu Stadium | Não tinha, ou o seu não o incomoda |
| Não recuou um Pokémon ferido | Não tinha Switch nem Energia sobrando para recuar |
| Atacou com dano baixo podendo nocautear | Pode estar evitando habilitar sua Unfair Stamp ou a faixa de 3 prizes (S2, S5, S10) |

### Busca seletiva (F §5)
O que ele busca com Ultra Ball, Petrel, Pokégear ou Hilda mostra o plano do próximo turno. Se ele buscou um Duskull, o Dusknoir vem, e o Crustle vai receber contadores.

## 10. Blefe

### Existe blefe no Pokémon TCG?
- Sim, em pequena escala. Todo jogo com informação oculta permite algum blefe (T14). Mas no Pokémon a maior ameaça costuma ser pública: o dano do atacante está no tabuleiro. Por isso o blefe tem menos espaço do que no pôquer ou no Magic com mana aberto.
- **Limite das regras:** em torneio oficial, informação pública deve ser respondida com verdade. Mentir sobre informação pública é infração. O blefe só vale sobre informação **privada**: mão, deck e prizes (R §8 e o guia de penalidades citado na pesquisa). No Live, toda informação pública é mostrada pelo próprio jogo.

### Formas de blefe [adaptação]
- **Ameaça implícita:** manter mão grande e um Pokémon de recuo alto no Banco do oponente sem nocauteá-lo sugere Boss's Orders guardado. O oponente pode gastar recursos se protegendo.
- **Não revelar a ausência:** se você não tem Boss's Orders, não deixe isso óbvio. Por exemplo, não use a Pokégear à toa "procurando" um Apoiador, o que mostra que faltava um.
- **Postura de muro:** deixar o Crustle no Ativo com Energias que sugerem ataque pode forçar o oponente a responder antes do necessário.

### A teoria (T13)
- No pôquer, a frequência ótima de blefe é a que deixa o oponente **indiferente** entre pagar e desistir. Se você nunca blefa, o oponente sempre desiste quando você aposta. Se blefa demais, ele sempre paga.
- **No TCG, a versão prática é:** jogue de forma que o oponente não consiga distinguir "tenho a carta" de "não tenho". Se você só segura cartas na mão quando tem Boss's Orders, ele aprende.
- **Contra o oponente médio do Ranked, prefira explorar a equilibrar.** Se ele nunca joga ao redor do Boss, use o Boss sem medo de ser lido. Se ele joga ao redor de tudo, ameace mais (T13, exploração contra equilíbrio).

### Quando NÃO blefar
Quando o blefe exige uma jogada pior. Segurar uma carta que você deveria jogar só para parecer forte é perder valor real por um efeito incerto.

## 11. Decisões sob relógio

### O relógio no Live (R §8)
Cada jogador tem um relógio próprio que corre só nas suas decisões, e zerar é derrota. Cada decisão tem também um timer curto. A duração exata no Ranked não foi confirmada.

### Princípios [adaptação de T4 e de F §4]
- **O relógio é um recurso** (T4). Em partida que vai para o tempo, quem tem o último turno ataca sem resposta.
- **Planeje durante o turno do oponente.** O relógio dele não corre contra você. Use esse tempo para o plano de dois turnos (§7).
- **Decida em camadas:**
  1. Existe nocaute agora ou derrota no próximo turno? Isso define tudo.
  2. Qual a melhor linha "padrão"?
  3. Só se sobrar tempo e a decisão for apertada: refinar.
- **Simplifique a conta.** Merriam (T11): o trabalho importante está em escolher hipóteses simples e a pergunta certa, não na aritmética. Na prática, arredondar para "1 em 3" ou "metade" basta para quase toda decisão de mesa.
- **Rotinas rápidas para repetições.** Ciclos de cura e buscas repetidas gastam minutos. No deck do projeto, que tende a jogos longos, ter ordem fixa para o turno-padrão (Run Errand, compra, buscas, Energia, ataque) economiza relógio.
- **Para o analista:** quando a jogada ruim aconteceu com pouco tempo, classifique-a como erro **psicológico ou de ritmo** (F §6), não de conhecimento. O remédio é treino de ritmo, não estudo.

## 12. Erros cognitivos e como evitá-los

`fundamentos.md` §6 já cobre o viés de resultado (resulting) e o viés retrospectivo. Aqui vão os quatro principais, com o antídoto prático.

| Viés | O que é | Como aparece no TCG | Antídoto |
|---|---|---|---|
| **Retrospectivo (hindsight)** | Depois de saber o resultado, achar que ele era previsível (T15) | "Era óbvio que ele tinha o Boss." Só ficou óbvio depois que ele jogou | Reconstrua só o que se sabia no momento. Escreva a chance estimada **antes** de olhar o que aconteceu |
| **De resultado (resulting)** | Julgar a decisão pelo desfecho (T15, T12) | Trocar uma carta da lista porque perdeu 2 jogos seguidos por "faltar" algo | Julgue pela expectativa (F §6). Separe as decisões em boa/má e o resultado em bom/ruim. Lee (T12): ser "guiado pelos resultados" é diferente de buscar resultados |
| **De confirmação** | Procurar e lembrar só o que confirma a crença (T15) | "A Zinnia's Trust é inútil": você lembra das partidas em que ela ficou na mão e esquece as que ela salvou | Antes de olhar os dados, escreva o que **refutaria** a hipótese. Conte as partidas a favor e contra com o mesmo critério. Use o registro do app, não a memória |
| **Falácia do jogador** | Achar que eventos independentes "se compensam" (T15) | "Deu coroa 3 vezes seguidas no Rapid-Fire Combo, agora vem cara." "Já fiz mulligan duas vezes, a próxima mão vai ser boa" | Moeda e embaralhamento não têm memória. Cada lançamento é 50%. Cada mão nova tem a mesma chance de mulligan |

### Outros desvios comuns
- **Falácia do custo afundado:** continuar investindo num Pokémon "porque já tem 3 Energias" quando outro atacante é melhor. As Energias já ligadas só importam pelo que fazem daqui para frente.
- **Viés de disponibilidade:** superestimar a carta que te derrotou na última partida. Ela fica "na cabeça" e você joga ao redor dela sempre, mesmo quando é improvável (§6).
- **Excesso de confiança na leitura:** tratar uma inferência de 70% como certeza (§9). Escreva a probabilidade, não só a conclusão.
- **Tilt:** depois de uma derrota por variância, jogar mais rápido e arriscado. Os sinais nos logs são turnos mais curtos e mais erros técnicos na partida seguinte.

### Regras de higiene para os analistas
1. **Escreva a chance antes de julgar.** "No momento, ele tinha ~30% de ter Boss." Depois veja o resultado.
2. **Nunca use "ele tinha X" como argumento** se X só foi revelado depois da decisão.
3. **Exija a mesma evidência para concluir que algo é bom e que é ruim.** Se 3 partidas não provam que a carta é boa, também não provam que é ruim (`estatistica.md` §5).
4. **Procure o padrão em várias partidas,** não na última.
5. **A sorte é a última explicação** (F §6), mas é uma explicação válida quando a conta mostra que a linha era a melhor.

---

## Checklist rápido para cada ponto crítico

1. **Papel:** neste momento, sou o agressor ou o controle? A jogada combina com o papel?
2. **Relógio de prizes:** quantos turnos cada lado precisa? A jogada muda isso?
3. **Tempo ou valor:** o que importa nesta fase? A vantagem está sendo convertida em prizes?
4. **Outs:** quais cartas salvam cada lado? Quantas eu vejo até o turno decisivo? (Use `estatistica.md`.)
5. **Risco:** a linha segura vence? Se não vence, qual linha maximiza os outs?
6. **Jogar ao redor:** a carta do oponente é provável, decisiva e barata de evitar? As três precisam ser verdadeiras.
7. **Informação:** o que a jogada revela? O que as não-jogadas do oponente revelaram?
8. **Viés:** estou julgando com informação do momento? Escrevi a chance antes de olhar o resultado?
