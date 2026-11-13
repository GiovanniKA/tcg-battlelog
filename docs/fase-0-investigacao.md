# Fase 0 — Investigação

Data: 2026-11-11. Base: um Battle Log real ([amostra](../amostras/logs/2026-11-11_vs-alakazam_derrota.txt)) e os arquivos do Pokémon TCG Live instalados neste Mac.

## Resumo

| Pergunta (seção 11 do PROJETO.md) | Resposta |
|---|---|
| O cliente grava arquivo local com a partida? | **Não.** Caminho A descartado. |
| O Battle Log basta para reconstruir a partida? | **Quase.** Bom para M1 e M2. Insuficiente sozinho para a dedução de prizes do M3. |
| O que os termos de uso dizem? | Proíbem software de terceiros que **modifique ou automatize** o jogo e **engenharia reversa**. Caminho C descartado. Ler a tela (caminho B) não é citado; é zona cinzenta. |
| Como identificar o deck do oponente? | Pelos Pokémon que ele joga/revela. Nesta amostra: Alakazam + Dudunsparce (Abra, Kadabra, Alakazam, Dunsparce, Dudunsparce, Fan Rotom, Pikipek). |

**Decisão:** a captura começa por **colar o Battle Log** (já previsto na arquitetura). O ao vivo (Fase 4) vai pelo caminho B, captura de tela, sem tocar no cliente.

## Arquivos locais do cliente

- `~/Library/Logs/pokemon/Pokemon TCG Live/Player.log` (e `Player-prev.log`): log do Unity. Atualizado durante a partida, mas só contém avisos de scripts de debug ausentes, descarregamento de assets e exceções. Zero nomes de cartas ou jogadores.
- `~/Library/Application Support/com.pokemon.pokemontcgl/Game*.log`: um arquivo por sessão, só com stack traces de exceções.
- `.../unsaved-deckinfo.json`: vazio (`[]`).
- `~/Library/Caches/com.pokemon.pokemontcgl/`: cache de assets (~3.900 itens).
- `tou_en.txt` na mesma pasta: cópia local dos Termos de Uso (versão de out/2021), fonte da linha sobre termos acima.

### Teste com partida em andamento (2026-11-11)
Listei tudo o que mudou no disco durante uma partida (mirror de Crustle):
- `Player.log` cresceu, mas só com mensagens do Unity.
- `~/Library/Caches/com.pokemon.pokemontcgl/<código>/__info` é marcado quando a arte de uma carta é carregada (ex.: `me6_en_067` = coleção + número). Também aparecem itens do avatar (`eyes_m_...`, `shoe_m_...`). Não diz de quem é a carta, quantas cópias, nem o evento. Não serve para rastrear.
- Nada mais do jogo mudou. **Caminho A confirmado como inviável.**

## Formato do Battle Log

### Estrutura
- Blocos separados por linha em branco. Cabeçalhos: `Setup` e `<jogador>'s Turn`. Não há número de turno: conta-se pelos cabeçalhos.
- Linha de evento: `<jogador> <verbo> ...`. Sub-linhas com `- ` detalham o efeito; listas de cartas vêm em `   • A, B, C`.
- Fim: `Knocked Out with no Benched Pokémon. <jogador> wins.` (outras condições de vitória ainda não vistas).

### Eventos vistos
| Padrão | Exemplo |
|---|---|
| Moeda e ordem | `X won the coin toss.` / `X decided to go first.` |
| Mão inicial | `X drew 7 cards for the opening hand.` (a **minha** vem listada) |
| Compra do turno | eu: `GiovanniKA drew Crustle.` / oponente: `drew a card.` |
| Jogar Básico | `played Dwebble to the Active Spot.` / `to the Bench.` |
| Treinador | `played Boss's Orders.` / Estádio: `played Battle Cage to the Stadium spot.` |
| Energia | `attached Mist Energy to Dwebble on the Bench.` |
| Evolução | `evolved Abra to Kadabra on the Bench.` |
| Habilidade / ataque | `X's Kadabra used Psychic Draw.` / `used Assault Landing on Y's Dwebble for 70 damage.` |
| Dano | bloco `Damage breakdown` com base e total |
| Nocaute e prize | `was Knocked Out!` → `took a Prize card.` → `A card was added to X's hand.` |
| Troca de Ativo | `X's Dwebble is now in the Active Spot.` |

