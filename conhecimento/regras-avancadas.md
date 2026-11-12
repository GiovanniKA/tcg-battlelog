# Regras avançadas do Pokémon TCG para o analista

Atualizado em 2026-11-12. Formato Standard (marcas H, I e J) com **Delta Reign (DLR)**, jogado no Pokémon TCG Live (PTCGL).

Este arquivo complementa `conhecimento/regras.md` e não o substitui. Lá estão o turno, a preparação, o cálculo básico de dano e as Condições Especiais. Aqui estão as interações finas que decidem se uma jogada estava certa.

O texto é um resumo próprio. Cada ponto traz a URL de onde veio.

**Como ler as marcas**
- **[oficial]**: está no rulebook ou numa resposta do TPCi Rules Team.
- **[inferência]**: conclusão minha a partir do texto da carta e das regras gerais. Não há ruling específico.
- **[sem ruling]**: nenhuma decisão oficial encontrada. Use a inferência com cuidado.
- **[divergência]**: fontes discordam ou a comunidade erra com frequência. A regra correta vem indicada.
- **No Live, vale o que o jogo fez.** O PTCGL aplica as regras sozinho. Se o log mostrar outro resultado num ponto marcado [sem ruling], registre o comportamento do Live e não chame de erro do jogador.

## Fontes

Oficiais:

- **AR**: Advanced Player's Rulebook v3.4, Pokémon Asia, 01/08/2025. https://asia.pokemon-card.com/hk-en/wp-content/uploads/sites/6/2025/10/EN_advanced_manual-2025.pdf
- **WR**: Rulebook web 2026, edição *Mega Evolution—Delta Reign*. O site da Pokémon bloqueia download automático, então foi lida a cópia em https://media.pocketmonsters.net/pdf/TCG/dlr_rulebook_en.pdf (original: https://www.pokemon.com/static-assets/content-assets/cms2/pdf/trading-card-game/rulebook/dlr_rulebook_en.pdf).
- **PP**: Professor Program, atualização de regras de 20/02/2026. https://professorprogram.pokemon.com/news/11473085

Semioficial:

- **CP**: Pokémon TCG Rulings Compendium. É uma compilação feita por fãs das respostas do TPCi Rules Team, com a data de cada uma. Cada ponto abaixo cita a página da categoria. Índice: https://compendium.pokegym.net/ruling

Textos de carta:

- Limitless, páginas das cartas, consultadas em 2026-11-12. As URLs estão em cada ponto. Os textos batem com os de `cartas/`, salvo onde indicado.

---

## 1. Habilidade, efeito de ataque, dano de ataque e contadores de dano

Quase todo erro de regra nas análises vem de misturar estas quatro coisas.

| O que é | Exemplo no formato | Sofre Fraqueza ou Resistência? | É barrado por "previne dano de ataques"? | É barrado por "previne efeitos de ataques"? |
|---|---|---|---|---|
| **Dano de ataque** (número ao lado do ataque, ou "X de dano a 1 Pokémon do Banco") | Rapid-Fire Combo (200+), Superb Scissors (120), Torrential Pump (120 no Banco) | Sim, só no Ativo | **Sim** | **Não** (dano não é efeito) |
| **Contadores postos por efeito de ataque** | Phantom Dive (6 contadores no Banco) | Não | **Não** | **Sim** |
| **Outros efeitos de ataque** | Condição Especial, "não pode recuar", descarte de Energia, troca forçada | Não | Não | **Sim** |
| **Habilidade** | Cursed Blast (13 contadores), Adrena-Brain (move 3 contadores) | Não | **Não** | **Não** |
| **Treinador ou Energia** | Boss's Orders, Crushing Hammer, Spiky Energy | Não | Não | **Não** |

Fontes da tabela:
- **Dano de bancada e "X de dano a 1 Pokémon" fazem parte do cálculo de dano**, não são efeito. Fraqueza e Resistência não se aplicam no Banco [oficial] (AR, II-B-08). https://asia.pokemon-card.com/hk-en/wp-content/uploads/sites/6/2025/10/EN_advanced_manual-2025.pdf
- **Contadores postos por ataque entram no passo 5 (efeitos)**, não no cálculo de dano. Por isso não sofrem Fraqueza, Resistência nem reduções [oficial] (AR, II-C-07; WR, p. 20). https://media.pocketmonsters.net/pdf/TCG/dlr_rulebook_en.pdf
- **"Previne efeitos de ataques" pula o passo 5 inteiro.** Isso inclui contadores, Condições, descarte, "não pode atacar ou recuar" e trocas [oficial] (AR, II-C-17).
- **"Previne dano de ataques" zera o dano no passo 6** (dano final) [oficial] (AR, II-C-16).
- **Habilidades e Treinadores não são ataques**, então nenhuma das duas proteções os alcança [oficial] (AR, I-A-02 e II-C-17; CP, Shell Spikes × Mist Energy, 2026-03-26). https://compendium.pokegym.net/category/6-energy/mist-energy/
- **Mover contadores não é dano nem cura.** O Adrena-Brain não conta como "curar" nem como "causar dano" [oficial] (CP, 2024-06-27, 2025-11-13 e 2026-07-16). https://compendium.pokegym.net/category/4-abilities/adrena-brain/

### Crustle: o que o Mysterious Rock Inn bloqueia
O texto é: previne todo o dano causado **a este Pokémon** por ataques de Pokémon ex do oponente. https://limitlesstcg.com/cards/DRI/12

**Bloqueia:**
- **O dano de qualquer ataque de Pokémon ex do oponente**, incluindo Mega ex e Tera ex, porque os dois são Pokémon ex [oficial] (WR, Apêndices 2 e 7). Exemplos:
  - Os 200 do Phantom Dive (Dragapult ex) no Crustle Ativo.
  - O Rapid-Fire Combo de um Mega Kangaskhan ex do oponente no espelho.
