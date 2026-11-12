# Mega Kangaskhan ex / Crustle: base de conhecimento

Pesquisa feita em 2026-11-11/12. Formato Standard 2026 com **Delta Reign (DLR)**, lançado em 6/nov/2026 e legal no TCG Live desde então.

**Como ler este arquivo**
- Cada ponto traz a URL de onde saiu.
- **[inferência]** marca uma conclusão minha, tirada do texto das cartas ou dos números, que nenhum jogador escreveu. Trate como hipótese a testar.
- Todas as estatísticas são do Limitless:
  - **Labs** (`labs.limitlesstcg.com`): torneios presenciais. Win% = (V + E/3) / partidas.
  - **Play** (`play.limitlesstcg.com`): torneios online jogados no TCG Live. Win% = V / partidas.
- No Limitless, o arquétipo se chama **"Crustle"** (slug `crustle-dri`). A média de 74 listas é 3,95 Mega Kangaskhan ex por lista, então "Crustle" no Limitless é este deck (https://limitlesstcg.com/decks/341/cards).

**Fontes e o que cada uma vale**
| Fonte | Confiabilidade | O que dá |
|---|---|---|
| Limitless (listas, resultados, Labs, Play) | Alta | Dados brutos |
| Artigo do Cards Realm (mai/2026) | Média | Descreve uma lista antiga |
| Guia do Deltia's Gaming (mai/2026) | Média | Genérico |
| TCGplayer, top decks de novembro | Média–alta | Contexto do meta. A versão de outubro, que falava do Crustle, foi substituída e só sobra em trechos de busca |
| PokéBeach | Baixa aqui | Atrás de paywall e Cloudflare: só li trechos públicos ou indexados |
| Vídeo "How To Play Mega Kangaskhan With Crustle" (canal Pokemon Trainer Nguyen) | Não usado | Bloqueado: só confirmei o título |
| Trainer Hill | Não usado | Nenhuma página encontrada |
| Reddit | Não usado | Nenhuma discussão encontrada |

---

## 0. Papel do deck: stall, muralha contra ex (ler antes de julgar qualquer jogada)
Fonte: o jogador (2026-11-12), coerente com as seções 1 e 3.

- **O deck é quase um stall.** O plano principal é o Crustle (Mysterious Rock Inn) segurar os atacantes ex do oponente enquanto o jogador acumula recursos e pega prizes devagar. O Mega Kangaskhan ex é motor (Run Errand) e atacante de apoio, não o centro do plano.
- **Perder o Kangaskhan pode ser bom.** Ele dá 3 prizes, mas:
  - um Kangaskhan nocauteado deixa de poder ser preso no Ativo (recuo 3) por Boss's Orders ou Catcher;
  - contra um oponente **sem respostas ao Crustle** (só atacantes ex, sem contadores por habilidade, sem Pyroduct, sem ataque que ignore habilidade), ceder 3 prizes não aproxima a vitória dele. Ele ainda precisa passar pelo Crustle, e o jogo vira contagem de recursos e de deck.
- **Quando o Kangaskhan deve ser protegido:** quando o oponente **tem resposta ao Crustle** (Paldean Tauros, Cursed Blast, Phantom Dive no Banco, Legendary Pyroduct, Lopunny/Dudunsparce, Metagross, Slowking etc.) ou quando a partida virou corrida de prizes. Aí os 3 prizes do Kangaskhan são o caminho mais curto para a vitória dele.
- **Pergunta obrigatória do analista antes de chamar de erro uma exposição do Kangaskhan:** o oponente tem, ou pode ter pela lista típica, resposta ao Crustle? Quantos prizes ele precisa depois disso, e por qual caminho?
- **Consequências para a análise:**
  - "Proteger o Banco" e "não expor o Mega" não são regras absolutas neste deck: dependem do matchup;
  - numa partida de stall, gastar recursos cedo e afinar o deck demais pode levar a deck-out (ver `conhecimento/thinning-sequencia-banco.md`);
  - o que nunca é aceitável é ficar sem Pokémon no Banco quando o Crustle pode cair, ou deixar o Crustle sem Energia contra quem tem resposta não-ex.

## 1. O que o deck faz e por que funciona

### O muro: Crustle
- **Mysterious Rock Inn** previne todo o dano de ataques de Pokémon ex do oponente. O Crustle é Stage 1 de Grama, tem 150 HP, fraqueza a Fogo e recuo 3. **Superb Scissors** [GCC] causa 120, e esse dano não é afetado por efeitos no Ativo do oponente (https://limitlesstcg.com/cards/DRI/12).
- O Crustle dá **1 prize**. Quem joga com ex precisa de outro plano: um atacante não-ex ou contadores por habilidade (https://deltiasgaming.com/pokemon-tcg-best-crustle-deck-guide-destined-rivals/).
- **Ele previne dano, não efeitos.** Condições especiais e outros efeitos de ataque continuam valendo, e a Mist Energy cobre essa brecha (https://pokemon.cardsrealm.com/en-us/articles/pokemon-tcg-standard-deck-tech-anti-meta-crustle-praga-regional-runner-up).
- **[inferência]** Pôr contadores de dano não é "dano". Por isso:
  - os contadores do Phantom Dive passam pelo Crustle, a menos que ele tenha **Mist Energy**;
  - o Powerful Hand do Alakazam também passa, a menos que haja Mist;
  - o Cursed Blast do Dusknoir e o Adrena-Brain do Munkidori passam de qualquer jeito, porque são habilidades e não efeitos de ataque. Isso bate com a partida #7 do jogador (`relatorios/2026-11-11-7.md`).

### O motor: Mega Kangaskhan ex
- **Run Errand:** compra 2 cartas, uma vez por turno, se ele estiver no Ativo, e só um Run Errand por turno. **Rapid-Fire Combo** [CCC] causa 200 + 50 por cara. Tem 300 HP, dá **3 prizes**, tem fraqueza a Luta e recuo 3 (https://limitlesstcg.com/cards/MEG/104).
- A versão anterior do deck, sem compra em jogo, era boa para a época. O deck melhorou com 4 Mega Kangaskhan ex de suporte, e o plano é abrir com Kangaskhan e montar o Crustle no Banco (PokéBeach, "Stonewalled", só o trecho público: https://www.pokebeach.com/?p=322309).
- Ele é motor de compra e também um finalizador no fim de jogo (https://deltiasgaming.com/pokemon-tcg-best-crustle-deck-guide-destined-rivals/).
- **[inferência]** Ele é o ponto fraco do deck. Cada Kangaskhan nocauteado dá 3 prizes, então **dois nocautes encerram a partida**. Proteger o Kangaskhan de Boss's Orders e de snipe é tão importante quanto montar o Crustle.

### As peças de apoio
| Carta | Para que serve |
|---|---|
| **Growing Grass Energy** | Dá +20 HP ao Pokémon de Grama. Com 4 no Crustle, são +80 HP, e o artigo chama isso de essencial (https://limitlesstcg.com/cards/POR/86, https://pokemon.cardsrealm.com/en-us/articles/pokemon-tcg-standard-deck-tech-anti-meta-crustle-praga-regional-runner-up) |
| **Spiky Energy** | Põe 2 contadores no atacante quando o Pokémon Ativo leva dano. Facilita o nocaute com Superb Scissors (resumo de busca do artigo de outubro da TCGplayer, hoje substituído: https://www.tcgplayer.com/content/article/The-Best-Pok%C3%A9mon-TCG-Decks-Right-Now-September-2026/df18897b-3902-41b9-9eff-3b7fefd93820/) |
| **Mist Energy** | Previne efeitos de ataque. Segundo o mesmo resumo de busca, serve para o Mind Bend do Munkidori (a confusão) |
| **Hero's Cape** | ACE SPEC, +100 HP. No Crustle, chega a 250 HP antes das Energias (Cards Realm). Fonte separada: ela permite atacar com um Kangaskhan de 400 HP contra decks de 1 prize (https://www.tcgplayer.com/content/article/The-Best-Pok%C3%A9mon-TCG-Decks-Right-Now-November-2026/df18897b-3902-41b9-9eff-3b7fefd93820/, comentário sobre o Basic Box) |
| **Jumbo Ice Cream** | Cura 80 do Ativo com 3+ Energias, e o Crustle que ataca tem 3. O artigo chama de uma das cartas mais importantes para manter o Crustle vivo (Cards Realm, Deltia's). Está em 4 cópias em 100% das listas (média 4,00, https://limitlesstcg.com/decks/341/cards) |

### Condições de vitória típicas
1. **Muro contra decks de ex.** O Crustle fica no Ativo enquanto o oponente tem um ex no Ativo. Isso força o oponente a recuar ou a não causar dano (Deltia's).
2. **Boss's Orders em ex de recuo alto.** Mesmo que o oponente tenha resposta, ele gasta um recurso (Deltia's).
3. **[inferência]** Sem dano no Crustle, o oponente fica preso:
   - Boss's Orders puxa Pokémon de recuo alto ou peças do motor;
   - a Spiky Energy e o Superb Scissors (120) acumulam dano;
   - o jogo é fechado com Boss no Pokémon de 2 prizes que estiver mais fraco.
4. **[inferência]** Com 4 Boss's Orders, Eri e Xerosic, o deck também ganha tirando recursos: mão, Itens e Ferramentas.
5. **Prova estatística:** a Labs registra muitos empates (por exemplo, 181 em 1.116 partidas em Baltimore). É o perfil de um deck lento que ganha no cansaço. Quando o tempo acaba, sai empate (https://labs.limitlesstcg.com/0072/decks/crustle-dri/matchups).

---

## 2. Listas de referência e diferenças

### 2a. Formato anterior (30C, antes do Delta Reign): torneios presenciais

**L1. Rune Heiremans: 5º no Mundial 2026 (28/ago/2026).**
- Mesma lista de 60 cartas: Satoshi Matsui (6º), Rahul Reddy (38º) e outros (https://limitlesstcg.com/decks/list/28756).
- **Pokémon (10):** 4 Mega Kangaskhan ex, 3 Dwebble, 3 Crustle.
- **Apoiadores:** 4 Petrel, 4 Lillie's, 4 Boss, 3 Eri, 2 Hilda, 1 Xerosic, 1 Pokémon Center Lady.
- **Itens e Ferramentas:** 4 Jumbo, 3 Pokégear, 2 Poffin, 1 Special Red Card, 1 Switch, 1 Ultra Ball, 1 Enhanced Hammer, 1 Handheld Fan, 1 Hero's Cape.
- **Estádios:** 1 Lumiose City, 1 Festival Grounds, 1 Team Rocket's Factory.
- **Energias (13):** 4 Growing Grass, 4 Mist, 4 Spiky, 1 Grass.

**L2. Rahul Reddy: 5º no NAIC 2026 (jun/2026).**
- 2º em Indianápolis com outra lista (https://limitlesstcg.com/decks/list/28252).
- Igual em estrutura, com 2 Eri, Bianca's Devotion, Lisia's Appeal, Hand Trimmer e Community Center no lugar de Lumiose City e Special Red Card. Mantém 13 Energias.

**L3. Lista "Baltimore/Recife".**
- Usada em 77º em Baltimore (Rahul Reddy), 19º em Frankfurt e 44º em Recife (set–out/2026) (https://limitlesstcg.com/decks/list/29063).
- 3 Hilda, 2 Xerosic, 2 Eri, Bianca's Devotion, Handheld Fan e Prism Tower. Mantém 13 Energias.

**L4. Ryan Rumble: 24º em Louisville (10/out/2026).**
- Mesma lista: 93º e 197º em Gdańsk (https://limitlesstcg.com/decks/list/30172).
- 3 Eri, 3 Hilda e Air Balloon no lugar da Handheld Fan.

**L5. Miloslav Posledni: 4º em Gdańsk (31/out/2026), melhor resultado recente** (https://limitlesstcg.com/decks/list/31082).
- **Pokémon (10):** 4 Kangaskhan ex, 3 Dwebble, 3 Crustle.
- **Apoiadores:** 3 Lillie's, **3 Crispin**, 2 Eri, 2 Hilda, 1 Xerosic, 1 Center Lady.
- **Itens e Ferramentas:** **2 Poffin**, sem Handheld Fan.
- **Estádios:** Lumiose, Festival Grounds, Prism Tower.
- **Energias (15):** 4 Mist, 4 Growing Grass, **só 2 Spiky** e **5 Energias Básicas de tipos diferentes** (Psíquico, Escuridão, Luta, Fogo, Grama).

**L6. Lista antiga: Elmar Tresp, 2º em Praga (abr/2026)** (https://pokemon.cardsrealm.com/en-us/articles/pokemon-tcg-standard-deck-tech-anti-meta-crustle-praga-regional-runner-up).
- 4 Dwebble, **só 2 Kangaskhan** e 1 Cornerstone Mask Ogerpon ex.
- 2 Colress's Tenacity, Forest of Vitality, 2 Rocky Fighting Energy. **15 Energias.**

### 2b. Formato atual (Delta Reign): torneios online do TCG Live, 7 a 9/nov/2026

As datas vêm das páginas dos torneios. Esses resultados são de torneios online menores e valem menos que um Regional.

**D1. Shackalacka55: 1º de 60 (9-2), OTS PTCGL Arena #3, 7/nov** (https://play.limitlesstcg.com/tournament/6ae9d7610c463890f304a4e0/player/shackalacka55/decklist).
- **Pokémon:** 4 Kangaskhan, 3 Dwebble, 3 Crustle, **1 Azurill**.
- **Apoiadores:** 4 Lillie's, 4 Boss, 4 Petrel, 2 Eri, 2 Hilda, **1 Aarune**, 1 Xerosic, 1 Center Lady.
- **Itens e Ferramentas:** 4 Jumbo, 3 Pokégear, 2 Poffin, **2 Switch**, 1 Ultra Ball, 1 Handheld Fan, 1 Hero's Cape.
- **Estádios:** **2 Team Rocket's Factory, 2 Legendary Trench**.
- **Energias:** 12 (4/4/4).

**D2. StratosFear: 19º de 494 (8-3-1), Championship of Doom TEN, 7/nov** (https://play.limitlesstcg.com/tournament/6a8723725a30714095575300/player/stratosfear/decklist).
- 1 Azurill, **4 Tasty Rice Ball**, 4 Pokégear, 4 Jumbo, 1 Poffin, Handheld Fan, Air Balloon.
- Estádios: Lumiose, Prism, Factory. 2 Eri, 2 Hilda, sem Xerosic. **12 Energias.**

**D3. SzPaw7: 20º de 494 (8-3-1), mesmo evento** (https://play.limitlesstcg.com/tournament/6a8723725a30714095575300/player/szpaw7/decklist).
- 1 Azurill, 3 Hilda, **1 Zinnia's Trust**, 1 Eri, 4 Pokégear, 4 Tasty Rice Ball, **3 Jumbo**, 2 Switch, 1 Poffin, Handheld Fan.
- Estádios: **Battle Cage**, Lumiose, Factory. **12 Energias.**
- **É a lista mais parecida com a do jogador.**

**D4. Florian10: 4º de 105 (7-2), SEASAC #24, 8/nov** (https://play.limitlesstcg.com/tournament/6aeeb490c931f53978d954e2/player/florian10/decklist).
- **3 Kangaskhan, 2 Azurill**, **4 Hilda**, 3 Lillie's, 4 Tasty Rice Ball, 4 Jumbo, 2 Poffin.
- Estádios: Prism, Lumiose, Festival. **12 Energias.**

**D5. ThatsPeak04: 23º de 494** (https://play.limitlesstcg.com/tournament/6a8723725a30714095575300/player/thatspeak04/decklist).
- Cópia da L5: 3 Crispin, 15 Energias com as 5 Básicas variadas.

**D6. zuko21: 6º de 76, 11/nov** (https://play.limitlesstcg.com/tournament/6af46ae1dcbca32da6c4e365/player/zuko21/decklist).
- **1 Cornerstone Mask Ogerpon ex**, 2 Crispin, 1 Zinnia's Trust, Bianca's Devotion. 15 Energias, com 2 de Luta.

**D7. g1u: 8º de 83, 9/nov** (https://play.limitlesstcg.com/tournament/6af1bac4c931f53978d9719d/player/g1u/decklist).
- Quase igual à lista do jogador: 1 Azurill, 4 Tasty Rice Ball, 4 Pokégear, 4 Jumbo, 1 Poffin, Handheld Fan, Festival Grounds, Factory, Lumiose. 12 Energias.

### 2c. Médias de 74 listas no 30C (https://limitlesstcg.com/decks/341/cards)
| Carta | Média | Carta | Média |
|---|---|---|---|
| Mega Kangaskhan ex | 3,95 | Ultra Ball | 0,99 |
| Dwebble | 3,00 | Pokémon Center Lady | 0,96 |
| Crustle | 2,97 | Lumiose City | 0,96 |
| Boss's Orders | 4,00 | Team Rocket's Factory | 0,93 |
| Jumbo Ice Cream | 4,00 | Bianca's Devotion | 0,74 |
| Lillie's Determination | 3,97 | Prism Tower | 0,54 |
| Team Rocket's Petrel | 3,96 | Handheld Fan | 0,51 |
| Pokégear 3.0 | 2,97 | Festival Grounds | 0,42 |
| Hilda | 2,88 | Air Balloon | 0,39 |
| Eri | 2,24 | Special Red Card | 0,16 |
| Buddy-Buddy Poffin | 1,89 | Mist Energy | 4,00 |
| Xerosic's Machinations | 1,23 | Growing Grass Energy | 4,00 |
| Switch | 1,00 | Spiky Energy | 3,95 |
| Hero's Cape | 1,00 | Grass Energy | 0,91 |

Total de Energias ≈ 13,0. O Dittobase, com 701 listas, mostra a mesma base de 10 Pokémon e 12–13 Energias (https://www.dittobase.com/tcg/decks/meta/30c/crustle-dri).

### 2d. Diferenças de contagem e o motivo de cada uma

Nenhuma fonte explica a maioria das contagens. Onde não há fonte, marquei [inferência].

**Pokémon**

| Escolha | O que as listas fazem | Motivo |
|---|---|---|
| **Linha 4 / 3-3** | Padrão quase universal, 10 Pokémon | A lista de Praga, com só 2 Kangaskhan, perdeu espaço quando o deck passou a usar o Kangaskhan como motor (PokéBeach, trecho público) |
| **Azurill (0–2)** | Novidade do DLR em 5 das 7 listas online. É Básico de 30 HP, recuo 0, ataque de custo 0 que busca uma Energia e liga a um Pokémon do Banco (https://limitlesstcg.com/cards/DLR/80) | [inferência] Abridor descartável: ataca de graça no T1, liga Energia no Crustle ou Dwebble do Banco e conta como Básico extra contra mulligan. Custo: é 1 prize fácil |
| **3 Kangaskhan + 2 Azurill** (Florian10) | Uma lista só | Sem explicação |

**Apoiadores**

| Escolha | O que as listas fazem | Motivo |
|---|---|---|
| **Lillie's Determination (3–4)** | Quase sempre 4 | Compra 6, ou **8 se você ainda tem 6 prizes** (Cards Realm) |
| **Hilda (2–4)** | Normalmente 2–3 | Busca 1 Pokémon de Evolução (Crustle) e 1 Energia. [inferência] Quem corta Pokégear ou Poffin sobe a Hilda |
| **Eri (1–3)** | Os Mundiais usaram 3 | [inferência] Tira Itens da mão do oponente: Crushing Hammer, Poké Pad, Tera Orb, Rare Candy |
| **Xerosic (0–2)** | Varia | [inferência] Disrupção de mão |
| **Pokémon Center Lady (0–1)** | Varia | Cura 60 e remove condições especiais (Cards Realm) |
| **Aarune** (DLR) | Só a lista campeã online usava | Busca até 3 Apoiadores ou Estádios (https://limitlesstcg.com/cards/DLR/89). [inferência] Monta Boss + Lillie's + Estádio de uma vez |
| **Crispin + 5 Básicas variadas** (L5, D5, D6) | Algumas listas | O Crispin busca 2 Energias Básicas de **tipos diferentes**, uma para a mão e outra ligada (https://limitlesstcg.com/cards/SCR/133). Por isso essas listas têm Básicas de vários tipos. [inferência] Acelera o terceiro anexo para o Superb Scissors e para a Jumbo. Custo: menos Spiky (2) e mais Energias (15) |
| **Zinnia's Trust vs Special Red Card** | Só a L1 (Mundial) usa SRC, média 0,16. A Zinnia aparece em D3 e D6 | Nenhuma fonte compara as duas. [inferência] A SRC só funciona com o oponente a 3 prizes ou menos, então é carta de virada no fim. A Zinnia troca o Ativo e move uma Energia, ou seja, faz o "Run Errand, depois troca" sem gastar o Switch. A partida #7 do jogador confirma esse uso (`relatorios/2026-11-11-7.md`) |

**Itens, Ferramentas e Estádios**

| Escolha | O que as listas fazem | Motivo |
|---|---|---|
| **Jumbo Ice Cream (4)** | 100% das listas | Ver seção 1. O Crustle atacante tem exatamente as 3 Energias que a Jumbo exige |
| **Tasty Rice Ball (0–4)** | Novidade do DLR, 4 cópias em várias listas online | Cura 30 do Ativo, +30 por outra Rice Ball no descarte, sem exigir Energia (https://limitlesstcg.com/cards/DLR/101). [inferência] Fica mais forte a cada uso e funciona no Dwebble ou no Kangaskhan sem Energias |
| **Legendary Trench** (DLR) | Só a lista campeã online usava, em 2 cópias | Dobra toda cura, dos dois jogadores (https://limitlesstcg.com/cards/DLR/98). [inferência] Jumbo vira 160 e Center Lady vira 120. Também dobra a cura do oponente, como o Shining Feathers do Ho-Oh ex e o Wally's Compassion |
| **Buddy-Buddy Poffin (1–2)** | 2 nas listas de Regional, 1 em várias online | [inferência] Busca Dwebble e Azurill. Não pega o Kangaskhan, que tem 300 HP |
| **Lumiose City (≈1)** | Média 0,96 | Põe um Básico do deck no Banco, mas encerra o turno, e o oponente também pode usar (https://limitlesstcg.com/cards/POR/77). [inferência] Recuperação de mão ruim. Não use quando ainda há algo a fazer no turno |
| **Handheld Fan (0–1)** | Média 0,51. Alternativa: Air Balloon (0,39) | Move uma Energia do atacante para o Banco dele quando o portador, no Ativo, leva dano (https://limitlesstcg.com/cards/TWM/150). Contra ex, o Crustle **não leva dano**, então a Fan não ativa nele. [inferência] Serve no Kangaskhan Ativo ou contra atacantes não-ex. Ligada no Banco, não faz nada (`relatorios/2026-11-11-7.md`) |
| **Festival Grounds (0–1)** | Média 0,42 | Pokémon com Energia ficam imunes a condições especiais (https://limitlesstcg.com/cards/PRE/108). [inferência] Protege contra o Sleep do Mega Froslass, a confusão do Munkidori e Shadow Bind. Também ativa o Festival Lead do oponente (Dipplin, Seaking) |
| **Prism Tower / Battle Cage** | Varia | Prism: descarta 2 para comprar 1. Battle Cage: impede contadores no Banco vindos de ataques e habilidades do oponente (https://limitlesstcg.com/cards/PFL/85). [inferência] Battle Cage é um Estádio anti-Dragapult e anti-Dusknoir para o Banco |

**Energias**

| Escolha | O que as listas fazem | Motivo |
|---|---|---|
| **Total** | 12 nas listas online de DLR, 13 no 30C, 15 nas listas com Crispin | **Correção para `relatorios/2026-11-11-7.md`:** as listas de torneio usam 12–15 Energias, não 14–17 |

---

## 3. Plano de jogo por fase

**Fonte direta:**
- A mão ideal tem Dwebble e Mega Kangaskhan ex. Switch ou Petrel (que busca o Switch) permitem pôr o Kangaskhan no Ativo, usar o Run Errand e trocá-lo sem pagar recuo (Deltia's).
- O plano do PokéBeach: abrir com Kangaskhan e montar o Crustle no Banco (https://www.pokebeach.com/?p=322309).

O restante desta seção é **[inferência]** a partir do texto das cartas e das listas. Não achei guia de jogador com sequências por turno.

### Abertura
| Situação | O que fazer |
|---|---|
| **Indo em 2º** | Dwebble no Ativo pode usar **Ascension** [C] no T1. Ela busca o Crustle e evolui na hora (https://limitlesstcg.com/cards/DRI/11). É o jeito mais rápido de ter o muro, desde que você tenha uma Energia para ligar |
| **Indo em 1º** | Não há ataque no T1. Prefira Kangaskhan (ou Azurill) no Ativo. Com Kangaskhan: Run Errand, depois Básicos no Banco (Poffin para Dwebble e Azurill) e Energia no Dwebble. Ascension ou Hilda no T2 |
| **Prioridade de busca** | 1) Dwebble no Banco. 2) Energia para a Ascension ou o Crustle. 3) Run Errand todo turno com Kangaskhan no Ativo. Petrel busca Switch, Poffin, Pokégear ou Jumbo conforme a falta |
| **Contra trava de Itens** (Budew, Itchy Pollen) | Jogue os Itens no turno em que puder, antes da trava (`relatorios/2026-11-11-7.md`) |

### Meio de jogo: Crustle ou Kangaskhan atacando?
| Oponente | Atacante |
|---|---|
| **Ex no Ativo** | Crustle no Ativo |
| **Só não-ex sem bônus contra Crustle** | Kangaskhan com Hero's Cape pode atacar. Fonte: Kangaskhan de 400 HP contra decks de 1 prize (TCGplayer de novembro, sobre o Basic Box) |
| **Oponente fraco a Grama** (N's Zoroark ex, Cynthia's Garchomp ex) | Superb Scissors dobra o dano (Deltia's cita o Garchomp; Zoroark ex: https://limitlesstcg.com/cards/ASC/137) |

### Proteger o Banco
- Mist Energy no Kangaskhan e no Crustle do Banco contra o Phantom Dive.
- Battle Cage, se a lista tiver.
- Contra snipe (Fezandipiti ex Cruel Arrow 100, Hop's Zacian Insta-Strike 30, Kyurem Trifrost 110x3, Zeraora 210 em ex do Banco):
  - mantenha poucos Kangaskhan em jogo;
  - não deixe no Banco Kangaskhan ferido;
  - Growing Grass no Dwebble ou Crustle em formação.

### Fechar o jogo
- Boss's Orders no Pokémon de 2 prizes mais exposto, ou no motor do oponente (Drakloak, Thwackey).
- Para os últimos prizes, Kangaskhan com Rapid-Fire Combo (200+) quando o Crustle não chega a tempo.
- Em jogos longos, conte o tempo: o deck empata muito (ver seção 1).

---

## 4. Matchups

**Dados**
- **Presencial (30C, antes do DLR):** soma de 8 eventos (Mundial, Baltimore, Frankfurt, Recife, Louisville, Nice, Puebla e Gdańsk, de ago a out/2026). Win% da Labs = (V + E/3) / partidas:
  - https://labs.limitlesstcg.com/0071/decks/crustle-dri/matchups
  - https://labs.limitlesstcg.com/0072/decks/crustle-dri/matchups
  - https://labs.limitlesstcg.com/0074/decks/crustle-dri/matchups
  - https://labs.limitlesstcg.com/0075/decks/crustle-dri/matchups
  - https://labs.limitlesstcg.com/0076/decks/crustle-dri/matchups
  - https://labs.limitlesstcg.com/0077/decks/crustle-dri/matchups
  - https://labs.limitlesstcg.com/0078/decks/crustle-dri/matchups
  - https://labs.limitlesstcg.com/0079/decks/crustle-dri/matchups
- **Online no DLR (atual):** https://play.limitlesstcg.com/decks/crustle-dri/matchups?format=standard&rotation=2026&set=DLR. O total é 219-190-10 (52,3%). As amostras são pequenas.
- **Online no POR (formato anterior):** https://play.limitlesstcg.com/decks/crustle-dri/matchups?format=standard&rotation=2026&set=POR.

**Meta atual: top 5**
- **Presencial** (https://limitlesstcg.com/decks, último mês, 30C): Dragapult ex 36,5%, Basic Box 8,9%, Slowking 7,6%, N's Zoroark 7,3%, Alakazam 6,4%. O Crustle está em 10º, com 2,7%.
- **Online no DLR** (https://play.limitlesstcg.com/decks?format=standard&rotation=2026&set=DLR): Mega Rayquaza 10,7%, Dragapult 7,8%, Basic Box 5,8%, Slowking 5,0%, Ogerpon/Meganium/Hydrapple 3,8%. O Crustle está em 14º, com 2,4% e 52,3% de vitória.

| Oponente | Presencial 30C (V-D-E, n, win%) | Online DLR (V-D-E, n) | Leitura |
|---|---|---|---|
| Dragapult ex (com Crushing Hammer) | 486-191-130, n=807, **65,6%** | 22-9, 71% | Favorável |
| Basic Box | 143-93-38, n=274, 56,8% | 19-6, 76% | Favorável |
| N's Zoroark | 164-64-53, n=281, **64,7%** | 11-6 | Favorável |
| Alakazam / Dudunsparce | 120-54-25, n=199, **64,5%** | 13-6 | Favorável |
| Alakazam / Dusknoir | 47-16-9, n=72, 69,4% | 7-2 | Favorável |
| Dragapult / Blaziken | 104-49-31, n=184, 62,1% | 3-7 | Favorável no presencial, ruim online (n=10) |
| Dragapult / Dusknoir | 88-84-52, n=224, **47,0%** | 1-2 | Equilibrado ou levemente desfavorável |
| Slowking | 51-144-27, n=222, **27,0%** | 15-10 | Desfavorável no presencial. Online positivo, mas com n pequeno |
| Mega Excadrill ex | 24-114-17, n=155, **19,1%** | 4-15 | Muito desfavorável |
| Festival Lead | 25-103-17, n=145, **21,1%** | 2-3 | Muito desfavorável |
| Rocket's Honchkrow | 11-60-8, n=79, **17,3%** | 2-7 | Muito desfavorável |
| Lopunny / Dudunsparce | 5-52-12, n=69, **13,0%** | 2-8 | Muito desfavorável |
| Lucario / Hariyama | 13-43-9, n=65, 24,6% | 2-2 | Desfavorável |
| Ogerpon / Meganium / Hydrapple | 47-47-30, n=124, 46,0% | 8-9 | Equilibrado |
| Dhelmise (Hide 'n Sneak) | 59-61-27, n=147, 46,3% | 6-6 | Equilibrado |
| **Mega Rayquaza ex** (novo no DLR) | — | **16-33, n=49 (32,7%)** | **Desfavorável. É o deck mais jogado online** |
| Talonflame / Dusknoir (novo no DLR) | — | 3-6, n=9 | Provavelmente desfavorável (amostra pequena) |
| Flareon / Noctowl | 1-0 (Puebla) | — no DLR. POR: 21-3 (87,5%) | Favorável |
| Iron Thorns ex | 1-1 (Louisville) | 3-0 | Provavelmente favorável (amostra pequena) |
| Hop's Zacian | 1-0-2 em 3 eventos | — no DLR. POR: 1-7 | Indefinido, possivelmente desfavorável |
| Espelho (Crustle) | 56-56-22, n=134 | **2-2-8**, n=12 | Coin flip com muito empate |
| Kangaskhan / Bouffalant | 7-2-6, n=15 | 1-0 | Levemente favorável (amostra pequena) |

### Por matchup: o que passa pelo Crustle e qual o plano

**Dragapult ex (o deck nº 1)**
- **Lista típica de DLR:** Dragapult ex, Drakloak, 2 Munkidori, 2 Budew, 4 Crushing Hammer, 2 Risky Ruins, Dudunsparce, Unfair Stamp (https://play.limitlesstcg.com/tournament/6aee88aae99f3235a75e2a4e/player/leafy_fufu/decklist). A TCGplayer descreve o deck com Budew, Crushing Hammer, Munkidori e Risky Ruins (https://www.tcgplayer.com/content/article/The-Best-Pok%C3%A9mon-TCG-Decks-Right-Now-November-2026/df18897b-3902-41b9-9eff-3b7fefd93820/).
- **O que passa pelo Crustle:**
  - Drakloak, que é não-ex: Dragon Headbutt causa 70;
  - os 6 contadores do Phantom Dive no Banco, sem Mist;
  - Munkidori (Adrena-Brain, habilidade);
  - Budew (trava de Item);
  - Crushing Hammer (remove Energia);
  - Risky Ruins (2 contadores em cada Básico não-[D] que você põe no Banco: https://limitlesstcg.com/cards/MEG/127).
- **Plano [inferência]:**
  - Mist nos Pokémon do Banco;
  - Jumbo e Rice Ball antes do Budew;
  - Boss nesta ordem: Drakloak, depois Munkidori, depois Dragapult ex com Energias.
  - Um artigo de outubro dizia que o Crustle é um dos poucos decks realmente favoritos contra o Dragapult (resumo de busca da TCGplayer, versão de outubro). Os números confirmam: 65–71%.

**Dragapult / Dusknoir**
- Cursed Blast (13 contadores) e o Dusclops (5) passam pelo Crustle, porque são habilidades.
- Crustle com 150 HP + 20 de uma Growing Grass = 170 HP: resiste a um Cursed Blast sozinho. Mas Cursed Blast + Phantom Dive ou + Dusclops derrubam.
- Uma análise automática (sem autor) sugere que Dusknoir e Boss no Dwebble são o caminho do oponente (https://tcgcontender.com/matchups/pokemon/standard/Crustle-vs-Dragapult%20Dusknoir). Baixa confiança.
- **Plano [inferência]:**
  - Growing Grass e Hero's Cape cedo no Crustle;
  - Boss no Duskull ou Dusclops antes que evoluam;
  - Battle Cage não bloqueia o Cursed Blast no Ativo, só no Banco.

**Flareon ex / Noctowl**
- Flareon ex, Sylveon ex, Leafeon ex e Ogerpon ex são todos ex: o Crustle bloqueia.
- O que passa: Noctowl (Speed Wing 60) e Fan Rotom (70).
- Lista: https://play.limitlesstcg.com/tournament/6aad840ff127b1b52c27c2fb/player/franktheonly03/decklist.
- **Risco:** Paldean Tauros (Fogo, não-ex) causa 90 + 90 contra Stage 1, e o Crustle tem fraqueza a Fogo x2 (texto em `cartas/Paldean Tauros.md`; não conferi no Limitless). A versão de outubro da TCGplayer dizia que o Tauros é quase impossível de vencer quando o oponente dedica uma resposta ao Crustle (resumo de busca).
- **Plano:** Boss no Noctowl e no Tauros. Mist contra o Burning Charge, que só afeta o próprio atacante.

**Alakazam / Dudunsparce (top 5)**
- O Alakazam é não-ex: Powerful Hand põe 2 contadores por carta na mão do atacante (https://limitlesstcg.com/cards/MEG/56).
- **[inferência]** Por ser efeito de ataque, a Mist Energy bloqueia. Isso explicaria o bom resultado (64–69%).
- A lista DLR usa 3 Battle Cage e Lillie's Clefairy ex (https://play.limitlesstcg.com/tournament/6aec9e16e94eae0f94747d8f/player/pontuzaa/decklist).
- **Plano:** Mist no Crustle Ativo, Eri e Xerosic para reduzir a mão (menos contadores), Boss no Kadabra.

**Hop's Zacian**
- O Zacian ex (230 HP) é ex: o Crustle bloqueia. Mas o Insta-Strike põe 30 no Banco (https://limitlesstcg.com/cards/JTG/111).
- O que passa: **Hop's Snorlax**, não-ex: Dynamic Press 140, +30 da habilidade, +30 do Postwick, +30 da Hop's Choice Band = até 230. Também Hop's Cramorant (https://limitlesstcg.com/cards/JTG/117, https://limitlesstcg.com/cards/JTG/148, https://limitlesstcg.com/cards/JTG/154).
- Lista: https://play.limitlesstcg.com/tournament/6aec9e16e94eae0f94747d8f/player/kimblej53/decklist.
- **Plano:** Boss no Snorlax, que tem recuo 4 e leva 80 de si mesmo. Dados: 1-7 online no POR. Não há dados no DLR.

**Iron Thorns ex**
- O Iron Thorns ex é ex: o Crustle bloqueia.
- **Initialization** desliga habilidades de Pokémon com Rule Box, ou seja, o Run Errand do Kangaskhan (https://limitlesstcg.com/cards/TWM/77). O Crustle não tem Rule Box e continua funcionando.
- A lista usa **4 Crushing Hammer**, Team Rocket's Watchtower (Pokémon [C] sem habilidades, incluindo o Kangaskhan) e Xerosic (https://play.limitlesstcg.com/tournament/6af11320c931f53978d96cfb/player/omeganerd/decklist).
- **Plano:** jogar sem Run Errand e com Hilda e Lillie's. O Crustle não toma dano. Boss puxa o Iron Thorns (recuo 4) para travar. Dados: 3-0 online, 1-1 presencial.

**Talonflame / Dusknoir (novo no DLR)**
- Talonflame ex, Kangaskhan, Latias, Meowth e Fezandipiti são todos ex: o Crustle bloqueia.
- O que passa: Dusknoir e Dusclops (Cursed Blast).
- **Jamming Tower** anula Ferramentas: Hero's Cape e Handheld Fan (https://limitlesstcg.com/cards/ASC/261).
- Usa 2 Special Red Card (https://play.limitlesstcg.com/tournament/6aea3ff8e94eae0f94746915/player/rcuart/decklist).
- Fezandipiti ex (Cruel Arrow 100 em qualquer Pokémon) mira Dwebble e Kangaskhan no Banco.
- **Plano:** Boss nos Duskull e Dusclops. Proteger o Kangaskhan do Banco. Dados: 3-6 online.

**Mega Rayquaza ex (o deck nº 1 online no DLR)**
- Rayquaza, Kangaskhan, Talonflame, Ethan's Ho-Oh ex, Latias e Meowth são todos ex. A lista também tem **1 Iron Thorns ex**, Unfair Stamp, Special Red Card e 15 Energias de Fogo e Raio (https://play.limitlesstcg.com/tournament/6a8723725a30714095575300/player/azulgg/decklist).
- Storm Emerald causa 50 por Energia [R] e [L] em todos os Pokémon do oponente (https://limitlesstcg.com/cards/DLR/84).
- **Correção (2026-11-12):** o Crustle **não** bloqueia tudo. Enquanto o **Legendary Pyroduct** (Estádio de duas metades do DLR) está em jogo, os Pokémon de Evolução não têm Habilidade, e o Crustle perde o Mysterious Rock Inn. Ver `conhecimento/meta/mega-rayquaza.md` e `cartas/Legendary Pyroduct.md`. Isso já apareceu na partida #4 do jogador (vs Iron Thorns): depois do Pyroduct, o Volt Cyclone bateu 140 e 160 no Crustle. Contramedida: ter um Estádio para substituir o Pyroduct (Festival Grounds, Lumiose City, Team Rocket's Factory). O registro é ruim: 16-33.
- **[inferência, sem fonte]** O caminho do oponente seria:
  - Boss no Kangaskhan ex (3 prizes) e nocaute com Storm Emerald (6+ Energias = 300+);
  - Iron Thorns desliga o Run Errand;
  - Unfair Stamp e SRC cortam a mão.
- **Plano provável:**
  - usar o mínimo de Kangaskhan em jogo, com no máximo 1 no Banco;
  - Hero's Cape no Kangaskhan exposto;
  - Eri contra Energy Switch, Ultra Ball e Unfair Stamp;
  - Boss no Ho-Oh ex e no Iron Thorns para travar o Ativo.
- Vale coletar partidas próprias contra ele.

**Espelho (Mega Kangaskhan / Crustle)**
- 56-56-22 no presencial. 2-2-**8** empates no online: o espelho é longo e frequentemente estoura o tempo.
- O Crustle (não-ex) fere o Crustle. O Kangaskhan ex não fere o Crustle do outro.
- **Plano [inferência]:**
  - Spiky Energy e Growing Grass fazem diferença;
  - Boss no Kangaskhan ferido do oponente com o seu Crustle (Superb Scissors 120 contra 300 HP, mais Spiky);
  - jogue rápido para não empatar.

**Decks de 1 prize que destroem o deck**
- **Festival Lead:** Dipplin ataca duas vezes com Festival Grounds (https://limitlesstcg.com/cards/TWM/18).
- **Rocket's Honchkrow:** 60 por Apoiador Team Rocket descartado (https://limitlesstcg.com/cards/ASC/127).
- **Slowking:** Seek Inspiration copia ataques não-ex, como o Trifrost do Kyurem, 110 em 3 Pokémon (https://limitlesstcg.com/cards/SCR/58, https://limitlesstcg.com/cards/SFA/47). O Slowking venceu Gdańsk (TCGplayer de novembro).
- **Lopunny / Dudunsparce:** o Spiky Hopper do Mega Lopunny ex ignora efeitos no Ativo e, por isso, **ignora o Mysterious Rock Inn** (Cards Realm, https://limitlesstcg.com/cards/PFL/84). O Destructive Drill do Dudunsparce ex tem o mesmo texto (https://limitlesstcg.com/cards/JTG/121).
- **Mega Excadrill:**
  - uma lista de DLR traz Metagross não-ex, que com Metallic Hammer causa até 300 (https://play.limitlesstcg.com/tournament/6af06b63c931f53978d9656c/player/dylanthompson/decklist, https://limitlesstcg.com/cards/CRI/61);
  - o Undermine descarta 2 do seu deck mesmo sem causar dano. Essa leitura de efeito de moinho é **[inferência]** (https://limitlesstcg.com/cards/PBL/65);
  - o guia de Excadrill do Mythras diz que ele vence o Crustle três vezes em quatro (resumo: https://gamertagmythras.com/blog/pokemon-tcg/pokemon-tcg-dragapult-ex-deck-guide).
- **Bouffalant:** um artigo do PokéBeach (agosto/2026) diz que o Bouffalant ajuda muito contra Slowking, Festival Lead e Hide 'n Sneak, e que o Mega Excadrill é o deck sem resposta. Só li o trecho de busca, porque a página está bloqueada (https://www.pokebeach.com/2026/08/crustle-breaks-the-format-with-this-one-simple-trick).

---

## 5. Erros comuns

Nenhuma fonte encontrada tem uma lista de "erros comuns". Juntei o que as fontes alertam e marquei o resto como inferência.

1. **Achar que o Crustle é imune a tudo.**
   - Ele não bloqueia efeitos (Cards Realm).
   - Também não bloqueia ataques que ignoram efeitos no Ativo, como o Spiky Hopper (Cards Realm), nem contadores por habilidade.
   - Leve Mist Energy e respeite Dusknoir e Munkidori.
2. **Jumbo Ice Cream em Pokémon com menos de 3 Energias.** Ela não funciona (Deltia's).
3. **[inferência] Expor o Kangaskhan ex.** São 3 prizes por nocaute. Evite deixá-lo ferido no Banco ou no Ativo contra quem pode nocauteá-lo.
4. **Segurar Itens contra Budew** (`relatorios/2026-11-11-7.md`).
5. **Gastar Ultra Ball ou Lumiose sem alvo** (`relatorios/2026-11-11-7.md`). [inferência] Lumiose encerra o turno: use só quando não houver mais nada a fazer.
6. **[inferência] Handheld Fan no Crustle contra ex.** Ela só ativa se o portador levar dano. Quando o oponente é ex, a Fan vai melhor no Kangaskhan.
7. **[inferência] Esquecer que Festival Grounds e Legendary Trench ajudam os dois lados.** Festival Grounds ativa o Festival Lead do oponente. A Legendary Trench dobra a cura dele.
8. **[inferência] Jogar devagar.** As taxas de empate são altas, em especial no espelho.

---

## 6. Pontos em que os jogadores discordam

| Tema | Lado A | Lado B |
|---|---|---|
| Quantos Kangaskhan ex | 2, com Cornerstone Ogerpon ex (Praga, abr/2026: Cards Realm, Deltia's) | 4, o padrão depois de mai/2026 (PokéBeach "Stonewalled"; todas as listas do Mundial) |
| Energias | 12–13 com 4 Spiky (Mundial, maioria online) | 15 com Crispin e 5 Básicas variadas, só 2 Spiky (4º em Gdańsk; D5, D6) |
| Cura no DLR | 4 Jumbo + 4 Tasty Rice Ball (D2, D3, D4, D7) | 4 Jumbo + Center Lady + 2 Legendary Trench (D1, a lista campeã online) |
| Abridor no DLR | Azurill 1–2 (D1, D2, D3, D4, D7) | Sem Azurill (D5, D6) |
| Troca de Ativo | 2 Switch e/ou Zinnia's Trust (D1, D3, D6) | 1 Switch + Air Balloon (L4, D2) |
| Fechamento | Special Red Card (L1, Mundial) | Ninguém mais no DLR. Nenhuma fonte explica a troca |
| Estádio | Lumiose + Festival Grounds | Prism Tower, Battle Cage, Team Rocket's Factory ou Legendary Trench |
| Hero's Cape | No Crustle, para 250 HP (Cards Realm) | No Kangaskhan, para atacar com 400 HP contra 1 prize (TCGplayer de novembro, sobre o Basic Box) |
| Bouffalant | Tech importante contra decks de 1 prize (PokéBeach, trecho) | Quase ninguém usa (média 0,08) |
| Força do deck | Um dos poucos favoritos contra o Dragapult. Os dados de Mundial e Regionais confirmam | O mesmo artigo de outubro o chama de frágil, com matchups ruins e poucas respostas (resumo de busca da TCGplayer). Os números contra Slowking, Excadrill, Festival Lead, Honchkrow e Lopunny confirmam |

---

## Lacunas: o que não encontrei
- Guia de jogador com sequência turno a turno, decisão de mulligan ou como escolher entre ir em 1º ou 2º.
- Vídeo com transcrição acessível.
- Trainer Hill.
- Discussão no Reddit.
- Estatística de matchup presencial já no DLR: o primeiro grande evento com DLR legal é o LAIC em São Paulo (TCGplayer de novembro).
- Explicação de jogador para o resultado ruim contra o Mega Rayquaza.
- Artigos completos do PokéBeach (paywall).
