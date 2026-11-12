# Fundamentos de estratégia do Pokémon TCG para a análise pós-partida

Atualizado em 2026-11-12. Formato Standard (marcas H, I e J) jogado no Pokémon TCG Live.

Este arquivo reúne conceitos com o porquê de cada um e exemplos. Os exemplos usam, quando possível, cartas do projeto: o deck Mega Kangaskhan ex / Crustle e os arquétipos que ele enfrenta. As regras exatas estão em `regras.md`. Os números de probabilidade foram calculados com a hipergeométrica e são reproduzíveis.

## Fontes

- **F1**: Erik Nance, "Deft Decisions: In-Game Skill, Part 1", SixPrizes, 02/10/2014. https://sixprizes.com/2014/10/02/deft-decisions/
- **F2**: Erik Nance, "'And I'll Pass…' A Detailed, Honest Look at Misplays", SixPrizes, 13/12/2012. https://sixprizes.com/2012/12/13/and-ill-pass-a/
- **F3**: Pokémon-Zone, "Thin to Win", sobre deck thinning. https://pokemon-zone.com/articles/thin-to-win. O site bloqueou a leitura direta, então os números citados vêm do resumo do mecanismo de busca.
- **F4**: TCG Protectors, "The Grandmaster's Playbook: A Guide to Advanced Sequencing", 04/02/2026. https://tcgprotectors.com/blogs/pokemon-blog/pokemon-tcg-advanced-sequencing-guide-grandmaster-playbook. É blog comercial; uso só os princípios gerais.
- **F5**: TCG Protectors, "Reading Your Opponent in the Pokémon TCG (2026)". https://tcgprotectors.com/blogs/pokemon-blog/pokemon-tcg-reading-opponent-predicting-plays-guide-2026
- **F6**: TCG Protectors, "Prize Mapping Guide (2026)", 26/01/2026. https://tcgprotectors.com/blogs/pokemon-blog/pokemon-tcg-prize-mapping-guide-2026. **Atenção:** esse guia diz que Mega ex dá 2 prizes. Isso está **errado**: o rulebook oficial diz 3. Uso só a ideia geral de mapa.
- **F7**: lastlegume, "Prize Card Probability", 11/07/2024. https://lastlegume.github.io/blog/prize_probability
- **F8**: Riichi Book, "Topic 29: Review skills" (método de revisão em jogos de informação oculta). https://riichi.neocities.org/topic-29-review-skills.html
- **F9**: StarCityGames, "The Art of Self-Evaluation". https://articles.starcitygames.com/articles/the-art-of-self-evaluation/
- **F10**: Annie Duke, *Thinking in Bets* (2018), sobre "resulting", ou seja, julgar uma decisão pelo resultado. https://www.annieduke.com/books/
- **F11**: Viés retrospectivo (hindsight bias), visão geral. https://en.wikipedia.org/wiki/Hindsight_bias
- **R**: o arquivo `conhecimento/regras.md` deste projeto, para as regras citadas.

---

## 1. Deck thinning (afinar o deck)

> **Aprofundado e corrigido em `thinning-sequencia-banco.md` §1.** O "~1 ponto" abaixo vale para uma compra com o deck cheio. No meio do jogo, com Run Errand, Lillie's ou Pokégear, remover 4 cartas mortas vale de 4 a 8 pontos. Lá também estão as exceções da Ultra Ball e o thinning contraproducente (deck-out no stall).

### O que é
Tirar do deck cartas que você **não** quer comprar, como uma busca que já cumpriu o papel, um Pokémon buscado ou uma Energia ligada. A ideia é que as compras seguintes tenham mais chance de achar as cartas que importam (F3).

### Quanto ajuda de verdade: pouco, na maioria dos casos
- **Exemplo de cálculo:** num deck de 40 cartas com 4 cartas boas ("outs"), tirar 3 cartas que não são outs muda a chance:
  - Na próxima compra, de **10,0% para 10,8%**.
  - Em 2 compras, de 19,2% para 20,7%.
  - Isso é cerca de 1 ponto percentual.
- **O F3 chega à mesma ordem de grandeza:** cerca de +1,8% no primeiro turno. O efeito só fica grande em casos estreitos, como deck pequeno e 1 out (1/30 contra 1/27).
- **Só ajuda se o que saiu é conhecido como "não out."** Descartar cartas desconhecidas do topo não muda a probabilidade esperada de nada.