- **Dano no Crustle mesmo quando ele está no Banco.** O texto diz "este Pokémon" e não limita a posição. Exemplo: Torrential Pump, do Wellspring Mask Ogerpon ex, mirando o Crustle no Banco [inferência a partir do texto; AR, II-B-08 diz que o alvo pode ser escolhido, mas não recebe o dano].
- **Dano com Fraqueza.** O Crustle tem Fraqueza a Fogo, mas a prevenção acontece no passo 6, depois da Fraqueza. Um Fogo ex ainda causa 0 [oficial] (AR, I-A-01, ordem do cálculo).
- **Habilidades que dizem "este Pokémon não é afetado por Habilidades do oponente".** O Luminous Wing, do Mega Clefable ex, não atravessa o Crustle, porque o Rock Inn é "um escudo no Crustle" e não um efeito feito ao Clefable [oficial] (CP, 2026-04-16). https://compendium.pokegym.net/category/4-abilities/mysterious-rock-inn/ e https://limitlesstcg.com/cards/POR/31

**Não bloqueia:**
- **Os 6 contadores do Phantom Dive** no Banco, inclusive num Crustle. Contadores não são dano [oficial] (AR, II-C-07; CP, Curse Spreading × Tera, 2023-03-30). https://compendium.pokegym.net/category/4-abilities/tera/
  - A **Mist Energy** no Crustle bloqueia esses contadores. Veja a seção 2.
- **O Cursed Blast, do Dusknoir e do Dusclops.** É Habilidade [oficial] (AR, II-C-07; CP, Cursed Blast). https://compendium.pokegym.net/category/4-abilities/cursed-blast/
- **O Adrena-Brain, do Munkidori.** Move contadores por Habilidade, então não é dano nem ataque [oficial] (CP, Adrena-Brain).
- **Contadores de Veneno e Queimadura no Checkup.** Não vêm de ataque [oficial] (WR, p. 15).
- **Ataques de Pokémon que não são ex.** Dusknoir (Shadow Bind), Paldean Tauros, Munkidori (Mind Bend) e o próprio Crustle do oponente batem normalmente (texto da carta).
- **Ataques cujo dano "não é afetado por efeitos no Ativo do oponente".** O Demolish, do Cornerstone Mask Ogerpon ex, é um ataque de ex que atravessa o Crustle **Ativo** [oficial] (AR, II-B-07 e II-C-16; CP, Demolish × Safeguard, 2025-01-16). https://compendium.pokegym.net/category/3-attacks/demolish/ e https://limitlesstcg.com/cards/TWM/112
  - Isso só vale para o Ativo. Num Crustle no Banco, o Rock Inn continua valendo [inferência a partir do texto "Active"].
  - **[divergência]** No fórum oficial da comunidade há quem chame isso de bug do Live. Não é: o Live está certo. https://community.pokemon.com/en-us/discussion/comment/109635
- **Efeitos de ataque que não são dano**, como Condições Especiais, "não pode recuar" e descarte de Energia [oficial] (AR, II-C-16 e II-C-17).
- **Qualquer coisa quando o Crustle perde a Habilidade.** O Team Rocket's Watchtower **não** desliga o Crustle, porque ele é de Grama e o Estádio só afeta Pokémon [C] [oficial] (texto do Estádio; AR, I-B-04). https://limitlesstcg.com/cards/DRI/180

### Contadores de dano: detalhes que mudam contas
- **Pôr contadores iguais ou maiores que o HP restante nocauteia** [oficial] (AR, II-C-07).
- **Um Pokémon imune a efeitos de ataques pode ser escolhido como alvo de contadores, mas eles não são colocados.** Os que foram para outros Pokémon no mesmo ataque são colocados normalmente [oficial] (AR, II-C-07, exemplo do Cursed Drop × Skeledirge).
  - Na prática, o Dragapult põe os 6 contadores do Phantom Dive em Pokémon sem Mist Energy.
- **O Cursed Blast nocauteia o Dusknoir mesmo se os contadores forem bloqueados** [oficial] (CP, Battle Cage, 2025-12-04; Hide 'n' Sneak, 2026-07-16).

---

## 2. Mist Energy

O texto: enquanto ligada, fornece [C]. Previne todos os efeitos de ataques usados pelos Pokémon do oponente feitos ao Pokémon com ela. Os efeitos que já existiam continuam, e dano não é efeito. https://limitlesstcg.com/cards/TEF/161

**Previne** [oficial, salvo indicação]:
- **Contadores postos por ataque**, inclusive no **Banco**. Exemplo: os do Phantom Dive num Pokémon com Mist (AR, II-C-07 e II-C-17).
- **Contadores atrasados de um ataque anterior**, como os 12 do Shellnado Spin, do Mega Slowbro ex. Ainda são efeito de ataque (CP, 2026-07-16). https://compendium.pokegym.net/category/6-energy/mist-energy/
- **Contadores de "contra-ataque" postos por ataque**, como os 8 do Repulsor Axe, do Iron Boulder ex (CP, 2024-03-21).
- **"Nocauteie o Pokémon"** vindo de ataque. Dois casos:
  - Destined Fight, do Annihilape: o Annihilape cai e o oponente pega o prize, mas o Pokémon com Mist sobrevive (CP, 2026-07-16).
  - Bring Down, do Inteleon: o Pokémon com Mist pode ser escolhido, mas não é nocauteado (CP, 2025-09-25).
- **Bônus de dano futuro posto no Pokémon.** O Pouncing Trap, do Stunfisk, não dá os +100 no turno seguinte (CP, 2026-04-16).
- **Condições Especiais, "não pode recuar" (como o Sob, do Wellspring Ogerpon ex), "não pode atacar" e descarte de Energia por ataque** (AR, II-C-17).
- **Troca forçada por ataque.** O Pokémon com Mist não pode ser mandado ao Banco nem puxado do Banco por efeito de ataque (AR, II-C-04 e II-C-05).
  - Se um ataque troca o Ativo e depois causa dano "ao novo Ativo", e a troca falha, ele não causa dano nenhum. É o caso do Goad 'n' Grab, do Grimmsnarl (CP, 2024-09-12).
