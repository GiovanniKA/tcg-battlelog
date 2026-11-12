# Regras do Pokémon TCG para o analista

Atualizado em 2026-11-12. Formato Standard jogado no Pokémon TCG Live (PTCGL).

Este arquivo resume as regras que a análise pós-partida precisa aplicar sem erro. O texto é um resumo próprio, não uma cópia. Cada ponto cita a fonte. Quando a carta contradiz a regra geral, vale a carta (S2, seção II-A).

## Fontes

Oficiais:

- **S1**: Rulebook oficial atual (Pokémon, arquivo `dlr_rulebook_en.pdf`). https://www.pokemon.com/static-assets/content-assets/cms2/pdf/trading-card-game/rulebook/dlr_rulebook_en.pdf. O site bloqueia leitura automática, então o texto abaixo foi conferido em S2 e S3.
- **S2**: Advanced Player's Rulebook v3.4, Pokémon Asia (oficial), 01/08/2025, já com cartas da série Mega Evolution. https://asia.pokemon-card.com/hk-en/wp-content/uploads/sites/6/2025/10/EN_advanced_manual-2025.pdf
- **S3**: Rulebook oficial *Surging Sparks* (série Scarlet & Violet, 2024). Cópia em https://media.pocketmonsters.net/pdf/TCG/ssp_rulebook_en.pdf. Serve para regras básicas que não mudaram.
- **S4**: Professor Program, atualização do rulebook de 20/02/2026. https://professorprogram.pokemon.com/news/11473085
- **S5**: Carta de desenvolvedores do PTCGL, 19/03/2026 (rotação no Live). https://community.pokemon.com/en-us/discussion/23170/letter-to-the-community-march-19-2026
- **S6**: Anúncio oficial sobre o fim de rodada (+3 turnos), 26/01/2026. https://community.pokemon.com/en-us/discussion/22205/an-update-to-end-of-round-procedures-at-pokemon-tcg-championship-events
- **S7**: Play! Pokémon Tournament Rules Handbook, versão 01/01/2025. Cópia em https://media.pocketmonsters.net/pdf/play-pokemon-tournament-rules-handbook-en-2025-01-01.pdf. A versão atual fica em https://www.pokemon.com/static-assets/content-assets/cms2/pdf/play-pokemon/rules/play-pokemon-tournament-rules-handbook-en.pdf

Secundárias:

- **S8**: PokéGuardian, anúncio da rotação de 2026. https://www.pokeguardian.com/2925613_pokemon-tcg-standard-format-rotation-announced-for-april-10-2026-cards-with-g-regulation-mark-no-longer-legal
- **S9**: Bulbapedia, formato Standard 2026-27. https://bulbapedia.bulbagarden.net/wiki/2026-27_Standard_format_(TCG)
- **S10**: Limitless, impressões do Boss's Orders. https://limitlesstcg.com/cards?q=name%3A%22Boss%27s+Orders%22
- **S11**: Bulbapedia, página do PTCGL (timers). https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_TCG_Live

---

## 1. Formato e construção de deck

### Formato Standard atual
- **Formato atual (2026-27):** cartas com marca de regulação **H, I e J**, mais as marcas futuras. A marca **G** saiu do formato (S5, S8, S9).
- **Data da rotação:** no **PTCGL foi em 26/03/2026**. No jogo presencial foi em **10/04/2026** (S5, S8).
- **Reimpressões:** a legalidade vale pelo **nome** da carta. Uma carta antiga pode ser usada se tiver reimpressão legal com o mesmo nome e efeito (S8). Exemplo: o Boss's Orders segue legal porque foi reimpresso em MEG 114 e ASC 183 (S10).
- **No Live:** o próprio jogo bloqueia decks ilegais. Para o analista, toda carta que aparece num log do Standard pode ser tratada como legal.
- **Cartas que saíram com a rotação:** Iono e Counter Catcher, por exemplo, eram da marca G. Confirme sempre na lista do jogador antes de usá-las como exemplo.

