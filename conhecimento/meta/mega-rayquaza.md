# Mega Rayquaza ex: master guide

Pesquisa de 2026-11-12. Standard com DLR (TCG Live). Arquétipo nº 1 em uso online no DLR. Slug no Limitless: `mega-rayquaza-ex`.

**Números (online, DLR):** 10,54% de uso (424 jogadores), 900-925-11, 49,0% (https://play.limitlesstcg.com/decks?format=standard&rotation=2026&set=DLR). É o deck mais jogado, mas converte na média: muita gente joga, poucos chegam ao topo.

**Contra o Crustle:** o Rayquaza vence **33-16 (67,3%)**, n=49 (https://play.limitlesstcg.com/decks/mega-rayquaza-ex/matchups?format=standard&rotation=2026&set=DLR). O motivo está na seção 8.

---

## 1. Listas de referência

**R1. AzulGG: 1º de 494 (14-3), Championship of Doom TEN, 7/nov/2026** (https://play.limitlesstcg.com/tournament/6a8723725a30714095575300/player/azulgg/decklist)
- **Pokémon (16):** 4 Mega Kangaskhan ex, 2 Mega Rayquaza ex, 2 Talonflame ex, 2 Ethan's Ho-Oh ex, 2 Latias ex, 2 Meowth ex, 1 Iron Thorns ex, 1 Fezandipiti ex.
- **Apoiadores:** 4 Cyrano, 2 Crispin, 2 Lillie's Determination, 2 Judge, 2 Boss's Orders.
- **Itens:** 4 Ultra Ball, 4 Energy Switch, 2 Switch, 1 Blowtorch, 1 Unfair Stamp (ACE SPEC), 1 Special Red Card.
- **Estádio:** 2 Legendary Pyroduct (esquerda) + 2 Legendary Pyroduct (direita).
- **Energias (15):** 10 Fogo, 5 Raio.

**R2. Lista de guia, baseada em City League japonesa** (Joseph Anderson, 6/nov: https://www.josephwriteranderson.com/blog/mega-rayquaza-ex-deck-list-and-guide)
- 2 Rayquaza, **3** Kangaskhan, 2 Latias, 2 Ho-Oh, 2 Talonflame, **1 Bloodmoon Ursaluna ex**, 1 Fezandipiti, 1 Meowth.
- 3 Cyrano, 2 Crispin, **2 Adventure Lantern**, 4 Pyroduct, 4 Energy Switch, 4 Ultra Ball, 2 Switch, **3 Boss**, 3 Lillie's, 2 Judge, **Hero's Cape**, Special Red Card. 10 Fogo + 5 Raio.

**Outros resultados do DLR** (https://play.limitlesstcg.com/decks/mega-rayquaza-ex?format=standard&rotation=2026&set=DLR): 1º de 123 (CrownOfSpain #13), 2º de 236 (Moujii's Dojo), 5º, 8º e 17º no CoD TEN, 1º de 78, 1º de 60.

**O que é fixo e o que varia**
| Fixo | Varia |
|---|---|
| 2 Rayquaza, 2 Talonflame, 2 Ho-Oh, 2 Latias, 3–4 Kangaskhan | Iron Thorns ex (0–1), Bloodmoon Ursaluna ex (0–1), Meowth (1–2) |
| 4 Pyroduct (2 montagens), 4 Energy Switch, 4 Ultra Ball, 3–4 Cyrano | Boss (2–3), Judge (2), ACE SPEC (Unfair Stamp ou Hero's Cape), Blowtorch, Adventure Lantern |
| 15 Energias: 10 Fogo + 5 Raio | — |

## 2. Cartas-chave (resumos em `cartas/`)
- **Mega Rayquaza ex** (DLR 84): Básico, 280 HP, **3 prizes**. A habilidade **Ruler's Roar** liga 1 Energia Básica das 4 do topo quando ele desce ao Banco. **Storm Emerald** [R L C] causa **50 por Energia [R] e [L] em TODOS os seus Pokémon**. Fraqueza a Raio, recuo 2 (https://limitlesstcg.com/cards/DLR/84).
- **Legendary Pyroduct** (DLR 94/95): Estádio Lendário de duas metades. Enquanto está em jogo, **Pokémon de Evolução não têm Habilidades**, e isso vale para os dois jogadores (https://limitlesstcg.com/cards/DLR/95). Todos os Pokémon do Rayquaza são Básicos, e o Talonflame usa a habilidade a partir da mão, então o Estádio só prejudica o oponente.
- **Talonflame ex** (DLR 88): **Excited Dive** o põe no Banco direto da mão, sem Fletchling, se houver um Mega ex em jogo. **Talon Hunt** [CC] causa 150 e busca 2 cartas. Recuo 0 (https://limitlesstcg.com/cards/DLR/88).
- **Ethan's Ho-Oh ex** (DRI 39): **Golden Flame** liga 2 Fogo da mão num Ethan's do Banco (o outro Ho-Oh). **Shining Feathers** [RRRR] causa 160 e cura 50 de todos (https://limitlesstcg.com/cards/DRI/39).
- **Cyrano** (busca 3 ex), **Meowth ex** (busca Apoiador), **Latias ex** (Básicos sem custo de recuo), **Energy Switch**, **Crispin**.

## 3. Motor de compra e busca
- **Busca:** Meowth ex desce e busca **Cyrano**, que traz 3 ex. Ultra Ball pega qualquer peça.
- **Compra:** Mega Kangaskhan ex (Run Errand), Lillie's Determination e Talon Hunt (que busca 2 cartas, não compra).
- **Energia:**
  - Ruler's Roar dá 1 Energia de graça a cada Rayquaza;
  - Golden Flame liga 2 Fogo por turno;
  - Crispin liga 1 e põe outra na mão;
  - mais o anexo manual do turno;
  - Energy Switch redistribui tudo.
- **[inferência]** Com Ho-Oh, o deck põe 3–5 Energias por turno em jogo. Em T3–T4 o Storm Emerald já causa 300+.

## 4. Plano por fase
**Setup (T1–T2)**
- Abre com Kangaskhan no Ativo (Run Errand) ou Latias, que deixa os Básicos sem recuo.
- Banco: Meowth, que busca Cyrano; Cyrano traz Rayquaza, Ho-Oh e Talonflame.
- Rayquaza desce ao Banco para ativar o Ruler's Roar. Ho-Oh no Banco começa a receber Fogo.
- **Por quê:** o dano do Storm Emerald conta Energia no campo inteiro. Cada Energia em qualquer Pokémon vale +50. A prioridade é encher o campo, não o atacante.

**Meio de jogo**
- Energy Switch e Latias (recuo grátis) levam um Rayquaza com R + L + C ao Ativo.
- Com 6 Energias [R/L] em jogo, o Storm Emerald causa 300: nocauteia Kangaskhan (300), outro Rayquaza (280) e quase qualquer ex.
- Talonflame (150 + busca 2) é o atacante de transição, e o Ho-Oh cura o time.
- **Boss** puxa alvos do Banco.

**Fechamento**
- Unfair Stamp depois de um nocaute e Special Red Card com o oponente a 3 prizes ou menos: cortam a mão do oponente.
- Judge (embaralham e compram 4, uso comum) reinicia as duas mãos.
- Boss no Pokémon que fecha a conta de prizes.

## 5. Como ler o oponente nos primeiros turnos
| Sinal | O que indica |
|---|---|
| Mega Kangaskhan ex + Meowth ex/Latias ex abrindo, e **Energias de Fogo e Raio juntas** | Rayquaza (o Basic Box usa Grama, Psíquico e Luta) |
| **Cyrano** | Deck de ex: Rayquaza ou Basic Box |
| **Ethan's Ho-Oh ex** ou **Talonflame ex** saindo da mão sem Fletchling | Rayquaza (o Talonflame também aparece em alguns Basic Box) |
| **Legendary Pyroduct** | Rayquaza, quase com certeza |
| **Iron Thorns ex** | Variante AzulGG: vai desligar o seu Run Errand |

## 6. Atacantes e contas
| Atacante | Ataque | Dano | Observação |
|---|---|---|---|
| Mega Rayquaza ex | Storm Emerald [RLC] | 50 × Energias [R]/[L] em campo | 4 = 200, 5 = 250, 6 = 300 |
| Talonflame ex | Talon Hunt [CC] | 150 | Busca 2. Recuo 0 |
| Ethan's Ho-Oh ex | Shining Feathers [RRRR] | 160 | Cura 50 de todos |
| Mega Kangaskhan ex | Rapid-Fire Combo [CCC] | 200 + 50 por cara | — |
| Latias ex | Eon Blade [PPC] | 200 | Raro aqui, porque o deck não tem Psíquica |
| Fezandipiti ex | Cruel Arrow [CCC] | 100 em qualquer Pokémon | Snipe |

## 7. Mapa de prizes e fraquezas
- **Mapa típico:** tudo é ex. Eles dão 2 prizes (Ho-Oh, Talonflame, Latias, Meowth, Fezandipiti) ou **3** (Rayquaza, Kangaskhan).
- **[inferência]** O Rayquaza toma prizes rápido: dois nocautes em Pokémon de 3 prizes ganham o jogo. Por isso ele perde para decks de 1 prize que trocam bem: N's Zoroark 10-26, Dragapult 52-75, Dragapult Dudunsparce 22-45, Rocket's Honchkrow 7-14 (página de matchups acima).
- **Fraquezas:**
  - Rayquaza e Talonflame são fracos a **Raio**. Ho-Oh é fraco a Água. Kangaskhan, Meowth e Fezandipiti são fracos a Luta.
  - Remoção de Energia derruba o dano, porque o Storm Emerald escala com Energia em campo.
  - Spread e contadores no Banco cheio de ex.
  - O Pyroduct não para atacantes Básicos.
- **Como os bons jogam contra [inferência]:** mantêm o próprio Estádio para substituir o Pyroduct, nocauteiam o Ho-Oh do Banco antes que acelere e trocam 1 prize por 3.

## 8. Contra Mega Kangaskhan ex / Crustle (o deck do usuário)
**Por que o Rayquaza vence (33-16):**
1. **O Pyroduct desliga o Mysterious Rock Inn.**
   - O Crustle é Stage 1, ou seja, Pokémon de Evolução. Com o Pyroduct em jogo, ele **não tem habilidade**, e o Storm Emerald o atinge normalmente.
   - O Crustle tem 150 HP: com Growing Grass, 170–230. Bastam 4–5 Energias [R/L] em campo.
   - Um guia diz que o Pyroduct entra na lista justamente contra o Crustle (https://www.josephwriteranderson.com/blog/mega-rayquaza-ex-deck-list-and-guide).
2. **A habilidade do Crustle só protege o próprio Crustle.** O texto é "dano causado a este Pokémon" (https://limitlesstcg.com/cards/DRI/12). Com Boss no Kangaskhan ex, um Storm Emerald de 300 já nocauteia, e **dois Kangaskhan encerram o jogo**.
3. **Blowtorch** descarta a Hero's Cape, uma Energia Especial (Mist, Spiky, Growing Grass) ou o seu Estádio (https://limitlesstcg.com/cards/PFL/86).
4. **Iron Thorns ex** (variante) desliga o Run Errand, que é habilidade de Pokémon com Rule Box.
5. **Unfair Stamp** e **SRC** cortam a sua mão.

**O que passa pela habilidade do Crustle neste matchup**
| Tipo de ameaça | Neste deck |
|---|---|
| Atacante não-ex | Nenhum. Todos os Pokémon são ex |
| Contadores por habilidade | Não tem |
| Ignorar habilidades | **Pyroduct**, enquanto estiver em jogo |
| Trava de Item | Não tem |
| Remoção de Energia | Não tem. Remove só Energia Especial, com Blowtorch |

**Plano [inferência, a testar]**
- **Guarde sempre um Estádio na mão.**
  - O Pyroduct exige as duas metades na mão (https://cardgamer.com/guides/how-to-use-split-stadium-cards-pokemon/), e as listas só montam 2. Cyrano e Ultra Ball não o buscam.
  - Se você tirar cada Pyroduct no seu turno seguinte com outro Estádio, o oponente terá no máximo **2 turnos** sem o muro.
  - Lembre que ele joga o Pyroduct e ataca no mesmo turno: você não impede o primeiro ataque, só o segundo.
  - Ele tem 1 Blowtorch para descartar o seu Estádio, mas isso não traz o Pyroduct de volta.
  - **Conte as metades descartadas.** Depois de 2 Pyroducts montados e removidos, o Crustle volta a ser muro.
- **Kangaskhan exposto:** no máximo 1 em jogo depois do setup. Volte a ele só para atacar ou comprar. Hero's Cape nele (400 HP) faz o Storm Emerald precisar de 8 Energias.
- **Sua conta de dano:**
  - Superb Scissors (120) nocauteia Meowth (170) em 2 golpes;
  - Kangaskhan (Rapid-Fire 200) nocauteia Meowth de uma vez, e Latias, Fezandipiti e Ho-Oh com 1 cara.
  - **[inferência]** Prefira nocautear o Ho-Oh do Banco (Boss), que é o motor de Energia, e o Rayquaza com muitas Energias.
- **Spiky Energy:** só ativa quando o Crustle leva dano, ou seja, no turno de Pyroduct. Nos outros turnos o dano é prevenido e ela não faz nada.
- **Eri e Xerosic:** tirar Energy Switch, Ultra Ball e Pyroduct da mão atrasa o deck.

## Correções após a partida #10 do jogador (2026-11-16)
Conferidas no log da partida [relatorios/dossie-2026-11-16-10.md] e no texto das cartas.
1. **O Talon Hunt busca as duas metades do Pyroduct.** O Talon Hunt busca 2 cartas quaisquer [cartas/Talonflame ex.md]. Na #10, ele usou o Talon Hunt "para 0" no Crustle no T9 e montou o Pyroduct no T11. **Sinal:** Talonflame atacando um Crustle sem causar dano = Pyroduct no turno seguinte.
2. **Com 2 Adventure Lantern, ele chega a 10 Energias no 4º turno** (500 de Storm Emerald) [log T7]. A Hero's Cape no Kangaskhan (400 HP) não salva. A conta certa é 50 × Energias [R]/[L] em **todo** o campo dele.
3. **Prender o Ativo com Boss não funciona com a Latias em jogo**, porque os Básicos dele ficam sem custo de recuo [cartas/Latias ex.md]. O Talonflame tem recuo 0.
4. **A Handheld Fan é inútil aqui.** Ela move Energia dentro do campo dele, e o Storm Emerald conta todas [log T7].
5. **A Eri não acerta o Pyroduct**, porque ele é Estádio, não Item.
6. **Dados:** o Crustle está 28-51 contra o Rayquaza (35,4%, n=79) online com DLR (https://play.limitlesstcg.com/decks/crustle-dri/matchups?format=standard&rotation=2026&set=DLR, 2026-11-16).
7. **Plano revisto:**
   - nunca deixar o Kangaskhan ao alcance;
   - Dwebble sempre em par no Banco;
   - guardar 1 Estádio na mão contra cada Pyroduct, e não jogá-lo sem efeito;
   - o Petrel livre busca Estádio, não HP;
   - contar as metades descartadas (ele tem 2 montagens).