- **Mover a própria Mist Energy por ataque.** O Slight Shift, do Elgyem, não consegue (CP, 2026-06-04).

**Não previne:**
- **O dano do ataque, no Ativo ou no Banco** [oficial] (texto da carta; AR, II-B-08).
- **Habilidades.** Cursed Blast, Adrena-Brain e o Shell Spikes, do Turtonator, passam [oficial] (CP, 2026-03-26).
- **Treinadores.** Boss's Orders, Crushing Hammer e Xerosic's Machinations passam [oficial] (AR, II-C-17: só efeitos de ataque).
- **Efeitos de ataque feitos ao jogador, não ao Pokémon.** O Itchy Pollen, do Budew, impede o **jogador** de usar Itens, e a Mist não cobre isso [inferência: a Mist protege "o Pokémon com ela"].
- **Efeitos que já existiam antes de ligar a Mist.** Se o Pokémon já estava Envenenado, continua [oficial] (texto; AR, II-C-17, caso específico).
- **Spiky Energy, Handheld Fan ou qualquer efeito que não seja de ataque, quando o atacante tem Mist** [inferência a partir do ruling do Shell Spikes]. Exemplo: um Pokémon com Mist que ataca um Pokémon com Spiky Energy recebe os 2 contadores.

**Quando a Mist sai, a proteção acaba.** Um Crushing Hammer que descarta a Mist abre o Pokémon para efeitos do próximo ataque [inferência: o efeito só vale "enquanto ligada"].

**Mesmo desligada por um Estádio, a Mist ainda é uma Energia Especial** para fins de contagem [oficial] (CP, Temple of Sinnoh, 2024-09-12).

---

## 3. Outras cartas do deck: quando ativam e o que fazem

### Spiky Energy (JTG)
O texto: fornece [C]. Se o Pokémon com ela estiver **no Ativo** e for **danificado por um ataque** do oponente, mesmo se for nocauteado, põe 2 contadores no Pokémon atacante. https://limitlesstcg.com/cards/JTG/159

- **"Danificado" significa receber 10 de dano ou mais.** Se o dano final for 0, a Spiky não ativa [oficial] (AR, II-E-03).
  - **Spiky no Crustle contra um ex não ativa**, porque o Rock Inn zera o dano.
  - Contadores postos por efeito, como o Phantom Dive, também não ativam a Spiky, porque não são dano [oficial] (AR, II-C-07 e II-E-03).
- **Ativa no passo 6**, depois do dano e de todos os outros efeitos do ataque, e antes da checagem de nocaute [oficial] (AR, I-A-01; II-E-03).
- **Ativa mesmo se o Pokémon com Spiky for nocauteado** (texto).
- **Só ativa no Ativo.** Dano de bancada num Pokémon com Spiky no Banco não ativa [oficial] (texto).
- **Acumula.** Com 2 Spiky Energy, são 4 contadores [oficial] (CP, 2025-03-27). https://compendium.pokegym.net/category/6-energy/spiky-energy/
- **Vale mesmo se os dois Pokémon foram ao Banco durante o ataque.** O que conta é que o dano foi no Ativo [oficial] (CP, Exciting Dance, 2026-06-04).
- **Um atacante no Banco ainda é "o Pokémon atacante".** Exemplo: Dimensional Hand, do Alakazam ex [oficial] (CP, Handheld Fan, 2025-03-27).
- **Os contadores podem nocautear o atacante.** Isso gera nocaute simultâneo. Veja a seção 4.
- **Spiky e Handheld Fan no mesmo Pokémon:** o dono do Pokémon danificado escolhe a ordem [oficial] (AR, II-E-03).

### Handheld Fan (TWM), Ferramenta
O texto: se o Pokémon com ela estiver no Ativo e for danificado por ataque do oponente, mesmo se nocauteado, move 1 Energia do atacante para 1 Pokémon do Banco do oponente (o dono do atacante). https://limitlesstcg.com/cards/TWM/150

- **Mesma condição de "danificado" da Spiky**, ou seja, 10 de dano ou mais no Ativo [oficial] (AR, II-E-03).
- **Ativa depois dos efeitos do ataque.** Por isso:
  - Se o ataque devolve o atacante ao deck, como o Aqua Return, a Fan não move nada (CP, 2024-12-19).
  - Uma Boomerang Energy que volta pelo efeito do ataque já está ligada de novo quando a Fan checa (CP, 2025-03-27).
  - https://compendium.pokegym.net/category/5-trainers/handheld-fan/
- **Se o ataque descartar a Fan antes do dano**, como o Joust, do Klefki, ela não ativa [oficial] (CP, 2025-03-27).
- **Funciona contra atacante no Banco**, como o Alakazam ex [oficial] (CP, 2025-03-27).
- **Se o dono do atacante não tiver Banco, a Energia não se move** [inferência: AR, II-C-10 diz que sem destino válido não se move].
- **Ocupa o único espaço de Ferramenta**, então não convive com o Hero's Cape no mesmo Pokémon [oficial] (AR, I-B-02).

### Hero's Cape (TEF 152), Ferramenta ACE SPEC
O texto: +100 HP. https://limitlesstcg.com/cards/TEF/152