### Armadilhas para o parser
1. **"drew" significa duas coisas.** Compra do topo (`drew a card`) e busca no deck (`- drew 2 cards and played them to the Bench`, `- drew Dudunsparce` sob Poké Pad). A diferença está no contexto: sub-linha sob uma carta = busca. Para probabilidade isso importa (busca remove cartas conhecidas do deck).
2. **Efeitos implícitos.** `Dwebble used Ascension` → `evolved Dwebble to Crustle`: o log não diz que o Crustle veio do deck. O parser precisa saber o que cada ataque/habilidade faz.
3. **Dono errado no log.** `Oponente1 put 26 damage counters on Oponente1's Crustle` (o Crustle era meu). Não confiar no possessivo dessa linha; usar o estado do tabuleiro.
4. **Instâncias com mesmo nome.** `GiovanniKA's Dwebble was switched with GiovanniKA's Dwebble`. O parser precisa rastrear cada Pokémon pela posição, não pelo nome.
5. **Apóstrofo curvo.** `GiovanniKA’s` (U+2019) aparece na linha de ataque; o resto usa `'`. Normalizar antes de casar padrões.
6. **Energia básica com prefixo.** `Basic Psychic Energy` no log vs. `Psychic Energy` nas listas.
7. **Habilidade aparece como "played".** `Oponente1 played Dudunsparce.` é o uso da habilidade de um Dudunsparce em jogo, não uma carta saindo da mão. O mesmo vale para Estádio: `GiovanniKA played Team Rocket's Factory.` logo depois de colocá-lo em jogo. O parser ignora "played X." quando X já está em jogo do lado do jogador.
8. **Busca que não acha nada.** Pokégear 3.0 sem Apoiador aparece só como `- GiovanniKA shuffled their deck.`
9. **Dono errado também na Spiky Energy:** `Oponente6 put 2 damage counters on GiovanniKA's Iron Thorns ex`.
10. **Estádio Lendário (DLR) em duas metades:** `X attached Legendary Pyroduct to Legendary Pyroduct.` junta as metades, depois `X played Legendary Pyroduct to the Stadium spot.`. São 2 cartas saindo da mão. O `estado.py` hoje conta 1; se o jogador usar um Estádio Lendário, é preciso tratar.
11. **Cabeçalho de turno numerado em logs antigos:** `Turn # 1 - Fulano's Turn` (já tratado).
12. **Iono (a conferir):** segundo outro projeto, o log mostra a compra duas vezes para o mesmo jogador. Ainda não temos log com Iono.
13. **Apóstrofo dentro do nome da carta.** `Oponente9's Hop's Zacian ex used ...`. O parser separa pelo nome do jogador, não pelo primeiro `'s`.

### Mulligan (2ª amostra)
```
GiovanniKA took a mulligan.
- Cards revealed from Mulligan 1
   • Hilda, Switch, Growing Grass Energy, ...
```
- A mão revelada no mulligan é pública (aparece a do oponente também).
- **A nova mão depois do mulligan não aparece no log.** Só se sabe o Pokémon que foi para o Ativo/Banco. Nesse caso a mão inicial fica como desconhecida.
- Compra extra pelo mulligan do outro: `X drew 1 more card because Y took at least 1 mulligan.` seguido de `- X drew a card.` (ou o nome da carta, se X for eu).

### O que o log NÃO mostra
- **Os prizes que sobram.** Os que **eu pego** vêm nomeados (`Hilda was added to GiovanniKA's hand.`, após `GiovanniKA took 2 Prize cards.`); os do oponente aparecem só como `A card was added to ...`.
- **O conteúdo do deck quando eu busco.** Só aparece o que escolhi. Logo, a dedução de prizes do M3 não sai do log: o log só dá "deck + prizes" juntos. Precisa de entrada manual (protótipo) ou captura de tela da busca (Fase 4).
- Horário e cronômetro. Duração só em turnos.
- Compras e mão do oponente (correto: é informação oculta).

### Desistência
`Opponent conceded. GiovanniKA wins.` ("Opponent" é o outro jogador, do ponto de vista de quem copiou o log).

### Ainda não visto (precisa de mais amostras)
- Vitória pegando o último prize, eu desistindo, vitória por deck-out, desistência, derrota por tempo, Bo3.
- Busca minha com carta nomeada (ex.: Ultra Ball, Buddy-Buddy Poffin).
- Log de outro idioma do cliente.

## Validação com a amostra

O que um parser deve extrair desta partida:

| Campo | Valor |
|---|---|
| Oponente | Oponente1, Alakazam / Dudunsparce |
| Quem começou | Oponente (eu fui segundo) |
| Resultado | Derrota, sem Pokémon no Banco |
| Prizes | Eu 0 × 2 oponente |
| Turnos | 5 (3 do oponente, 2 meus) |
| Cartas que joguei | Dwebble ×2, Mist Energy, Growing Grass Energy, Boss's Orders |
| Mão no fim | Jumbo Ice Cream ×2, Spiky Energy, Crustle |
| Cartas no deck no fim | 44 (60 − 7 mão − 6 prizes − 2 compras − 1 Crustle da Ascension) |

## Próximos passos

1. Juntar mais logs (cada caso da lista "ainda não visto") em `amostras/logs/`.
2. Escolher linguagem e framework (pergunta em aberto do PROJETO.md).
3. Fase 1: parser + histórico, usando estas amostras como testes.