### Regras da lista
- **60 cartas exatas**, com pelo menos 1 Pokémon Básico (S3, p. 22).
- **Até 4 cópias com o mesmo nome.** A única exceção é a Energia Básica, que não tem limite (S2, seção C; S3).
- **Energia Especial conta no limite de 4.** Exemplo: 4 Mist Energy, 4 Spiky Energy e 4 Growing Grass Energy é o máximo de cada uma (S2, seção C).
- **ACE SPEC:** só **1 carta ACE SPEC no deck inteiro**, não 1 de cada (S3, Apêndice 1). O Unfair Stamp, por exemplo, é ACE SPEC.
- **Pokémon Radiante:** a regra é 1 Radiante por deck (S3, Apêndice 6). Porém **não existe nenhum Radiante legal no Standard atual**. Todos eram da era Sword & Shield, e as marcas F e G já rodaram. Se aparecer um Radiante no log, é outro formato.

### O que faz parte do nome
Isso importa para o limite de 4 e para a evolução.
- **"ex" faz parte do nome.** Miraidon e Miraidon ex são nomes diferentes, então cabem 4 de cada (S3, Apêndice 3).
- **O dono e a forma fazem parte do nome.** Meowth, Alolan Meowth e Rocket's Meowth são nomes diferentes (S3, p. 21).
  - Por isso **Hop's Zacian ex**, **Zacian ex** e **Zacian** são três nomes diferentes, com até 4 de cada.
  - Pela mesma regra, **Mega Kangaskhan ex** e **Kangaskhan** também são nomes diferentes.
- **"Evolves from" precisa bater com o nome exato.** Um Stage 1 que diz "Evolves from Geodude" não evolui de Brock's Geodude (S3, p. 21).
  - Logo, um Pokémon "Team Rocket's" ou de outro treinador só evolui da sua própria linha.
- **Nível não faz parte do nome** (S3).

## 2. Preparação, mulligan e compra extra

- **Ordem da preparação:** moeda, cada um compra 7, escolhe o Ativo virado para baixo, coloca até 5 no Banco e separa 6 prizes do topo sem olhar (S2, seção G).
  - **Quem vence a moeda escolhe** quem joga primeiro (S2).
  - No Bo3, a ordem dos jogos 2 e 3 segue a regra do evento. Em torneios online costuma escolher quem perdeu o jogo anterior.
- **Mulligan:** quem fica sem Básico mostra a mão, embaralha e compra 7 de novo, até ter um Básico (S2, seção G; S3, p. 18).
- **Compra extra do oponente:** depois de separar os prizes, o oponente **pode** comprar até 1 carta por mulligan a mais que o outro fez (S3, p. 18).
  - Se os dois fizerem mulligan juntos, as vezes simultâneas se anulam.
  - Os Básicos comprados assim podem ir para o Banco.
  - **É opcional e pode ser parcial.** Com deck pequeno ou ameaça de deck-out, comprar menos pode ser certo.

## 3. Estrutura do turno

Cada turno tem três partes (S3, p. 9-13):

**1. Comprar 1 carta.** É obrigatório. Isso vale também no primeiro turno de quem joga primeiro.
  - Se não houver carta para comprar no início do turno, o jogador perde (S2, seção E; S3, p. 9).

**2. Ações, em qualquer ordem e repetíveis:**
  - Colocar Básicos no Banco, quantos quiser, até o limite de 5 (S2, A-04).
  - Evoluir, quantos quiser (veja o item 4).
  - **Ligar 1 Energia da mão por turno.** Habilidades e cartas que ligam Energia (Crispin, por exemplo) **não contam** nesse limite, porque o limite é só para a Energia ligada manualmente da mão (S2, seção C).
  - **Itens:** quantos quiser (S2, B-01).
  - **Ferramentas (Pokémon Tool):** quantas quiser, mas **só 1 por Pokémon**. Não dá para trocar nem remover à vontade (S2, B-02).
  - **Apoiador: no máximo 1 por turno** (S2, B-03).
  - **Estádio: no máximo 1 por turno.** Não se joga um Estádio com o mesmo nome do que já está em jogo. Um Estádio novo descarta o anterior (S2, B-04).
  - **Recuar: 1 vez por turno.** Descarta Energia igual ao custo de recuo.
    - Asleep ou Paralyzed impede o recuo.
    - Dá para recuar com o Banco cheio, mas não com o Banco vazio (S2, A-03).
    - **Cartas como Switch não são recuo.** Elas não gastam o recuo do turno, e dá para usar Switch e recuar no mesmo turno.
  - **Habilidades:** quantas quiser, respeitando o "uma vez por turno" de cada carta. Usar Habilidade não encerra o turno (S2, A-02).
    - Uma Habilidade sem "you may" é passiva e não pode ser ignorada (S2, A-02).
  - **Não se pode jogar uma carta que não mude nada no jogo.** Isso vale para Item, Apoiador, Habilidade e Estádio (S2, B-01 a B-04).