- **É ACE SPEC.** Com ele no deck, não cabe Unfair Stamp nem outro ACE SPEC [oficial] (WR, Apêndice 4).
- **O HP extra só existe em jogo.** Exemplos: Mega Kangaskhan ex com 400 HP, ou Crustle com 250 [oficial] (AR, II-D-15).
- **Se a Ferramenta sair e o dano já passar do novo HP, o Pokémon é nocauteado** na próxima checagem.
  - Fora de um ataque (por um Item, por exemplo), a checagem é imediata [oficial] (AR, I-D: "a qualquer momento em que o HP restante chegar a zero").
  - Durante um ataque, a checagem só acontece no fim. Se o HP voltar antes disso, o Pokémon sobrevive [oficial] (CP, Bravery Charm × Jamming Tower, 2024-09-05). https://compendium.pokegym.net/category/5-trainers/bravery-charm/
- **[sem ruling]** Nenhum ruling específico do Hero's Cape foi encontrado. Os pontos acima vêm das regras gerais e de cartas análogas (Bravery Charm).

### Growing Grass Energy (POR 86)
O texto: fornece [G]. O Pokémon **[G]** com ela ganha +20 HP. https://limitlesstcg.com/cards/POR/86

- **Acumula.** Três delas dão +60 [oficial] (CP, FAQ do Perfect Order, 2026-03-26). https://compendium.pokegym.net/category/6-energy/growing-g-energy/
- **Só dá HP a Pokémon de Grama.**
  - No Crustle, cada uma dá +20. Com o Hero's Cape e 3 Growing, ele chega a 310 HP.
  - No Mega Kangaskhan ex, que é Incolor, fornece [G], mas **não dá HP** [oficial: texto].
- **Se a Energia for descartada** (Crushing Hammer, por exemplo), o HP cai na hora e pode haver nocaute. A regra é a mesma do Hero's Cape [inferência: AR, I-D].

### Festival Grounds (PRE 108), Estádio
O texto: todo Pokémon com Energia ligada, dos dois jogadores, se recupera de todas as Condições Especiais e não pode ser afetado por elas. https://limitlesstcg.com/cards/PRE/108

- **Vale para os dois lados.** O Pokémon do oponente com Energia também fica imune [oficial: texto].
- **Pokémon sem Energia continua vulnerável.** Ao ganhar uma Energia, ele se recupera na hora [inferência: o efeito é contínuo].
- **Só cobre Condições Especiais** (Asleep, Burned, Confused, Paralyzed, Poisoned). Não protege de:
  - "Não pode recuar", como o Sob e o Shadow Bind.
  - "Não pode atacar".
  - Contadores.
  - [oficial] (WR, p. 15, que define as cinco Condições).
- **O Festival Lead, do Dipplin, ataca duas vezes com o Festival Grounds em jogo.** Os rulings recentes sobre isso estão em https://compendium.pokegym.net/category/5-trainers/festival-grounds/ :
  - O efeito de "dano a mais" do Kieran se aplica a cada ataque (2026-07-16).
  - O Adversity Policy compra nas duas vezes (2026-05-21).
  - Se o Sand Attack fizer o primeiro ataque falhar, o Dipplin pode tentar de novo (2026-07-30).

### Zinnia's Trust (DLR 103), Apoiador
O texto: troca o seu Ativo por 1 Pokémon do Banco. Se fizer, move 1 Energia do Pokémon que foi para o Banco para o novo Ativo. https://limitlesstcg.com/cards/DLR/103

- **É troca, não recuo.** Funciona mesmo se o Ativo "não pode recuar" (Sob, Shadow Bind). Não gasta o recuo do turno, então ainda dá para recuar depois [oficial] (AR, II-C-03 e II-C-14).
  - **Paralyzed e Asleep não impedem a troca** (AR, II-C-03). A Condição sai quando o Pokémon vai ao Banco.
- **Precisa de Banco.** Sem Pokémon no Banco, não dá para jogar a carta, porque ela não mudaria nada [oficial] (AR, I-B-03; II-C-03).
- **O "se fizer" obriga a mover a Energia**, se o Pokémon que foi ao Banco tiver uma [oficial] (AR, II-E-20). Sem Energia, só ocorre a troca.
- **Mover Energia não é ligar Energia da mão.** Não gasta a ligação do turno, e efeitos de "quando ligar da mão" não ativam [inferência: AR, II-C-10 trata mover; II-E-07 trata ligar].
- **[sem ruling]** Nenhum ruling específico da carta foi encontrado. Ela é do Delta Reign, lançado em 6/11/2026.

### Jumbo Ice Cream (PFL 91), Item
O texto: cura 80 do seu Ativo que tenha 3 ou mais Energias ligadas. https://limitlesstcg.com/cards/PFL/91

- **Exige as duas coisas:** um Ativo com 3 ou mais Energias **e** com dano.
  - Um Item de cura não pode ser jogado num Pokémon sem contadores [oficial] (AR, II-C-06; I-B-01, "não pode jogar sem mudar o jogo").
  - **Não cura o Banco**, só o Ativo.
- **No deck:** o Mega Kangaskhan ex costuma ter 3 Energias por causa do Rapid-Fire Combo. Já o Crustle Ativo só pode usar o Jumbo se tiver 3 Energias.
- **[sem ruling]** Não se sabe se uma carta que fornece 2 Energias conta como 2 para o "3 ou mais". No deck atual, Mist, Spiky e Growing fornecem 1 cada, então a dúvida não aparece.

### Tasty Rice Ball (DLR 101), Item
O texto: cura 30 do Ativo, mais 30 para cada outra Tasty Rice Ball no seu descarte. https://limitlesstcg.com/cards/DLR/101

- **A cópia jogada não conta.** O texto exclui "esta carta", e ela só vai ao descarte depois de resolver [oficial] (texto; AR, I-B-01, passo 4).
- **A cura cresce a cada cópia usada:** 30, depois 60, 90 e 120.
- **Também precisa de um Ativo com dano** [oficial] (AR, II-C-06).
- **[sem ruling]** Nenhum ruling específico foi encontrado (carta nova do DLR).

---

## 4. Ordem de resolução de um ataque, nocautes e prizes