### Quando ajuda de verdade
1. **Deck pequeno, já no fim do jogo.** Cada carta removida pesa mais.
2. **Efeitos que olham várias cartas do topo.** O Pokégear 3.0 olha 7 cartas atrás de um Apoiador. Menos lixo no deck aumenta a densidade de Apoiadores e a chance de acerto.
3. **Recompra depois de embaralhar a mão.** O Lillie's Determination embaralha a mão de volta e compra 6. Também a disrupção do oponente: Unfair Stamp faz você comprar 2, Special Red Card faz comprar 3. Se o deck tem menos cartas mortas, a mão nova é melhor (F1 fala do mesmo efeito com o N, que fazia recomprar).
4. **Informação, que costuma ser o ganho maior.** A primeira busca no deck mostra **quais cartas estão nos prizes**. Isso muda o plano do jogo (veja o item 2.4).
   - Usar uma busca barata cedo, como o Buddy-Buddy Poffin, para "checar prizes" pode valer mais que o afinamento em si.
5. **Tirar do deck o que só atrapalharia,** como uma Energia que você não vai usar. Ou pôr em jogo um Pokémon que você quer de qualquer jeito.

### Quando é ilusão (erro comum)
- **Usar Ultra Ball "para afinar" sem alvo crítico.** Ela custa **2 cartas da mão**, uma perda real de recursos, e tira só 1 carta do deck. Quase sempre é uma troca ruim.
  - Também gasta uma busca que pode decidir um turno futuro: o deck do projeto tem só 1 Ultra Ball.
- **Gastar busca agora tira a flexibilidade depois.** Uma busca guardada vira **qualquer** carta no turno em que você precisar. Usada cedo, ela só ganhou ~1%.
- **Pôr Pokémon no Banco sem motivo, só para afinar.** Isso cria alvo de Boss's Orders, de contadores no Banco (Phantom Dive, Cursed Blast) e de dano de Estádio (Risky Ruins).
  - Também revela informação ao oponente (F4).
- **Em jogos longos, afinar acelera o deck-out.** Num plano de parede, com Crustle segurando Pokémon ex, as partidas se arrastam. Cada carta comprada à toa encurta o relógio de cartas.
- **Regra para o analista:** afinar é um **bônus de desempate** entre jogadas parecidas, nunca o motivo principal de uma jogada.
  - Pergunte se a jogada se paga sem o afinamento. Se não se paga, provavelmente foi erro.

## 2. Mapa de prizes e corrida de prizes

### 2.1 Conceito
- **Mapa de prizes:** o plano de **quais** Pokémon do oponente você vai nocautear, e em que ordem, para somar 6 prizes.
- **Corrida de prizes:** a comparação entre os **seus** turnos até 6 e os **dele** (F6 para a ideia geral; valores corretos em R §5).
- **Por que importa:** o jogo não é "nocautear o que está na frente". Ele é decidido por quem chega a 6 em menos turnos úteis.

### 2.2 Somas típicas
Os valores são 1 (comum), 2 (ex) e 3 (Mega ex).
- **Mega ex contra Mega ex:** **3 + 3**. Cada lado precisa de 2 nocautes. Quem nocauteia primeiro sem perder o próprio Mega costuma vencer.
- **ex contra ex:** 2 + 2 + 2. São 3 nocautes.
- **Somas mistas:** 3 + 2 + 1, 2 + 2 + 1 + 1 e outras. Pokémon de 1 prize funcionam como "moeda pequena" que pode **atrasar** o oponente um turno inteiro.
  - **Exemplo no deck do projeto:** o oponente precisa de 6. Dois Mega Kangaskhan ex nocauteados já dão 6. Com Crustles de 1 prize na frente, ele precisa de muitos nocautes.
  - Por isso o plano do deck é **expor o mínimo de Mega** e fazer o oponente gastar ataques em 1-prizers.

### 2.3 Quais Pokémon expor
- **Cada Pokémon no Banco é um prize potencial** via Boss's Orders, contadores no Banco ou ataques ao Banco.
  - Banque só o que você vai usar logo ou o que precisa estar lá para evoluir (F4).
- **Pokémon de muitos prizes no Banco são um risco calculado.** A pergunta é se o oponente tem como alcançá-lo agora.
  - Exemplos de alcance: Boss's Orders, Phantom Dive com 6 contadores, Cursed Blast com 13 contadores.
- **"Prize ruim" para o oponente:** forçá-lo a pegar 1 prize quando ele precisava de 2. Exemplo: quando ele tem 2 prizes restantes, ter só 1-prizers ativos e no Banco o obriga a fazer 2 nocautes (F6).
- **Ataques gratuitos:** um Pokémon de suporte com Habilidade de compra, como o Fan Rotom, vira 1 prize de graça se ficar no Banco depois de cumprir a função.
  - Ao revisar, conte quantos prizes "baratos" você deixou disponíveis.