**3. Atacar (opcional).** Atacar **encerra o turno**. Também é possível passar sem atacar (S2, A-01).

**Pokémon Checkup** acontece entre os turnos (veja o item 7).

### Primeiro turno do jogo
- **Quem joga primeiro:**
  - **Não pode atacar** (S3, p. 13).
  - **Não pode jogar Apoiador** (S3, p. 12). A restrição ao Apoiador vem da era Sword & Shield (2020) e continua valendo.
  - Compra normalmente e pode usar Itens, Estádio, Ferramenta, Energia, Habilidades e recuo.
- **Quem joga segundo:**
  - **Pode atacar e jogar Apoiador** no primeiro turno.
  - **Não pode evoluir.**
- **Nenhum jogador evolui no próprio primeiro turno**, a não ser que uma carta diga o contrário (S2, A-05; S3, p. 10).
- **Exemplo de carta que libera:** o Fan Rotom busca Pokémon "no seu primeiro turno". É um efeito de carta, não uma exceção à regra de evolução.

## 4. Evolução

- **Não evolui um Pokémon que entrou em jogo neste turno.** Ele precisa estar em jogo desde o início do turno (S3, p. 10).
- **Não evolui duas vezes no mesmo turno.** Um Pokémon que acabou de evoluir é "novo" (S2, A-05).
- **Ao evoluir:**
  - Mantém Energia, Ferramenta e contadores de dano.
  - **Perde Condições Especiais e efeitos de ataque**, como "não pode atacar no próximo turno" (S2, A-05; S3, p. 10).
  - Não usa ataques nem Habilidades do estágio anterior.
- **Mega Evolution Pokémon ex (série Mega Evolution, 2025+):** seguem as regras normais de evolução e podem ser Básicos. O Mega Kangaskhan ex, por exemplo, é Básico.
  - **Diferente dos "M Pokémon-EX" da era XY:** virar Mega **não encerra o turno**. A caixa de regra atual só fala dos 3 prizes (S2, D-18, exemplo do Mega Lucario ex).
  - A regra antiga de encerrar o turno aparece em S3, Apêndice 24, e não se aplica mais.

## 5. Prizes e condições de vitória

### Quantos prizes cada Pokémon dá
| Pokémon nocauteado | Prizes para o oponente | Fonte |
|---|---|---|
| Pokémon comum, sem caixa de regra (Básico, Stage 1, Stage 2) | 1 | S3, p. 14 |
| Pokémon ex, incluindo Tera Pokémon ex | 2 | S3, Apêndices 3 e 4 |
| **Mega Evolution Pokémon ex** | **3** | S2, D-18 |

- **Para efeitos de carta, Mega ex e Tera ex também são "Pokémon ex".** Isso pesa em cartas como Crustle (Mysterious Rock Inn), que previne dano de ataques de Pokémon ex.
- **Tera Pokémon ex no Banco não recebe dano de ataques**, nem dos próprios ataques nem dos do oponente (S3, Apêndice 4). Contadores de dano colocados por efeito ainda funcionam (veja o item 6).
- **Quantos prizes cada jogador pegou:** é 6 menos os prizes que restam (S2, D-17).

### Como se vence (S2, seção E; S3, p. 14)
1. Pegar o último prize.
2. O oponente fica **sem Pokémon em jogo**, por exemplo sem Banco para substituir o Ativo nocauteado.
3. O oponente **não consegue comprar** no início do próprio turno (deck-out).

- **Os dois cumprem uma condição ao mesmo tempo:** quem cumpre mais condições vence. Se cada um cumpre uma, é empate (S2, tabela da seção E).
- **Desempate:** o rulebook de fevereiro de 2026 trocou a **Morte Súbita** (1 prize) por **jogo de desempate com 6 prizes**. Vence quem primeiro tiver menos prizes restantes que o oponente (S2, seção E; S4).
  - O PTCGL ainda usava Morte Súbita em fevereiro de 2026, com atualização prometida (S4). Confira no log qual regra apareceu.
- **Nocautes simultâneos:** os dois pegam seus prizes. Quem joga o próximo turno promove o novo Ativo primeiro (S2, seção D).