### Ordem completa [oficial] (AR, I-A-01)
1. **Anunciar o ataque.** Um Pokémon Asleep ou Paralyzed não pode anunciar.
2. **Checagens no atacante:**
   - Moedas de efeitos do tipo "se tentar atacar, jogue uma moeda" (Sand Attack).
   - Depois, Confusão. Coroa encerra o turno e põe 3 contadores no próprio Pokémon.
3. **Efeitos "antes de causar dano".**
4. **Cálculo do dano**, nesta ordem:
   1. Dano base e +, - ou × do texto. Se der 0 ou menos, para.
   2. Efeitos no atacante (exemplo: "+30 antes de Fraqueza e Resistência").
   3. Fraqueza. É do tipo do atacante contra a Fraqueza do defensor, e só no Ativo.
   4. Resistência. Se der 0 ou menos, para.
   5. Efeitos no defensor ("recebe 30 a menos depois de Fraqueza e Resistência").
   6. Dano final. É aqui que "previne todo o dano" zera.
5. **Efeitos do ataque além do dano**, na ordem escrita. Contadores, Condições e trocas entram aqui.
6. **Efeitos que ativam quando o defensor é danificado:** Spiky Energy, Handheld Fan.
   - Se houver mais de um, o dono do Pokémon danificado escolhe a ordem (AR, II-E-03).
7. **Checagem de nocaute.**

- **"Dano não afetado por Fraqueza ou Resistência"** pula os passos 4.3 e 4.4 (AR, II-B-06).
- **"Não afetado por efeitos no Ativo do oponente"** pula o 4.5 e a prevenção do 4.6 (AR, II-B-07).
  - Remoção de Fraqueza ou Resistência não é "efeito no Pokémon". Um Superb Scissors num Pokémon que perdeu a Resistência a Grama continua sem Resistência (AR, II-B-07, caso do Crustle).

### Quando acontecem os efeitos "ao ser nocauteado" [oficial] (AR, I-D e II-E-04)
**Quando se checa o nocaute:**
- No fim do ataque.
- No fim do Checkup.
- A qualquer momento em que o HP restante chegar a 0. Exemplos: Cursed Blast, Team Rocket's Venture Bomb, Hero's Cape removido fora de ataque.

**Processo de nocaute:**
1. Detectar os Pokémon com HP 0.
2. **Aplicar os efeitos "quando for nocauteado"**, antes de descartar.
   - Exemplos: o "oponente pega 1 prize a menos" da Legacy Energy, e o Wonder Kiss, do Togekiss.
   - Se houver vários, **quem está jogando o turno escolhe a ordem** (AR, II-E-04; PP).
3. Descartar os Pokémon nocauteados com tudo que está ligado neles.
4. Pegar os prizes.
5. Promover um novo Ativo.

- **Todos os efeitos de uma carta se resolvem antes dos nocautes.** O Dusknoir que se nocauteia com o Cursed Blast ainda permite o Wonder Kiss do Togekiss alvo [oficial] (CP, 2024-12-12). https://compendium.pokegym.net/category/4-abilities/wonder-kiss/

### Nocaute simultâneo e ordem dos prizes [oficial]
- **Os dois jogadores pegam os prizes.**
  - Ordem: **quem joga o próximo turno pega primeiro**, depois o outro (CP, Cursed Blast, 2025-11-06). https://compendium.pokegym.net/category/4-abilities/cursed-blast/
  - O AR só diz "os dois pegam" (AR, I-D, passo 4). O ruling acrescenta a ordem.
- **Exemplo com o deck.** No turno do oponente, um atacante não-ex com 20 de HP restante nocauteia o seu Mega Kangaskhan ex Ativo, que tem Spiky Energy. A Spiky põe 2 contadores e nocauteia o atacante. Então:
  - Você joga o próximo turno, então pega o seu prize primeiro (1).
  - Depois o oponente pega os 3.
  - Você promove primeiro, depois ele.
- **Os dois pegam o último prize ao mesmo tempo:**
  - Se só um tem Pokémon para promover, ele vence.
  - Se os dois têm, ou nenhum tem, vai para o jogo de desempate. Se não houver tempo, o jogo conta como incompleto [oficial] (CP, 2025-11-06; AR, I-E).
- **Quem cumpre mais condições de vitória vence.** Por exemplo: pegou o último prize **e** o oponente ficou sem Pokémon, contra só uma condição dele [oficial] (CP, Win States, 2026-03-12; WR, p. 21). https://compendium.pokegym.net/category/7-gameplay/win-states/
- **Vencer no próprio turno encerra o jogo antes do Checkup.** Se você pega o último prize estando Envenenado com 10 de HP, você vence. O veneno nem chega a acontecer [oficial] (CP, 2026-03-12).

### Quem escolhe o novo Ativo e quando
- **O dono do Pokémon nocauteado escolhe**, entre os do próprio Banco, **depois** de os prizes serem pegos [oficial] (AR, I-D; WR, p. 14).
- **Se os dois Ativos caem juntos**, quem joga o próximo turno promove primeiro [oficial] (AR, I-D, passo 5).
- **Um nocaute no meio do seu turno** (Cursed Blast, Venture Bomb) faz o oponente promover na hora. Depois você continua o turno.
  - **Um prize pego fora do turno pode ser usado se a carta permitir.** Exemplo: Dream Ball. Ele se resolve antes de promover o novo Ativo [oficial] (CP, Cursed Blast × Dream Ball).