### 2.4 Prizes que você não vê
- **Chance de uma carta estar nos prizes** (F7, conferido):

| Cópias da carta | Ao menos 1 nos prizes | Todas nos prizes |
|---|---|---|
| 1 | 10% | 10% |
| 2 | 19% | 0,8% |
| 3 | 28% | 0,06% |
| 4 | 35% | quase 0 |

- **Por que importa:** com 3 Crustle e 3 Dwebble, há ~28% de chance de pelo menos 1 de cada linha estar nos prizes. O mapa precisa contar com isso.
- **Na primeira busca, anote o que falta.** O app já faz isso. A carta que falta só sai pegando o prize certo.
  - Isso muda **qual** Pokémon do oponente você quer nocautear: o de 2 prizes aumenta a chance de pegar sua carta presa.

### 2.5 Contagem dos dois lados
Em cada turno da revisão, anote quantos prizes faltam a cada lado e quantos **turnos** cada um precisa para chegar a 0, considerando o dano disponível.
- **Atrás na corrida:** precisa de jogadas de risco ou de disrupção. Exemplos: Boss's Orders num 2-prizer ou no Mega, Unfair Stamp, Xerosic's Machinations.
- **À frente:** deve jogar seguro, sem expor prizes nem gastar recursos à toa.
- **Ponto de virada:** o Special Red Card só pode ser jogado se o **oponente de quem joga** tiver 3 prizes ou menos.
  - Quando **você** chega a 3 ou menos, o oponente passa a poder embaralhar a sua mão para o fundo do deck, e você compra 3.
  - Quando **ele** chega a 3 ou menos, você pode fazer o mesmo com ele.
  - Ao se aproximar de 3, gaste a mão no tabuleiro antes.

## 3. Ordem de operações num turno

> **Checklist completa para o deck do projeto, com exceções, em `thinning-sequencia-banco.md` §2.** Decisões de Banco estão no §3 do mesmo arquivo.

**Princípio:** **maximize a informação antes de tomar decisões irreversíveis** (F4). Cada carta comprada ou vista pode mudar a melhor jogada. Por isso a ordem conta.

Ordem de referência, a ser quebrada quando houver motivo:
1. **Habilidades de compra "grátis" primeiro.** O Run Errand, do Mega Kangaskhan ex no Ativo, compra 2. Mais cartas na mão significa decisões melhores depois.
   - **Exceção:** quando a ordem da Habilidade importa. Um efeito que olha o topo deve vir **depois** de embaralhar.
2. **Comprar antes de buscar** (F4). Se você vai jogar um Apoiador de compra, jogue-o **antes** das buscas para a mão (Ultra Ball). A Petrel também é Apoiador e não entra no mesmo turno. Buscas que vão para o tabuleiro (Poffin) podem vir antes, porque afinam a recompra.
   - **Por quê:** a busca escolhe com base na mão. Se você busca primeiro e depois embaralha a mão com Lillie's Determination, a carta buscada volta ao deck.
   - Com Ultra Ball, comprar primeiro evita descartar algo que seria útil.
   - **Exceção:** quando o Apoiador depende do resultado de um Item. Exemplo: Pokégear 3.0 para **achar** o Apoiador. Aí o Item vem primeiro, de propósito.
3. **Itens que mexem no deck antes dos que olham o topo.** Busca embaralha e muda o topo. Ordene para não "queimar" uma informação do topo que você já tinha.
4. **Estádio no momento certo.** Jogue o Estádio quando ele ajuda **neste** turno ou quando tira o do oponente. Ele fica em jogo e o oponente também pode usar.
   - **Exemplo:** o Lumiose City encerra o turno de quem usa a busca dele. Isso pesa diferente para cada lado.
   - O Team Rocket's Watchtower desliga as Habilidades de Pokémon Incolor **dos dois lados**. Isso inclui o Run Errand do próprio Kangaskhan.
5. **Energia o mais tarde possível** (F4). Ela não volta, e a compra pode revelar um atacante melhor. Ligar tarde também esconde do oponente qual será o atacante.
   - **Exceção:** quando a Energia é custo de algo que você vai fazer neste turno, ou quando ligar cedo ameaça o oponente de forma útil.
6. **Recuo e troca por último,** antes do ataque. Assim você decide com a mão completa.
7. **Atacar ou passar.**