## 6. Dano

### Ordem do cálculo (S2, A-01; S3, p. 19)
1. **Dano base** do ataque, com os ajustes +, - ou × do próprio texto. Se der 0 ou menos, para aqui.
2. **Efeitos no Pokémon atacante.** Exemplos: Ferramentas ou Itens que dão "+30 de dano" ou "-20 de dano (antes de Fraqueza e Resistência)".
3. **Fraqueza:** em geral **×2**. Só se aplica se o tipo do atacante for igual ao da Fraqueza.
4. **Resistência:** em geral **-30**. Se der 0 ou menos, para aqui.
5. **Efeitos no Pokémon que recebe o dano.** Exemplo: "recebe 30 a menos (depois de Fraqueza e Resistência)".
6. **Dano final:** vira contadores de dano, 1 por 10 de dano.
   - "Previne todo o dano de ataques" zera o dano neste passo (S2, C-16).

- **Banco:** **Fraqueza e Resistência não se aplicam** a Pokémon no Banco, salvo indicação da carta (S3, p. 13; S2, B-08).
- **Ignorar efeitos:** um ataque que diz que seu dano "não é afetado por efeitos no Ativo do oponente" ignora o passo 5, inclusive a prevenção de dano (S2, C-16).
  - Exemplo: o Superb Scissors, do Crustle, atravessa reduções e prevenções do Defensor.

### Dano de ataque e contadores de dano
- **Colocar contadores não é dano** (S2, C-07; S3, p. 19). Contadores postos por ataque, Habilidade ou Item:
  - **Não sofrem** Fraqueza, Resistência ou reduções de dano.
  - **Não são barrados** por "previne dano de ataques".
  - Nocauteiam do mesmo jeito se chegarem ao HP restante.
- **Exemplo prático:** o Crustle com Mysterious Rock Inn previne o **dano** de ataques de Pokémon ex. Ele **não** impede:
  - Os 6 contadores que o Phantom Dive, do Dragapult ex, põe no Banco. São efeito do ataque, não dano.
  - O Cursed Blast, do Dusknoir, que é uma Habilidade com 13 contadores.
  - Contadores de Veneno ou Queimadura.
  - Ataques de Pokémon que não são ex.
- **"Previne todos os efeitos de ataques"** (como o Unaware, do Skeledirge, ou a **Mist Energy** do deck do projeto) pula o passo de efeitos do ataque. Isso bloqueia (S2, C-17; C-07):
  - Condições Especiais.
  - Contadores postos por ataque.
  - A troca forçada pelo efeito de ataque.
- **Dano não é efeito.** Uma carta que só previne efeitos ainda recebe o dano normal (S2, C-07, Skeledirge).
- **Habilidades e Treinadores não são ataques.** "Previne dano ou efeitos de ataques" não protege contra:
  - Habilidades, como o Cursed Blast ou o Adrena-Brain do Munkidori, que move contadores.
  - Itens, como o Team Rocket's Venture Bomb.
- **Ordem completa de um ataque** (S2, A-01):
  1. Anunciar o ataque.
  2. Moedas de efeitos como "se tentar atacar, jogue uma moeda". Depois, Confusão.
  3. Efeitos "antes do dano".
  4. Cálculo do dano.
  5. Outros efeitos, na ordem escrita.
  6. Efeitos que disparam quando o Pokémon recebe dano, como a Spiky Energy.
  7. Checagem de nocaute.
- **"Up to X" em ataques:** desde 20/02/2026, permite escolher **0**. Em Treinadores e Habilidades, o mínimo continua 1 (S4).
  - A decisão antiga que obrigava o Aura Jab, do Mega Lucario ex, a ligar ao menos 1 Energia caiu (S4).

## 7. Condições Especiais, Pokémon Checkup e troca de Ativo

**Condições Especiais só afetam o Ativo** (S3, p. 15):

| Condição | Efeito | Como sai |
|---|---|---|
| **Asleep (Adormecido)** | Não ataca nem recua. | No Checkup, joga moeda: cara acorda. |
| **Burned (Queimado)** | No Checkup, recebe 2 contadores. | Depois dos contadores, joga moeda: cara cura. |
| **Confused (Confuso)** | Ao atacar, joga moeda: coroa cancela o ataque e põe 3 contadores nele mesmo, e o turno acaba. | Pode recuar normalmente. |
| **Paralyzed (Paralisado)** | Não ataca nem recua. | Sai no Checkup **depois do próximo turno do dono**. |
| **Poisoned (Envenenado)** | No Checkup, recebe 1 contador. | Algumas cartas aumentam essa quantidade. |

