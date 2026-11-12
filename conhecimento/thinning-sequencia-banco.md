# Thinning, sequência do turno e Banco: como jogadores fortes pensam

Atualizado em 2026-11-12. Formato Standard (marcas H, I e J) no Pokémon TCG Live. O arquivo **aprofunda e corrige** `fundamentos.md` §1 (thinning) e §3 (ordem de operações). Quando os dois discordarem, vale este.

**Por que este arquivo existe.** O jogador disse que a base "não pegou direito" o thinning e o sequencing. O `fundamentos.md` §1 tratava o thinning quase só como "+1 ponto percentual na próxima compra". Esse número vale para uma compra no começo do jogo. Ele subestima o efeito no meio do jogo, com Run Errand e Lillie's, e também ignora os casos em que o thinning é **contraproducente**, como o deck-out num deck de muralha.

**Como ler**
- Cada ponto traz a URL da fonte. **[inferência]** marca conclusão minha, tirada do texto das cartas e das contas, que nenhuma fonte escreveu.
- Toda conta de "pelo menos 1" é reproduzível com `python3 -m tcghelper chance N K n` (N = cartas no deck, K = outs, n = cartas vistas). As contas compostas (com Pokégear de reserva) usam a mesma hipergeométrica com `math.comb`, e a fórmula vem junto.
- A lista usada nos exemplos é `decks/kangaskhan-crustle.txt`: 4 Mega Kangaskhan ex, 3 Dwebble, 3 Crustle, 1 Azurill; 4 Lillie's, 4 Boss, 4 Petrel, 2 Hilda, 1 Eri, 1 Xerosic, 1 Zinnia's Trust; 4 Jumbo, 4 Tasty Rice Ball, 3 Pokégear, 2 Switch, 1 Poffin, 1 Ultra Ball, Hero's Cape, Handheld Fan; Lumiose City, Team Rocket's Factory, Festival Grounds; 4 Mist, 4 Spiky, 4 Growing Grass.

## Fontes

| ID | Fonte | Valor |
|---|---|---|
| **P1** | Erik Nance, "Deft Decisions: In-Game Skill, Part 1", SixPrizes, 02/10/2014. https://sixprizes.com/2014/10/02/deft-decisions/ | Jogador e autor experiente. Thinning como hábito, jogar tudo antes do Apoiador que embaralha, tamanho da mão contra N |
| **P2** | Erik Nance, "Autopilot Off: The Dangers of Passive Play", SixPrizes, 23/07/2013. https://sixprizes.com/2013/07/23/autopilot-off-the-dangers/ | Não baixar tudo no Banco; às vezes a melhor jogada é não usar a carta |
| **P3** | TCG Protectors, "The Grandmaster's Playbook: Advanced Sequencing", 04/02/2026. https://tcgprotectors.com/blogs/pokemon-blog/pokemon-tcg-advanced-sequencing-guide-grandmaster-playbook | Blog comercial; uso só os princípios. "Draw before you search", Energia por último, não baixar multi-prize sem uso |
| **P4** | TCG Protectors, "Winning the Prize Race". https://tcgprotectors.com/blogs/pokemon-blog/pokemon-tcg-prize-trade-guide-advanced-prize-mapping | Cada Pokémon no Banco entra no mapa de prizes do oponente |
| **P5** | TCG Protectors, "A Master's Guide to Resource Management" (2026). https://tcgprotectors.com/blogs/pokemon-blog/pokemon-tcg-resource-management-master-guide-2026 | "Don't play a card just because you can"; mão grande protege contra Iono |
| **P6** | RS-PK, "Draw and Search Sequencing" (sem autor, era clássica). https://sites.google.com/view/rspk47/draw-and-search-sequencing | A lista mais completa de regras de ordem entre compra, busca e embaralhar |
| **P7** | Xander Pero, "Snorlax Stall Deck Strategy", Pokemon.com, 03/01/2024. https://www.pokemon.com/us/strategy/pokemon-tcg-snorlax-stall-deck-strategy | Deck de stall de top 8 em Internacional: deck-out, juntar e guardar cartas, Pokémon de suporte como risco |
| **P8** | Tord Reklev (campeão mundial), "Bench Attacks from Alakazam ex", Pokemon.com, 16/10/2023. https://www.pokemon.com/us/strategy/pokemon-tcg-strategy-bench-attacks-from-alakazam-ex | Dano que escala com o Banco do oponente; contar Boss e trocas do oponente antes de travar |
| **P9** | Justin Basil, guias de busca, disrupção e estratégia. https://justinbasil.com/guide/search · https://justinbasil.com/guide/disruption/ · https://justinbasil.com/guide/deck-strategy/ | Referência de comunidade. Custo do Ultra Ball às vezes é benefício; stall empurra o oponente ao deck-out |
| **P10** | Pokémon-Zone, "Thin to Win". https://pokemon-zone.com/articles/thin-to-win | O site bloqueia leitura direta; números vindos do resumo do buscador: ~+1,8% no T1, 60%→66% num caso de busca de Básico |
| **P11** | PokéBeach, "Mind the Bench" (2018). https://www.pokebeach.com/2018/01/mind-the-bench | Bloqueado; só o trecho do buscador: Pokémon no Banco vira alvo de dano no Banco, Banco e gust andam juntos |
| **P12** | Deltia's Gaming, guia de Crustle. https://deltiasgaming.com/pokemon-tcg-best-crustle-deck-guide-destined-rivals/ | Kangaskhan no Ativo, Run Errand, depois Switch sem pagar recuo |
| **M1** | Reid Duke, "Sequencing", Wizards of the Coast, 17/02/2015. https://magic.wizards.com/en/news/feature/sequencing-2015-02-16 | Magic, Hall da Fama. "Proper sequencing is all about managing information" |
| **M2** | Carmen Handy, "Tips And Tricks For Proper Land Sequencing", StarCityGames, 30/03/2017. https://articles.starcitygames.com/articles/tips-and-tricks-for-proper-land-sequencing/ | Magic. Guardar informação e manter compras "vivas" |
| **M3** | Chris Reay, "Deck Thinning in Magic", Draftsim, 06/02/2024. https://draftsim.com/deck-thinning-mtg/ | Magic. Thinning cresce em deck pequeno, fim de jogo e remoção em quantidade; embaralhar desfaz parte do ganho |
| **C** | Textos de carta no Limitless: Run Errand https://limitlesstcg.com/cards/MEG/104 · Pokégear 3.0 https://limitlesstcg.com/cards/SVI/186 · Petrel https://limitlesstcg.com/cards/DRI/176 · Judge https://limitlesstcg.com/cards/POR/76 · Unfair Stamp https://limitlesstcg.com/cards/TWM/165 · Risky Ruins https://limitlesstcg.com/cards/MEG/127 · Accompanying Flute https://limitlesstcg.com/cards/TWM/142 · Mega Malamar ex https://limitlesstcg.com/cards/DLR/69 · Passimian https://limitlesstcg.com/cards/SSP/111 · Team Rocket's Factory https://serebii.net/card/ascendedheroes/203.shtml | Regras exatas |
| **Projeto** | `fundamentos.md` (F), `estatistica.md` (E), `jogadas-de-pros.md` (S1–S13), `regras.md` (R), `decks/mega-kangaskhan-crustle.md` (D), `meta/*.md`, `relatorios/padroes.md` | |