- **Em trocas por efeito, quem escolhe depende da carta:**
  - "Switch in 1 of your opponent's Benched Pokémon" (Boss's Orders): **você** escolhe o Pokémon do oponente.
  - "Switch out your opponent's Active Pokémon" (Repel, Push Down): **o oponente** escolhe o novo Ativo [oficial] (AR, II-C-04 e II-C-05).
- **Sem Pokémon no Banco para promover, o jogador perde** [oficial] (AR, I-E).

---

## 5. Ferramentas, Estádios, recuo, Condições Especiais e Checkup

### Ferramentas (Pokémon Tool) [oficial] (AR, I-B-02)
- **Quantas quiser por turno, mas só 1 por Pokémon.**
- **Não se tira nem se troca à vontade.** Não dá para pôr o Hero's Cape no lugar da Handheld Fan.
- **A Ferramenta fica no Pokémon ao evoluir, recuar ou ser trocado.** Só é descartada no nocaute ou por efeito de carta.
- **O efeito é automático** e não pode ser ignorado.
- **Desde Scarlet & Violet, Ferramenta é uma categoria própria e não é Item.** Efeitos que bloqueiam Itens não bloqueiam Ferramentas [oficial] (CP, 2023-03-30). https://compendium.pokegym.net/category/5-trainers/trainers-in-general/
  - **Exemplo:** depois do Itchy Pollen, do Budew, ainda dá para ligar o Hero's Cape.

### Estádios [oficial] (AR, I-B-04; WR, p. 12)
- **1 por turno.** O novo Estádio descarta o anterior, de quem quer que seja, para o descarte do dono.
- **Não se joga um Estádio com o mesmo nome do que está em jogo**, nem se o que está em jogo for do oponente.
  - Exemplo: se o oponente tem Festival Grounds em jogo, você não pode jogar o seu Festival Grounds. Para tirá-lo, precisa de outro Estádio, como a Lumiose City ou a Team Rocket's Factory.
- **O Estádio do oponente afeta você também**, salvo texto em contrário.
  - Efeitos do tipo "cada jogador pode, uma vez por turno" valem para os dois, independentemente de quem jogou o Estádio.
  - Exemplos: a Lumiose City (busca 1 Básico e encerra o turno) e a Team Rocket's Factory (compra 2 depois de um Apoiador Team Rocket's).
  - Fontes: https://limitlesstcg.com/cards/POR/77 e AR, I-B-04.
- **Efeitos automáticos não podem ser recusados.**
  - O **Team Rocket's Watchtower** tira as Habilidades de **todo Pokémon [C] em jogo**: o Run Errand do seu Mega Kangaskhan ex, o Fan Call do Fan Rotom, o Jewel Seeker do Noctowl e o Defiant Horn do Hop's Dubwool.
  - Ele não afeta cartas na mão, só em jogo [oficial] (CP, 2025-05-29 e 2026-04-16). https://compendium.pokegym.net/category/5-trainers/team-rockets-watchtower/
- **Risky Ruins** põe 2 contadores em Básicos não-[D] postos no Banco, seja da mão, com Poffin ou com Nest Ball. **Recuar para o Banco não conta** como "pôr no Banco" [oficial] (CP, 2025-09-25 e 2026-04-09). https://compendium.pokegym.net/category/5-trainers/risky-ruins/
- **Novidade do Delta Reign: Estádios Lendários** [oficial] (WR, Apêndice 1).
  - São duas metades com o mesmo nome, e o limite é 4 cartas no total.
  - As duas metades são jogadas juntas e contam como uma carta em jogo.
  - Fora de jogo, cada metade é uma carta separada. "Busque um Estádio" traz só uma metade.

### Recuo e cartas que mudam recuo [oficial] (AR, I-A-03; II-D-10 a II-D-13)
- **1 recuo por turno.** Descarta Energia igual ao custo.
  - Ferramentas, contadores e a Energia que sobra ficam no Pokémon.
  - Condições Especiais e efeitos de ataque saem.
- **Não pode recuar:** Asleep, Paralyzed, Energia insuficiente, efeitos como "não pode recuar" (Sob, Shadow Bind) ou Banco vazio.
- **Banco cheio não impede o recuo.**
- **Switch, Zinnia's Trust e Scramble Switch são troca, não recuo.**
  - Não descartam Energia e não gastam o recuo do turno.
  - Funcionam contra "não pode recuar" e contra Habilidades que bloqueiam recuo [oficial] (AR, II-C-03; CP, Block × Scramble Switch). https://compendium.pokegym.net/category/5-trainers/scramble-switch/
- **Modificadores de custo acumulam e se somam.** Exemplo: "+1" do Big Net, do Ariados, e "-2" do Air Balloon dão -1 no total (AR, II-D-11 e II-D-12).
- **"Não tem custo de recuo" vence qualquer + ou -** (AR, II-D-13).
  - Exemplo: o Skyliner, do Latias ex, zera o recuo dos **seus** Básicos. Isso inclui o Mega Kangaskhan ex, que é Básico. https://limitlesstcg.com/cards/SSP/76
- **Energia que fornece mais de 1:** você pode descartar cartas até cobrir o custo, mas não mais cartas do que o custo [oficial] (CP, 2025-03-27). https://compendium.pokegym.net/category/7-gameplay/retreating/

### Condições Especiais e Checkup
O básico está em `regras.md`, seção 7. Aqui vão só os detalhes finos [oficial] (WR, p. 15-16; AR, I-F):
- **Ordem do Checkup:**
  1. Veneno, Queimadura, Sono, Paralisia.
  2. Efeitos de Habilidades e Treinadores. Quem joga o próximo turno escolhe a ordem e se eles vêm antes ou depois do bloco de Condições, mas sem intercalar com elas.
  3. Nocautes.
- **Paralisia** sai no Checkup **depois do próximo turno do dono** do Pokémon, não do turno do oponente.
- **Um nocaute no Checkup** (por Veneno, por exemplo) dá os prizes normalmente ao outro jogador. Depois vêm a promoção e o próximo turno.
- **Imunidade nova não remove Condição existente.** Se um Pokémon Envenenado passa a ser imune a efeitos de ataque, continua Envenenado (AR, II-C-17).
  - **O Festival Grounds é exceção**, porque o texto dele diz "se recupera".