- **Quais podem coexistir:** Asleep, Confused e Paralyzed se substituem, e só vale a última. Poisoned e Burned usam marcadores e podem coexistir com as outras (S3, p. 16).
- **Não acumula:** um segundo Poisoned ou Burned substitui o primeiro (S3).
- **Todas saem** quando o Pokémon vai para o Banco (recuo, Switch, troca) ou evolui (S3, p. 16; S2, A-03).
  - O mesmo vale para efeitos de ataque, como "não pode recuar no próximo turno" (Sob, do Ogerpon) ou "não pode usar este ataque no próximo turno".
- **Estádios que impedem:** o Festival Grounds impede Condições Especiais em Pokémon com Energia ligada (carta do projeto).
- **Ordem do Checkup** (S2, seção F; S3, p. 15):
  1. Veneno, Queimadura, Sono e Paralisia.
  2. Efeitos de Habilidades e Treinadores que ocorrem no Checkup.
     - Desde 02/2026, quem joga o próximo turno escolhe a ordem desses efeitos (S4).
     - Pode-se fazer todos antes ou depois das Condições, mas não intercalar (S3).
  3. Checagem de nocaute.
- **Troca de Ativo:** quando o Ativo é nocauteado, o dono escolhe o substituto no Banco.
  - **Boss's Orders** (Apoiador) e efeitos parecidos trazem um Pokémon do Banco do oponente para o Ativo.
  - Um Pokémon imune a "efeitos de ataques" **não pode ser trocado por efeito de ataque**, mas pode por Treinador (S2, C-17).
- **Gatilhos simultâneos:** desde 02/2026, quem está jogando escolhe a ordem de vários efeitos disparados no próprio turno, como os de nocaute ou de ligar Energia (S4).
  - Uma carta com vários passos termina todos antes de outro gatilho entrar (S4, a regra "Goodbye Welder").

## 8. Regras de torneio e de tempo

- **Tempo mínimo por rodada** em eventos oficiais (S7, 5.5.6):
  - **Bo1:** 30 min.
  - **Bo3:** 50 min.
  - O top cut é sempre Bo3.
- **Fim do tempo (desde 13/02/2026):** quem está jogando termina o turno atual. Depois vêm **mais 3 turnos**, começando e terminando com o oponente. Há um relógio de prorrogação de 15 min (S6).
  - Entre 01/09/2025 e 12/02/2026 vigorou outro sistema: 1 turno a mais e prorrogação de 10 min. Ele foi revertido (S6).
  - **Quem vence um jogo não terminado:** a regra usual é quem pegou mais prizes. Num Bo3 de rodada suíça, um jogo inacabado ou um empate de partida pode virar empate de partida.
  - O detalhe exato está no Tournament Rules Handbook e no guia de regras do TCG. **Não foi possível verificar o texto atual**, então trate isso como uma aproximação.
- **Tempo restante é informação pública.** Jogar devagar de propósito para gastar o relógio é infração (S7).
- **Penalidades de prize** (S7, 7.2):
  - Double Prize Card Penalty: o infrator precisa pegar 2 prizes a menos para vencer.
  - Quadruple Prize Card Penalty: 4 a menos.
- **PTCGL:**
  - O Ranked é Bo1.
  - Cada jogador tem um **relógio próprio** que corre só durante as suas decisões. Se zerar, o jogador perde (S11).
  - Cada decisão tem um timer curto. Quando ele acaba, o jogo decide sozinho (S11).
  - **A duração exata do relógio no Ranked não foi confirmada em fonte oficial.** Guias citam 20 a 25 min por jogador.
  - O Bo3 no Live costuma vir de partidas amistosas ou torneios da comunidade (Limitless). Nesses eventos, o organizador define o relógio e a regra de fim de tempo.
  - **Para o analista:** perder por tempo num Bo3 é um vazamento real. Vale medir a duração de cada turno nos logs.
- **O Live aplica as regras automaticamente.** Erros de regra de jogo, como um segundo Apoiador ou evoluir no primeiro turno, não acontecem. O que sobra para analisar são decisões.