**Não consegui ler:** o guia de sequencing da ChannelFireball (404), artigos do PokéBeach (bloqueados), o Reddit r/pkmntcg (os espelhos recusaram acesso) e o vídeo "How To Play Mega Kangaskhan With Crustle" (sem transcrição). Nenhuma fonte lida fala de thinning ou sequência **deste** deck. Tudo o que é específico do Crustle/Kangaskhan aqui é [inferência] a partir dos textos e das contas.

---

## 1. Thinning do jeito que jogadores competitivos usam

### 1.1 A definição certa
Thinning é **tirar do deck, de forma duradoura, cartas que você não quer comprar**, para que as próximas cartas vistas (compra do turno, Run Errand, Lillie's, Pokégear, a recompra depois de Unfair Stamp ou Judge) tenham mais chance de ser o que importa (P10, P1).

Três palavras da definição fazem diferença:
1. **"Não quer comprar."** A carta removida precisa ser um não-out **para a pergunta do próximo turno**. Buscar o 2º Boss's Orders com Pokégear tira um out do deck: é o contrário de thinning para "achar Boss".
2. **"Duradoura."** Uma carta buscada para a **mão** volta ao deck se você jogar Lillie's Determination ou sofrer Unfair Stamp ou Judge. Ela só sai de verdade quando vai para o **tabuleiro** (Banco, evolução, Energia ligada, Ferramenta) ou para o **descarte**. No Magic é o mesmo: embaralhar desfaz parte do ganho (M3).
3. **"Próximas cartas vistas."** O ganho cresce com quantas cartas você vai ver. Por isso o mesmo thinning vale pouco com 1 compra e bastante com Run Errand, Lillie's ou Pokégear.

Nance trata o thinning como **hábito que se acumula** e que paga no fim, quando o oponente embaralha a sua mão (P1). O Draftsim mostra o mesmo no Magic: o ganho cresce em deck pequeno, no fim do jogo e quando se removem várias cartas de uma vez (M3).

### 1.2 A regra quantitativa: o ganho é relativo e cresce com o deck pequeno
Para outs poucos, a chance de achar é aproximadamente `n·K/N`. Remover **r** não-outs multiplica a chance por cerca de **N / (N − r)**. Ou seja, o ganho relativo é `r / (N − r)`.

| Deck (N) | Removidas (r) | Ganho relativo | Fase típica |
|---|---|---|---|
| 45 | 4 | +9,8% | T1–T2 |
| 25 | 4 | +19,0% | meio de jogo |
| 15 | 4 | +36,4% | fim de jogo |

E o ganho absoluto cresce com as cartas vistas. Exemplo: deck de 25 com 2 outs, removendo 4 não-outs (N 25 → 21):

| Cartas vistas | Situação | Antes | Depois | Ganho |
|---|---|---|---|---|
| 1 | Só a compra do turno | 8,0% | 9,5% | +1,5 pp |
| 3 | Compra + Run Errand | 23,0% | 27,1% | **+4,1 pp** |
| 6 | Lillie's (5 prizes ou menos) | 43,0% | 50,0% | **+7,0 pp** |
| 8 | Lillie's com 6 prizes | 54,7% | 62,9% | **+8,2 pp** |

(`chance 25 2 1` / `chance 21 2 1`, e assim por diante.)

**Correção do `fundamentos.md` §1:** "~1 ponto percentual" vale para **uma** compra num deck **cheio**. No meio do jogo, com Run Errand ou Lillie's, remover 4 cartas mortas vale **4 a 8 pontos** na pergunta "acho meu out?". Não é desprezível. Ainda assim, quase nunca justifica sozinho gastar um recurso (§1.6).

### 1.3 Thinning em relação aos outs do próximo turno (exemplo do deck)
**Situação.** Seu T3, indo em 2º, contra Dragapult ex. Crustle no Ativo, Kangaskhan no Banco, deck com 25 cartas. Restam no deck **2 Boss's Orders e 2 Pokégear**. No próximo turno, você quer Boss no Drakloak (a fonte de dano não-ex, S12). Neste turno, você pode jogar Hilda (Crustle + Growing Grass para a mão, e você usa as duas agora) e Buddy-Buddy Poffin (Dwebble + Azurill no Banco). São 4 não-outs saindo do deck: N 25 → 21.

Chance de ter Boss no próximo turno, contando que um Pokégear comprado olha 7 cartas do resto do deck:
`P = P(Boss nas cartas vistas) + P(sem Boss, com ≥1 Pokégear) × P(Pokégear acha Boss)`

| Próximo turno | Deck 25 | Deck 21 | Ganho |
|---|---|---|---|
| Só a compra (Kangaskhan fora do Ativo) | 12,1% | 15,1% | +3,0 pp |
| Compra + Run Errand (Kangaskhan Ativo) | 33,7% | **41,4%** | **+7,7 pp** |
| Compra + Run Errand, sem contar Pokégear | 23,0% | 27,1% | +4,1 pp |

**Leituras**
- **O Run Errand multiplica o valor do thinning.** O mesmo Poffin + Hilda vale +3 pp com 1 compra e +7,7 pp com Run Errand e Pokégear. [inferência, das contas]
- **O thinning precisa ser pesado contra o custo do Banco.** O Poffin põe Dwebble (70 HP) e Azurill (30 HP) na frente do Phantom Dive. Com **Risky Ruins** em jogo, eles entram com 50 e 10 HP. Aí **5 + 1 = 6 contadores** nocauteiam os dois com **um** Phantom Dive: 2 prizes de graça (`relatorios/padroes.md`, "Básico frágil no Banco com Risky Ruins"). Os +7,7 pp não pagam isso. Sem Risky Ruins, o Dwebble sobrevive aos 6 contadores, e a conta muda.
- **A pergunta certa** não é "afina?". É: **"essa jogada eu faria de qualquer jeito? Se sim, fazê-la agora também afina; se não, o afinamento não basta para justificá-la."**

### 1.4 Thinning com Lillie's: esvaziar a mão antes de embaralhar
A Lillie's Determination embaralha a mão no deck e compra 6, ou 8 com exatamente 6 prizes (C: MEG 119). As cartas mortas na mão **voltam ao deck** e diluem a compra. Por isso Nance manda **"play everything you can before using your Supporter"** quando o Apoiador embaralha ou descarta a mão (P1), e o RS-PK põe "descarregue a mão antes de efeitos de compra" no topo da lista (P6).

**Exemplo.** Deck de 28 com 3 Jumbo Ice Cream, nenhuma na mão. Mão de 5: Ultra Ball, Kangaskhan extra (você não quer baixar contra Dragapult), Lumiose City (morta neste turno), Energia, Tasty Rice Ball. Você tem 6 prizes e quer uma Jumbo depois da Lillie's.

| Linha | Antes da Lillie's | Deck na hora de comprar | Jumbo em 8 |
|---|---|---|---|
| A | Liga a Energia, usa a Rice Ball, joga Lillie's | 28 + 3 = 31 | 60,6% |
| B | O mesmo, mais Ultra Ball (descarta Kangaskhan e Lumiose) para buscar o Crustle e evoluir um Dwebble que já estava em jogo | 28 − 1 = 27 | **66,9%** |

(`chance 31 3 8` / `chance 27 3 8`.) São **+6,3 pp**. O custo é real: a única Ultra Ball, uma Lumiose e 4 cartas a menos de deck. Isso pesa num jogo de stall (§1.7).

**Regra prática [inferência a partir de P1 e P6]:**
- Antes da Lillie's, jogue **tudo o que vai para o tabuleiro ou para o descarte de qualquer jeito**: Básicos que você baixaria, evolução, Energia que você ligaria **nesta** jogada, Ferramenta, cura que entra inteira.
- **Não** busque para a **mão** antes da Lillie's, a não ser que a carta seja jogada na hora. A carta buscada volta ao deck. É o motivo do "draw before you search" (P3).
- A exceção do "Energia por último": se você vai jogar Lillie's e a Energia da mão tem um alvo bom, **ligue antes**. Senão ela volta ao deck e você troca uma Energia certa por uma chance.

### 1.5 Thinning e a recompra forçada (Unfair Stamp, Judge)
- **Unfair Stamp** (ACE SPEC): só pode ser jogado se um Pokémon de quem joga foi nocauteado no último turno do oponente. Cada jogador embaralha a mão no deck; quem joga compra 5, o oponente compra 2 (C: TWM 165).
- **Judge** (Perfect Order, marca J, legal): cada jogador embaralha a mão no deck e compra 4 (C: POR 76).

Nos dois casos, a sua **mão vira deck**. O que conta para a mão nova é a **densidade do deck**, não o tamanho da mão antiga. Exemplo: você quer um Apoiador (9 restantes) na recompra.

| Deck + mão embaralhada | Unfair Stamp (2 cartas) | Judge (4 cartas) |
|---|---|---|
| 28 (mão com 3 cartas mortas) | 54,8% | 81,1% |
| 25 (as 3 mortas já no tabuleiro ou descartadas) | **60,0%** | **85,6%** |

Daí vem a regra que P5 e P1 descrevem para o Iono e o N: **contra deck que embaralha a sua mão, tabuleiro é mais seguro que mão.** O que está no Banco, ligado ou descartado não volta.

**Detalhe do seu deck [inferência]:** o Unfair Stamp do oponente só fica ativo **no turno seguinte a um nocaute seu**. Como o Crustle raramente nocauteia cedo, o Stamp costuma estar morto. O risco aparece logo depois de um Superb Scissors ou de um Boss que nocauteia. **Antes** desse ataque, descarregue a mão no tabuleiro. O Judge não tem condição: contra listas com Judge, a mão grande de stall está sempre em risco.

### 1.6 Quando "usar Ultra Ball sem alvo crítico" é correto
O `fundamentos.md` §1 dizia que é "quase sempre troca ruim". Isso continua valendo **como padrão**: ela custa 2 cartas da mão, é a única cópia da lista, e este deck **não tem como reaproveitar o descarte**. No Justin Basil, o custo é "muitas vezes um benefício" (P9), mas isso vale para decks que usam o descarte, não para este. As exceções em que é certo [inferência, das contas e textos]:

1. **Antes da Lillie's, com 2 cartas realmente mortas e um Pokémon que entra em jogo na hora** (exemplo de §1.4). Saem 4 cartas da recompra: a Ultra Ball, os 2 descartes e o Pokémon buscado. Ganho de cerca de +6 pp na recompra.
2. **Antes de um Stamp ou Judge esperado, convertendo mão em tabuleiro.** É o mesmo raciocínio de §1.5.
3. **Contra Eri no próximo turno.** A Eri descarta até 2 Itens da sua mão (D §2d). Uma Ultra Ball que seria perdida para a Eri vale mais usada agora.
4. **Contra Accompanying Flute.** A Flute é jogada **pelo oponente**: ele revela as 5 do topo do **seu** deck e põe no **seu** Banco os Básicos que quiser (C: TWM 142). Com 2 Kangaskhan num deck de 35, a chance de a Flute achar pelo menos 1 é de **26,9%**. Com 1, cai para **14,3%** (`chance 35 2 5` / `chance 35 1 5`). Buscar um Kangaskhan para a **mão** tira esse alvo de 3 prizes do alcance da Flute sem expô-lo no Banco.
5. **Checar prizes (informação), quando não há outra busca no turno e a resposta muda o plano.** Exemplo: saber se 2 Crustle estão nos prizes decide se você pode arriscar o Kangaskhan como escudo (§3.4). Poffin, Petrel e Hilda também revelam o deck. Se uma delas vai ser jogada no turno, ela faz o serviço.

**Quando não é correto:** "para afinar" num deck cheio (ganho < 1 pp por carta), quando um dos descartes seria útil depois, ou num jogo de stall em que o deck já é o relógio (§1.7).

### 1.7 Quando o thinning é contraproducente
1. **Deck-out em partidas de stall.** Perde quem não consegue comprar no início do turno (R §6). Numa partida em que o oponente não fere o Crustle, o jogo vira **contagem de cartas**. A vitória é por deck-out dele ou pelo relógio (P7, P9; o Mundial de 2026 foi decidido assim, S1).
   - **Cada carta buscada é uma carta a menos de relógio.** Num turno de stall que consome 1 carta (só a compra), um Poffin que tira 2 Básicos do deck custa **2 turnos** de deck.
   - **Run Errand é opcional** ("you may", C: MEG 104). Ele compra 2: com ele, o deck acaba **3 vezes mais rápido** (30 cartas = 10 turnos, contra 30 turnos só com a compra). Na fase de trava, se a mão já tem o que o plano precisa, **pular o Run Errand é jogada, não preguiça**. Além disso, o Run Errand exige o Kangaskhan **no Ativo**. Na trava, o Crustle está no Ativo, então usar o Run Errand exige duas trocas no mesmo turno (Switch, Zinnia ou recuo 3).
   - **A Lillie's pode devolver cartas ao deck.** O saldo do deck é `mão − 6` (ou `mão − 8` com 6 prizes). Com mão de 10 e 6 prizes, o deck **ganha** 2. Com mão de 2 e 6 prizes, **perde** 6. Num jogo de stall, jogue a Lillie's com mão grande, ou não jogue.
   - Tenha atenção a moinho: o Undermine do Mega Excadrill descarta 2 do seu deck (D §4).
2. **Gastar recurso único.** Ultra Ball (1), Poffin (1), Lumiose (1) e Hero's Cape (1) usados agora "para afinar" não estão lá quando o turno que decide chegar (F §1).
3. **Mão que vai ser embaralhada.** Buscar para a **mão** antes da Lillie's, ou num turno em que o oponente pode Judge ou Stamp, não afina: a carta volta.
4. **Thinning que tira outs.** Petrel buscando Pokégear tira um out de "achar Apoiador". Pokégear pegando Lillie's tira o único jeito de recomprar.
5. **Informação dos prizes.** Enquanto você não buscou no deck, a chance de uma carta não vista estar nos prizes é `6 / (deck + 6)`. Ela **sobe** à medida que o deck encolhe: 11,3% com deck de 47, 14,6% com 35, 19,4% com 25 e 28,6% com 15. Thinning e compras não mudam **onde** as cartas estão, mas deixam o deck menor e tornam "a carta está nos prizes" mais provável. Depois da primeira busca, você **sabe**, e a conta passa a ser exata (E §3.4).

---

## 2. Sequencing: a ordem das jogadas no turno

### 2.1 Os três princípios (Pokémon e Magic concordam)
1. **Planeje o turno inteiro antes da primeira ação.** "Think through your entire turn before you do anything" (M1). No Pokémon, defina o objetivo: o que precisa estar verdadeiro no fim do turno?
2. **Informação antes de compromisso.** Primeiro o que compra, olha ou revela cartas para você. Por último o que é irreversível ou revela algo ao oponente (M1, P3). Reid Duke resume: sequenciar é **gerenciar informação** (M1).
3. **Negue informação ao oponente.** Faça o oponente decidir com o mínimo de informação, e só revele o que precisa (M1, M2, P3).

### 2.2 As regras de ordem e o porquê de cada uma
| # | Regra | Por quê | Exceção | Fonte |
|---|---|---|---|---|
| 1 | **Run Errand primeiro** | São 2 cartas grátis que mudam todo o resto. Nada na mão depende de ele vir depois | Na trava de stall, pense se precisa comprar (§1.7). Com Iron Thorns ou Watchtower, ele está desligado (D §4) | M1, P6 (compra incontrolável antes de escolhas) |
| 2 | **Pokégear antes de escolher o Apoiador** | Ele pode trazer um Apoiador melhor que o da mão | Se o Apoiador da mão já resolve o turno, guarde o Pokégear: ele vale mais no turno sem Apoiador, e usá-lo à toa revela e gasta deck | `relatorios/padroes.md` (padrão recorrente do jogador) |
| 3 | **Compra antes de busca** (Lillie's antes de Ultra Ball) | A busca escolhe melhor com a mão final. Com Lillie's, a carta buscada para a mão volta ao deck | Busca que vai **para o tabuleiro** (Poffin, Lumiose) pode vir antes e afina a recompra (§1.4). Se o alvo da busca é único e pode vir na compra, busque antes (P6, regra 2) | P3, P6 |
| 4 | **Descarregue a mão antes do Apoiador que embaralha** | O que fica na mão volta ao deck e dilui a compra | Não baixe o que cria alvo ruim (§3) só para descarregar | P1, P6 |
| 5 | **Busca específica antes de busca geral** | A específica (Poffin: Básico com até 70 HP; Hilda: Evolução + Energia) pode revelar algo que muda o uso da geral (Ultra Ball, Petrel) | — | P6 |
| 6 | **Energia o mais tarde possível** | É irreversível (1 por turno) e mostra qual será o atacante | Liga antes se for custo de algo no turno, ou antes da Lillie's (§1.4) | P3 |
| 7 | **Evolua assim que puder** | O Crustle é o muro. Na mão, ele não protege nada e volta ao deck com a Lillie's | Segurar a evolução só para esconder informação raramente compensa neste deck | P1 |
| 8 | **Estádio no momento certo** | Ele fica e serve aos dois lados | Lumiose **encerra o turno**: sempre por último. Para substituir Risky Ruins ou Legendary Pyroduct, jogue o seu Estádio **antes** de baixar Básicos ou de precisar do Rock Inn | R; S13; `meta/mega-rayquaza.md` |
| 9 | **Troca de Ativo por último, antes do ataque** | Decide com a mão completa | Se a troca é para usar o Run Errand, ela vem **primeiro** (Switch → Kangaskhan Ativo → Run Errand → Switch de volta) | P12 |
| 10 | **Revele o mínimo** | Pokégear e Petrel **revelam** a carta escolhida (C: SVI 186, DRI 176). Mão, Banco e Energias contam ao oponente seu plano | Revelar de propósito, para forçar o oponente a jogar ao redor de algo, é jogada avançada; só faça sabendo o porquê | M1, M2, P3 |

### 2.3 Ordem com as cartas do seu deck
- **Team Rocket's Factory + Petrel.** A Factory deixa comprar 2 **depois** que você jogou um Apoiador "Team Rocket" no turno (C: Factory). A ordem obrigatória é **Petrel → (busca) → Factory: compra 2**. A escolha da Petrel acontece sem as 2 cartas da Factory. Para compensar, use **Run Errand e Pokégear antes da Petrel**. Se a Factory está na mão, ela pode ser jogada depois da Petrel e ainda comprar.
- **Petrel não é out para Boss no mesmo turno.** Ela é Apoiador, então buscar Boss com ela só serve para o próximo turno, e o Boss fica revelado (C: DRI 176).
- **Hilda × Ascension.** A Ascension do Dwebble busca e evolui usando o **ataque**. A Hilda (Evolução + Energia) usa o **Apoiador** e exige um Dwebble em jogo desde o começo do turno para evoluir à mão (R §4). Se você já tem Dwebble no Ativo e Energia para o ataque, a Ascension deixa o Apoiador livre para Boss ou Lillie's.
- **Ultra Ball.** Ela vem depois de tudo que compra (Run Errand, Lillie's, Pokégear, Factory). Assim você descarta as 2 cartas menos úteis da **mão final**.
- **Poffin.** Use antes da Lillie's (afina), **depois** de trocar a Risky Ruins do oponente e **só** se os Básicos sobrevivem ao que o oponente tem (§3).
- **Jumbo Ice Cream.** Exige 3 Energias no Ativo. Ligue a 3ª Energia, depois a Jumbo, depois ataque. A **Tasty Rice Ball** cresce com outras Rice Ball no descarte: use primeiro a que cura inteira.
- **Switch × Zinnia's Trust.** A Zinnia troca e move uma Energia do que saiu para o novo Ativo, mas usa o Apoiador. O Switch é Item. Se o Apoiador do turno é Boss ou Lillie's, use o Switch.

### 2.4 Checklist de sequência para o Mega Kangaskhan ex / Crustle
Use na ordem. Cada passo tem a sua exceção.

1. **Defina o fim do turno.** Exemplos: "Crustle no Ativo com 3 Energias e Jumbo", "Boss no Drakloak", "pelo menos 1 Pokémon no Banco que sobreviva ao que ele tem". Pergunte também: **o que o oponente pode fazer no próximo turno?** Boss? Phantom Dive? Cursed Blast? Unfair Stamp, se você vai nocautear?
2. **Run Errand**, se o Kangaskhan está no Ativo. *Exceção:* fase de trava com risco de deck-out (§1.7).
3. **Substitua o Estádio ruim** (Risky Ruins, Pyroduct) **antes** de baixar Básicos ou de depender do Rock Inn.
4. **Pokégear**, se o Apoiador do turno ainda não está decidido. *Exceção:* o Apoiador da mão já resolve o turno.
5. **Itens que vão para o tabuleiro e que você faria de qualquer jeito**: Poffin (só Básicos que sobrevivem), evolução, Ferramenta. *Exceção:* contra Psychic Marionette, Phantom Dive ou Risky Ruins, cada Básico a mais custa dano ou prize (§3).
6. **Escolha o Apoiador.**
   - **Lillie's:** descarregue antes o que iria ao tabuleiro, incluindo a Energia com alvo certo.
   - **Petrel:** com Factory, compre 2 depois.
   - **Boss:** decida o alvo por último, com a mão completa.
   - **Hilda:** a Energia que ela traz é a do turno.
7. **Buscas para a mão** (Ultra Ball), depois de toda compra, descartando o que a mão final não usa.
8. **Energia do turno.** *Exceção:* já ligada antes da Lillie's.
9. **Cura** (Jumbo depois da 3ª Energia; Rice Ball).
10. **Troca de Ativo** (Switch ou Zinnia) e recuo.
11. **Lumiose City**, só se nada mais vai acontecer no turno, porque ela encerra o turno.
12. **Atacar ou passar.** Antes de nocautear, pergunte o que o nocaute libera ao oponente: Unfair Stamp, Fezandipiti ex ou a janela da Special Red Card (S2, S10).
13. **Antes de passar:** a mão que fica está protegida contra o que ele joga? Contra Judge, Stamp, Xerosic, Eri ou Knock Off, o que é valioso vai ao tabuleiro. Contra Boss, spread ou Marionette, o que é exposto fica na mão (§3.3).

---

## 3. Banco: quando colocar e quando segurar

### 3.1 Custos de pôr um Pokémon no Banco
| Custo | Mecanismo exato | No seu deck |
|---|---|---|
| **Prize exposto a Boss's Orders** | Boss troca um Pokémon do Banco do oponente com o Ativo dele (C: MEG 114). "Every Pokémon you bench is a potential part of your opponent's prize map" (P4); não baixe multi-prize sem usar no turno (P3, P4) | O Rock Inn protege **só o Crustle**. Dwebble, Azurill e Kangaskhan puxados para o Ativo tomam dano de ex normalmente. **Contra deck só de ex, todo prize que ele pega vem dos seus Pokémon que não são Crustle** [inferência, do texto do Crustle] |
| **Dano espalhado no Banco** | Phantom Dive: 6 contadores no Banco como ele quiser (C: TWM 130). Cursed Blast: 13 contadores num Pokémon, é Habilidade (PRE 37). Low-HP Básicos são o alvo do spread (https://rarecandy.com/blog/players-guide-dragapult-ex-explained) | Azurill (30) cai com 3 contadores. Dwebble (70) sobrevive a um Phantom Dive. Crustle (150, +20 por Growing Grass) sobrevive a um Cursed Blast sozinho (D §4). Mist bloqueia o Phantom Dive (efeito de ataque), não o Cursed Blast |
| **Dano que escala com o seu Banco** | Psychic Marionette do Mega Malamar ex: 70 por Pokémon **no Banco do oponente de quem ataca** (C: DLR 69). Mind Jack do Alakazam ex fazia o mesmo (P8) | O Crustle bloqueia o Malamar (ex), mas o **Kangaskhan no Ativo** não. Com 5 no Banco são 350, o que nocauteia o Kangaskhan (300) |
| **Correção: Passimian não conta o seu Banco** | Coordinated Throwing: 20 por **Básico do próprio atacante** em jogo (C: SSP 111) | O tamanho do seu Banco é irrelevante contra o Passimian. O que importa é o Banco **dele** |
| **Risky Ruins** | 2 contadores em todo Básico não-[D] que um jogador põe no **próprio** Banco **no próprio turno** (C: MEG 127) | Dwebble 70 → 50, Azurill 30 → 10, Kangaskhan 300 → 280. Vale para mão, Poffin e Lumiose. **Não** vale para a Flute, que põe no seu Banco no turno dele |
| **Accompanying Flute** (do oponente) | Ele revela 5 do topo do **seu** deck e põe os Básicos que quiser no **seu** Banco (C: TWM 142) | Banco involuntário: alimenta a Marionette e cria alvo de 3 prizes. Kangaskhan na **mão** fica fora do alcance (§1.6). Banco cheio (5) bloqueia a Flute, mas leva a Marionette ao máximo |
| **Informação revelada** | Benching early "gives your opponent more information than necessary" (https://sportskeeda.com/pokemon/5-tips-beginners-pokemon-tcg) | Mostra quantos Kangaskhan você aceita expor e onde vai a próxima Energia |
| **Mão contra tabuleiro** | Unfair Stamp, Judge, Xerosic e Eri atingem a **mão**. Boss, spread, Marionette e Flute atingem o **tabuleiro** | Baixar protege da disrupção de mão e expõe ao resto. Segurar faz o contrário. **Por isso a decisão depende do matchup** (§3.3) |

### 3.2 Benefícios de ter Pokémon no Banco
1. **Não perder por Banco vazio.** Se o Ativo é nocauteado e não há substituto, você perde (R §6). **As 4 derrotas do jogador terminaram com o Banco vazio** (`relatorios/2026-11-12-todas.md`). Regra do projeto: com 1 Pokémon em jogo, a primeira busca resolve isso (`relatorios/padroes.md`).
2. **Evoluir no próximo turno.** O Dwebble precisa estar em jogo desde o início do turno para evoluir pela mão ou pela Hilda (R §4). Baixar hoje = Crustle amanhã.
3. **Run Errand e Ascension.** Os dois exigem o Pokémon **no Ativo**. Um Kangaskhan ou Dwebble no Banco só funciona depois de uma troca. Na abertura, o melhor lugar do Kangaskhan é o **Ativo** (P12, D §3).
4. **Opções de recuo e pivô.** O Azurill tem recuo 0 e serve de pivô. O Crustle e o Kangaskhan têm recuo 3, e trocar entre eles sem Switch custa 3 Energias.
5. **Alvo para Energia.** O Azurill (Bouncy-Bounce Charge) liga uma Energia num Pokémon do **Banco** (C: DLR 80). Sem Banco, o ataque não faz nada.
6. **Contra o Passimian, nada muda.** Ver a correção acima.

### 3.3 Como decidir, por matchup [inferência, a partir de `meta/*.md` e dos textos]
Pergunta-base para cada Pokémon que você vai baixar: **"ele tem função neste turno ou no próximo? E o que o oponente pode fazer com ele antes disso?"** (P2: "you don't have to bench everything"; P3, P4).

| Oponente | O que pune o Banco | Banco-alvo | Mão ou tabuleiro? |
|---|---|---|---|
| **Dragapult ex** (Risky Ruins, Phantom Dive, Munkidori, Unfair Stamp) | Spread, Ruins, Boss em Básicos | 2 a 3: Crustle e Dwebble com Mist. Azurill só sem Ruins e sem spread pronto | Tabuleiro depois de você nocautear (Stamp). Fora disso, segure Básicos frágeis |
| **Dragapult/Dusknoir, Talonflame/Dusknoir** | Cursed Blast (130), Fezandipiti Cruel Arrow | Pequeno. Nada de Kangaskhan ferido no Banco | Mão |
| **Mega Malamar / Toxtricity** | Marionette (70 por Pokémon), Flute, Ruins, Knock Off | **3 ou menos**. Kangaskhan extra na mão, não no deck (Flute) | Mão para Pokémon; o resto ao tabuleiro (Knock Off) |
| **Mega Rayquaza ex** (Pyroduct, Storm Emerald em todos, Boss, Stamp, SRC) | Spread por Energia, Boss no Kangaskhan, Pyroduct desliga o Rock Inn | No máximo 1 Kangaskhan em jogo | Tabuleiro contra Stamp/SRC; Estádio para trocar o Pyroduct guardado na mão |
| **Deck só de ex sem resposta ao Crustle** (Flareon/Noctowl sem Tauros, Iron Thorns) | Só Boss nos seus não-Crustle | **Mínimo de Pokémon que não são Crustle**. Banco de Crustles é imune | Tabuleiro (eles só alcançam o que não é Crustle) |
| **Decks de 1 prize** (Slowking, Festival Lead, Lopunny) | Ataques ao Banco (Kyurem Trifrost), dano no Crustle | Mais largo: você precisa de substitutos | Tabuleiro |

### 3.4 O Mega Kangaskhan ex no deck de stall: quando perdê-lo é aceitável
**Os fatos.**
- O Kangaskhan dá **3 prizes**. Dois nocautes encerram a partida (D §1).
- Ele é o motor (Run Errand), e o Crustle é o muro.
- Contra ex, o único caminho do oponente aos prizes são seus Pokémon **que não são Crustle**. Se ele não tem resposta não-ex, depois de pegar 3 prizes de um Kangaskhan ele precisa de mais 3, e só os acha em Dwebble, Azurill ou num 2º Kangaskhan.

**Quando perder 1 Kangaskhan é aceitável, ou até a melhor linha [inferência]**
1. **O oponente não tem resposta ao Crustle** (nenhum atacante não-ex, nada que ignore efeitos no Ativo, sem Pyroduct, sem Cursed Blast), e você **consegue não expor mais nada** depois. Ou seja: só Crustles em jogo, nenhum outro Kangaskhan no Banco e Dwebbles só quando evoluem logo. Aí o jogo vira **contagem de recursos e deck-out**. Os 3 prizes não aproximam o oponente da vitória se ele não acha os outros 3 (P7, P9; S1 mostra o Mundial decidido por deck-out).
2. **O Kangaskhan é um escudo que compra tempo.** Ele tem 300 HP. Contra um ataque de 200, ele aguenta **2 turnos**, que dão 2 Run Errand (4 cartas) e tempo de montar o Crustle. Salvar o Kangaskhan custaria Switch, Zinnia ou o recuo de 3 Energias, que deveriam ir para o Crustle. Se esses recursos valem mais que os 3 prizes **neste matchup**, deixá-lo cair é certo.
3. **Ele está preso no Ativo** (Boss + Shadow Bind, ou recuo 3 sem Energia) e tirá-lo gastaria a única troca que você tem para recolocar o Crustle depois.
4. **Ele sair de jogo tira um alvo permanente.** Enquanto há Kangaskhan em jogo, cada Boss do oponente ameaça 3 prizes. Sem ele, o Boss só alcança 1-prizers ou Crustles imunes. **Mas o ganho real é não pôr o segundo em jogo**, não perder o primeiro.
5. **Bônus de deck-out:** sem Kangaskhan no Ativo não há Run Errand, então o seu deck dura mais na fase de trava (§1.7).

**Quando NÃO é aceitável**
1. **O oponente tem respostas não-ex ao Crustle.** Exemplos:
   - Dragapult: Drakloak 70, Munkidori e Budew;
   - Dusknoir: Cursed Blast 130;
   - Paldean Tauros: 90 + 90 contra Stage 1 e fraqueza a Fogo;
   - Hop's Snorlax: até 230;
   - Metagross;
   - Sableye sem Mist;
   - Spiky Hopper do Mega Lopunny ex, que ignora o Rock Inn;
   - Mega Rayquaza com Pyroduct (D §4).
   
   Depois de 3 prizes do Kangaskhan, ele fecha com **Crustle + Dwebble + Azurill (1 + 1 + 1)** ou com o 2º Kangaskhan.
2. **Corrida de prizes.** Contra decks de 1 prize, o Kangaskhan com Hero's Cape é o seu atacante (D §3). Entregar 3 de 6 prizes num nocaute, quando o oponente precisaria de 6 nocautes, é a pior troca possível: P4 chama de bom só o lado que pega mais prizes do que dá.
3. **Você ainda precisa do motor.** Sem outro Kangaskhan **seguro** para o Ativo, você fica só com compra do turno, Lillie's e Pokégear.
4. **Ele já vai ser o 2º.** Dois Kangaskhan nocauteados são 6 prizes. Se um já caiu, o segundo **não entra em jogo** salvo para fechar a partida.

**Regra de bolso para o conselho:** antes de chamar a perda de um Kangaskhan de aceitável, conte **os caminhos do oponente até os 3 prizes restantes**: as fontes de dano não-ex na lista dele (`meta/*.md`) mais os seus Pokémon que não são Crustle e que estarão expostos. Zero caminhos: aceitável. Um ou mais: é perda real de metade da partida.

---

## Como o conselho deve aplicar isto

1. **Thinning nunca é o motivo principal sem conta.** Ao citar thinning, rode `chance N K n` antes e depois, diga o ganho em pontos para a pergunta do **próximo turno** (que out, quantas cartas vistas, contando Run Errand e Pokégear) e compare com o custo (recurso único, Banco exposto, deck-out). A pergunta é: "a jogada se paga sem o afinamento?" (F §1).
2. **Thinning só conta se for duradouro.** Busca para a mão antes de Lillie's, Judge ou Stamp não afina. Busca para o tabuleiro e descarte afinam.
3. **Em fase de trava, o deck é o relógio.** Em partidas de stall, conte os decks dos dois lados. Marque como erro: Run Errand, busca ou Lillie's com mão pequena que gastaram deck sem necessidade quando o oponente não tinha resposta ao Crustle. Marque como acerto pular o Run Errand nesse cenário.
4. **Julgue a ordem do turno pela checklist §2.4.** Os erros mais caros são:
   - Apoiador escolhido com Pokégear na mão (padrão recorrente do jogador);
   - busca para a mão antes da Lillie's;
   - Básico baixado antes de substituir a Risky Ruins;
   - Lumiose antes do fim;
   - Energia ligada antes de comprar sem motivo;
   - Ultra Ball antes das compras.
   
   Mostre a ordem alternativa e o que ela teria revelado **com a informação daquele momento** (sem hindsight).
5. **Banco: avalie cada Pokémon baixado.** Ele tinha função neste turno ou no próximo? Que punições estavam **visíveis ou prováveis** no matchup (Boss, spread, Marionette, Flute, Ruins)? Havia alternativa de deixá-lo na mão? Nunca critique um Banco ≥ 1 em si: o Banco vazio foi o fim das 4 derrotas.
6. **Mão contra tabuleiro depende do oponente.** Contra Stamp, Judge, Xerosic, Eri ou Knock Off, o tabuleiro protege. Contra Boss, spread, Marionette ou Flute, a mão protege. O Stamp só fica ativo depois de um nocaute seu.
7. **Kangaskhan perdido: conte os caminhos do oponente** até os 3 prizes restantes (§3.4) antes de chamar a jogada de erro ou de acerto.
8. **Separe decisão de resultado.** Uma linha com 41% de achar o Boss que não achou não é erro. Uma linha com 34% quando havia 41% disponível é erro de poucos pontos: diga o tamanho dele.