- **Efeitos "durante o seu próximo turno"** não incluem o Checkup (AR, II-E-02).

---

## 6. Mega ex, Tera, Pokémon de Treinador e ACE SPEC

### Mega Evolution Pokémon ex [oficial] (WR, Apêndice 2; AR, II-D-18; CP)
- **Dão 3 prizes.**
- **São Pokémon ex para todos os efeitos.**
  - O Rock Inn, do Crustle, bloqueia o dano deles.
  - "Busque um Pokémon ex" encontra um Mega.
  - O Kieran dá +30 contra eles.
- **Têm caixa de regra.** Efeitos para "Pokémon sem caixa de regra", como o Brave Bangle, não funcionam neles (AR, II-D-18).
- **Seguem as regras normais de evolução e podem ser Básicos.** O Mega Kangaskhan ex é Básico.
  - Não evoluem do Pokémon ex comum. O Mega Lucario ex evolui do Riolu, não do Lucario.
  - **Virar Mega não encerra o turno.**
- **Não são os "M Pokémon-EX" da era XY.** Cartas antigas que falam de "Mega Evolution Pokémon" (Mega Turbo, Faded Town) não interagem com eles [oficial] (CP, FAQ do Mega Evolution, 2025-09-25). https://compendium.pokegym.net/category/7-gameplay/mega-evolution-pokemon/

### Tera Pokémon ex [oficial] (WR, Apêndice 7; CP)
- **No Banco, previnem todo o dano de ataques**, dos dois jogadores. Exemplos: Dragapult ex, Wellspring Mask Ogerpon ex, Flareon ex. https://limitlesstcg.com/cards/TWM/130
- **Não previnem contadores.** O Phantom Dive põe contadores num Tera no Banco normalmente [oficial] (CP, Curse Spreading, 2023-03-30). https://compendium.pokegym.net/category/4-abilities/tera/
- **A proteção do Tera é um "efeito no Pokémon".** Um ataque que ignora efeitos no Pokémon alvo atravessa (CP, Feint Attack, 2024-01-04).
- **No Ativo, o Tera recebe dano normalmente.**
- **Dão 2 prizes e têm caixa de regra.**
- **O Noctowl precisa de um Tera em jogo** para o Jewel Seeker. https://limitlesstcg.com/cards/SCR/115

### Pokémon de Treinador ("Hop's", "Team Rocket's", "Ethan's" e outros) [oficial] (WR, Apêndice 3 e p. 21)
- **O nome do Treinador faz parte do nome.**
  - Hop's Zacian ex e Zacian ex são cartas diferentes, com 4 de cada.
  - O Hop's Corvisquire só evolui do **Hop's Rookidee**.
- **Cartas que falam de "Hop's Pokémon" só afetam esses Pokémon.** O Hop's Choice Band dá -1 [C] de custo e +30 de dano só ao Pokémon "Hop's" que a carrega (AR, II-D-12).
- **Pokémon "Hop's" no formato** (Journey Together): Hop's Silicobra, Sandaconda, Rookidee, Corvisquire, Corviknight, Zacian ex, Snorlax, Wooloo, Dubwool e Cramorant. Também há o Hop's Bag (Item) e o Hop's Choice Band (Ferramenta). https://limitlesstcg.com/cards?q=e%3Ajtg
  - **Vários são [C]**, e o Team Rocket's Watchtower desliga as Habilidades deles, como o Defiant Horn do Hop's Dubwool.
- **No Defiant Horn, do Hop's Dubwool, quem usa a Habilidade escolhe o Pokémon do Banco do oponente** [oficial] (CP, 2025-03-27).

### ACE SPEC [oficial] (WR, Apêndice 4)
- **Só 1 ACE SPEC no deck inteiro.** No deck do projeto, o Hero's Cape ocupa essa vaga.
- **ACE SPEC legais no Standard em 2026-11-12:** 29 nomes, todos com marca H. Fonte: Limitless, busca `f:standard is:ace`, 33 impressões. https://limitlesstcg.com/cards?q=f%3Astandard+is%3Aace&display=list&show=all
  - **Itens:** Awakening Drum, Brilliant Blender, Dangerous Laser, Energy Search Pro, Hyper Aroma, Master Ball, Max Rod, Megaton Blower, Miracle Headset, Poké Vital A, Precious Trolley, Prime Catcher, Reboot Pod, Scoop Up Cyclone, Scramble Switch, Secret Box, Treasure Tracker, Unfair Stamp.
  - **Ferramentas:** Amulet of Hope, Deluxe Bomb, Hero's Cape, Maximum Belt, Sparkling Crystal, Survival Brace.
  - **Estádios:** Grand Tree, Neutralization Zone.
  - **Energias Especiais:** Enriching Energy, Legacy Energy, Neo Upper Energy.
- **[sem ruling]** A base em inglês do Limitless não mostra nenhum ACE SPEC com marca I ou J. Uma notícia de 2026 fala em novos ACE SPEC num produto japonês, sem confirmar a chegada ao inglês. Se aparecer no log um ACE SPEC fora desta lista, confira na carta antes de chamar de ilegal. https://www.codedyellow.com/tag/ace-spec/
- **A Master Ball legal é só a versão ACE SPEC** [oficial] (CP, 2024-03-21).

---

## 7. Pontos de regra que costumam enganar