**Guardar recursos ou usar cedo.** Use um recurso agora se ele **muda o resultado deste turno** (nocaute, armar o próximo nocaute, evitar perder). Caso contrário, há bons motivos para guardar:
- O valor da carta cresce com a informação. Um Boss's Orders guardado ameaça todo o Banco do oponente.
- Ele fica protegido da disrupção que **afeta o deck**.
- **Mas atenção:** a disrupção de **mão** pune quem guarda. Unfair Stamp, Xerosic's Machinations (deixa o oponente com 3 cartas) e Eri (descarta até 2 Itens) atingem justamente a mão.
- Contra decks que jogam isso, **jogue cartas para o tabuleiro** antes do turno de risco. Por exemplo, ligue a Ferramenta ou deixe no Banco o Pokémon que você usaria no próximo turno.
- O Unfair Stamp só pode ser jogado depois que o oponente perdeu um Pokémon no turno anterior. Então o risco aumenta **logo depois de você nocautear**.

## 4. Gestão de recursos: tempo contra valor

- **Recursos finitos:** cartas de busca, Boss's Orders, Switch, cura (Jumbo Ice Cream, Tasty Rice Ball), Energia especial e Apoiadores.
  - Na revisão, liste quantos de cada já saíram e quantos sobraram a cada turno. Ficar sem Boss's Orders no turno decisivo é um vazamento clássico.
- **Valor:** quantas cartas, prizes ou turnos uma jogada gera. **Tempo:** quantos turnos ela custa ou economiza.
  - **Exemplo:** curar um Mega Kangaskhan ex com Jumbo Ice Cream "vale" se o oponente precisar de **um turno a mais** para nocauteá-lo. Se ele nocauteia de qualquer jeito, a cura não ganhou nada.
- **Não gaste no Ativo energia que vai se perder** (F1: não concentre tudo num Pokémon só). Distribuir reduz o estrago de um único nocaute.
- **Switch e recuo:** trocar um Pokémon com dano e Energia para o Banco preserva a Energia e tira prizes da frente.
  - Mas um Pokémon com dano no Banco vira alvo de Boss's Orders.
  - O custo de recuo do Kangaskhan e do Crustle é 3. Switch e Zinnia's Trust valem mais nesse deck do que em decks com Pokémon de recuo 1.
- **Jogada sem saída** (F1): uma jogada que não ganha nada e abre uma resposta boa para o oponente.
  - **Exemplo:** nocautear um 1-prizer do Banco **habilita** o Unfair Stamp ou a busca dele, sem avançar o seu mapa de prizes.
- **Tempo de relógio, no Bo3:** jogadas longas e repetitivas (procurar no deck, ciclos de cura) custam minutos. Num Bo3 de 50 minutos, um jogo 1 lento pode tirar o jogo 3 inteiro.
  - O analista deve comparar o ritmo das partidas perdidas por tempo (R §8).

## 5. Jogar ao redor do oponente, informação oculta e dedução

### Informação disponível
- **Pública:** a lista de arquétipos, o descarte dele, o tabuleiro, as cartas reveladas, o tamanho da mão, os prizes restantes e quantas vezes ele buscou.
- **Dedutível** (F5):
  - **Contagem:** um deck que roda 4 Boss's Orders e já usou 3 tem no máximo 1. Ele pode estar nos prizes, ~10% sozinho.
  - **Comportamento:** se ele não usou um Apoiador num turno em que claramente queria, provavelmente não tinha.
  - **Busca seletiva:** o que ele busca revela o plano do próximo turno.

### Jogar ao redor de Boss's Orders
Pergunte o que acontece se o oponente tiver o Boss.
- Se a resposta for "eu perco", jogue ao redor: não banque o 3-prizer, mantenha um 1-prizer como único alvo ou deixe o Pokémon com dano fora do alcance.
- **Mas jogar ao redor custa tempo ou dano.** A escolha certa compara:
  - a chance de ele ter a carta;
  - o quanto você perde se ele tiver;
  - o quanto você perde jogando ao redor.
- **O F5 dá o caso típico:** ele tem 2 prizes e mão pequena, e o seu 2-prizer está no Banco. A jogada rápida vence se ele não tiver Boss. A defensiva vence mais devagar, mas sobrevive se tiver.
- **O analista deve estimar as duas chances.** Não basta olhar se ele tinha.