| # | O que muita gente acha | Regra correta | Fonte |
|---|---|---|---|
| 1 | "O Crustle bloqueia o Phantom Dive." | Bloqueia os 200 de dano no Crustle Ativo. Os 6 contadores no Banco passam, a menos que o alvo tenha Mist Energy. | AR, II-C-07 e II-C-16 |
| 2 | "O Crustle não toma nada de ex." | O Demolish, do Cornerstone Mask Ogerpon ex, atravessa o Crustle Ativo, porque ignora efeitos no Ativo. | CP, Demolish; https://limitlesstcg.com/cards/TWM/112 |
| 3 | "Mega ex não é ex para o Crustle." | É ex. O Rock Inn bloqueia o dano. | WR, Apêndice 2 |
| 4 | "O Tera no Banco é imune a tudo." | Só a dano de ataque. Contadores, Habilidades e efeitos passam. | CP, Tera; WR, Apêndice 7 |
| 5 | "A Mist Energy protege de dano." | Protege só de efeitos. O dano entra inteiro. | Texto da carta (TEF 161) |
| 6 | "A Mist Energy para o Cursed Blast." | Não. É Habilidade. | CP, Shell Spikes × Mist |
| 7 | "A Spiky Energy ativa sempre que o Pokémon é atacado." | Só no Ativo, e só com 10 de dano ou mais. Dano prevenido ou contadores não ativam. | AR, II-E-03 |
| 8 | "Fraqueza vale no Banco." | Não vale no Banco, salvo texto da carta. | AR, II-B-08; WR, p. 14 |
| 9 | "Contadores sofrem Fraqueza." | Não. Contadores não são dano. | WR, p. 20 |
| 10 | "Paralyzed ou 'não pode recuar' impede o Switch." | Impede o recuo, não a troca por carta. | AR, II-C-03 e II-C-14 |
| 11 | "Usei Switch, então não posso mais recuar neste turno." | Switch não é recuo. Ainda dá para recuar 1 vez. | AR, I-A-03 e II-C-03 |
| 12 | "Posso jogar o mesmo Estádio que o oponente tem em jogo para tirá-lo." | Não. É preciso um Estádio de nome diferente. | AR, I-B-04 |
| 13 | "Posso trocar a Ferramenta por outra melhor." | Não. Só 1 por Pokémon, e ela não sai à vontade. | AR, I-B-02 |
| 14 | "Bloqueio de Itens bloqueia Ferramentas." | Não. Ferramenta é uma categoria separada desde SV. | CP, Trainers in General |
| 15 | "No nocaute duplo, quem atacou pega os prizes primeiro." | Quem joga o próximo turno pega primeiro e também promove primeiro. | CP, Cursed Blast, 2025-11-06; AR, I-D |
| 16 | "Se os dois pegam o último prize, ganha quem atacou." | Ganha quem cumpre mais condições. Empatando, vai para o desempate. | CP, Win States; AR, I-E |
| 17 | "Envenenado com 10 de HP, pegar o último prize empata." | Você vence antes do Checkup. | CP, Win States, 2026-03-12 |
| 18 | "Mover contadores (Adrena-Brain) é cura ou dano." | Não é nenhum dos dois. | CP, Adrena-Brain |
| 19 | "O Hero's Cape removido no meio do ataque nocauteia na hora." | O nocaute só é checado no fim do ataque. Fora de ataque, a checagem é imediata. | CP, Bravery Charm; AR, I-D |
| 20 | "A Growing Grass Energy dá HP a qualquer Pokémon." | Só a Pokémon [G]. No Kangaskhan, só fornece Energia. | Texto (POR 86) |
| 21 | "O Jumbo Ice Cream cura qualquer Pokémon." | Só o Ativo, com 3 ou mais Energias e com dano. | Texto (PFL 91); AR, II-C-06 |
| 22 | "A Tasty Rice Ball conta a si mesma." | Não conta. Só as outras no descarte. | Texto (DLR 101) |
| 23 | "O Watchtower desliga o Crustle." | Não. Só desliga Pokémon [C]: o Kangaskhan, o Fan Rotom e o Noctowl. | Texto (DRI 180); CP |
| 24 | "Risky Ruins põe contadores quando recuo para o Banco." | Não. Só quando o Pokémon é **posto** no Banco. | CP, Risky Ruins, 2026-04-09 |
| 25 | "Up to X em ataque obriga a escolher ao menos 1." | Em ataque pode ser 0. Em Treinador e Habilidade, o mínimo é 1. Em buscas de "qualquer carta" sem tipo, o mínimo também é 1. | PP; CP, Meta-Rulings, 2026-02-19 |
| 26 | "Posso jogar uma carta só para descartá-la, mesmo sem efeito." | Não. É proibido jogar carta que não muda o jogo. Mas se o efeito for bloqueado depois de jogar, a carta é descartada e o custo é pago. | AR, I-B-01; CP, Meta-Rulings, 2025-06-26 |
| 27 | "O Dusknoir só se nocauteia se os contadores forem colocados." | Ele se nocauteia mesmo se os contadores forem bloqueados. | CP, Cursed Blast, 2025-12-04 |
| 28 | "Mega ex encerra o turno ao evoluir, como o M-EX." | Não encerra. | WR, Apêndice 2 |

## 8. Lacunas e divergências encontradas

- **[sem ruling] Zinnia's Trust, Tasty Rice Ball e Hero's Cape:** nenhum ruling específico. Os pontos acima seguem as regras gerais do AR.
- **[sem ruling] Jumbo Ice Cream:** não se sabe se "3 ou mais Energias" conta cartas ou unidades de Energia. Não afeta o deck atual.
- **[sem ruling] Handheld Fan sem Banco do outro lado:** a inferência pelo AR, II-C-10, é que nada se move.
- **[divergência] Phantom Dive × Mist Energy:** em fóruns, há quem diga que contadores passam pela Mist. O AR, II-C-07 e II-C-17, é claro: contadores postos por ataque são efeito e são bloqueados. https://community.pokemon.com/en-us/discussion/comment/42468
- **[divergência] Demolish × Crustle:** jogadores chamam de bug do Live. Pela regra oficial, o Live está certo.
- **[sem ruling] ACE SPEC das marcas I e J:** a base em inglês não lista nenhum.
- **O PTCGL aplica as regras automaticamente.** Onde não há ruling, o comportamento do Live no log é a referência prática.