### Travas de Item e disrupção de mão
- Contra Eri, Xerosic's Machinations e Unfair Stamp, **jogue os Itens no turno em que pode**, sem acumular. Antecipe Ferramentas e Energia.
- Contra efeitos que **desligam Habilidades** (como o Watchtower para Pokémon Incolor), não dependa só da Habilidade de compra. Tenha um Apoiador de compra disponível.
- **Escolher o Ativo como jogada de disrupção:** um Crustle no Ativo contra um deck que só ataca com Pokémon ex obriga o oponente a ter uma resposta. As respostas possíveis são Boss, Switch, um atacante sem regra de ex ou contadores.
  - O analista deve verificar **se** o oponente tinha resposta. Se tinha, o bloqueio não ganhou tempo.

### Negar informação
- Faça escolhas que obriguem o oponente a decidir **antes** de você revelar recursos (F4). Exemplo: forçar uma troca antes de ligar a Ferramenta.
- Não revele a mão sem necessidade. O tamanho da mão já é público. O conteúdo, não.

## 6. Avaliar decisões sem olhar o resultado

### Decisão contra resultado
- **"Resulting"** (F10): julgar uma jogada pelo resultado. Uma jogada com 70% de vitória que perdeu continua certa. Uma com 30% que ganhou continua errada.
  - Num jogo com moedas (Rapid-Fire Combo joga moedas até dar coroa), embaralhamento e prizes ocultos, o resultado de **uma** partida diz pouco.
- **Viés retrospectivo** (F11): depois de saber o que estava na mão ou nos prizes do oponente, a jogada certa "parece óbvia".
  - **Regra:** avalie com a informação disponível **no momento da decisão**. A informação revelada depois serve só para calibrar estimativas futuras.
- **Expectativa:** compare linhas pela chance de vencer o **jogo**, e não por prizes, cartas ou dano no turno.
  - Na prática: para cada alternativa, liste os cenários (o oponente tem ou não Boss, a moeda dá cara ou não), dê uma probabilidade grosseira e veja qual linha vence mais.
  - Se a diferença for pequena, foi uma decisão difícil, não um erro.
- **A sorte é a última explicação** (F1, F8). Antes de culpar a sorte, verifique três coisas:
  1. A lista poderia ter reduzido o risco?
  2. Uma ordem diferente teria aumentado as chances?
  3. O risco assumido era necessário?

### Como jogadores fortes revisam partidas
1. **Revisar depois, com distância.** Assistir à gravação ou ao log mais tarde reduz o viés de quem acabou de jogar (F2).
2. **Escolher 3 a 5 pontos críticos por partida,** sem comentar cada carta. Para cada um, escreva:
   - as alternativas reais;
   - o que se sabia no momento;
   - qual linha era melhor e por quê (F8).
3. **Separar o tipo de erro** (F2):
   - **Técnico:** esqueceu a Energia, o Run Errand ou a Habilidade, ou errou a conta de dano. É rápido de corrigir com hábitos e checklist.
   - **De desenvolvimento:** não planejou turnos à frente, ignorou a corrida de prizes, comprometeu-se demais com um Pokémon, distribuiu mal o dano ou esqueceu as cartas nos prizes.
   - **Psicológico:** cansaço, tilt, pressa no fim do relógio.
4. **Revisar também as vitórias** (F9). Erros que não foram punidos se repetem.
5. **Manter um registro de padrões** (F8). Se o mesmo erro aparece em várias partidas, ele vira prioridade de treino. Exemplos: "bancou o 3-prizer sem necessidade" ou "usou Ultra Ball sem alvo".
6. **Pedir revisão a alguém mais forte** e aceitar a crítica (F2).
7. **Amostra pequena engana.** Uma carta "nunca usada" em 3 partidas pode ser acaso. Em 15 partidas, isso já é evidência para cartas que aparecem com frequência. Para uma carta situacional de 1 cópia, ainda sobra 6,5% de chance de ser acaso. Veja a conta e os níveis de evidência em `estatistica.md` §5.
   - Dê sempre um nível de confiança à conclusão.

### Checklist do analista para cada ponto crítico
- **O que cada lado sabia e quantos prizes faltavam** a cada um, com o número de turnos até 0.
- **Recursos restantes** dos dois lados: busca, Boss's Orders, Switch, cura, Apoiadores e o que já foi para o descarte.
- **Jogadas legais disponíveis,** conferidas em `regras.md`. Por exemplo:
  - quem jogou primeiro não ataca nem usa Apoiador no turno 1;
  - contadores de dano atravessam o Crustle.
- **Melhor linha esperada,** ao lado da linha jogada e da diferença estimada de chance de vitória.
- **Classificação:** erro, decisão difícil, ou jogada certa com resultado ruim.
