# Pesquisa: ferramentas parecidas e como capturam dados

Data: 2026-11-11.

## O que existe

| Ferramenta | Como captura | Ao vivo? | Observação |
|---|---|---|---|
| [PTCGL Prize Tracker](https://inevitable2002.itch.io/ptcgl-prize-tracker) | Mod injetado no cliente (Windows) | Sim, só prizes ao buscar o deck | Quebrou na atualização de nov/2025 e precisou de correção. Viola os termos (mods). |
| DeckProf | Colar o Battle Log depois da partida | Não | Mesmo modelo do nosso registro. |
| VS Log, PokeDuel (iPhone) | Digitação manual | Não | Só resultado. |
| [pokedata.ovh](https://pokedata.ovh) | Lista do deck | Não | Simula mãos iniciais e prizes (probabilidade). |
| [TCG-AR](https://www.bulbagarden.net/threads/tcg-ar-a-free-pokemon-tcg-augmented-reality-overlay-for-streamers.311014/) | Visão computacional em câmera | Sim | Mesa física, para streamers. Código aberto (ULiège). |
| [Projeto Stanford CS231n](https://cs231n.stanford.edu/2024/papers/real-time-pokemon-card-detection-from-tournament-footage.pdf) | Visão computacional em vídeo de torneio | Sim | Protótipo acadêmico. |
| Overlay Pokémon da Muxy (Twitch) | Não informado | Sim | Para espectadores de transmissões oficiais. |

Não achei nenhum repositório público que faça parser do Battle Log do Live nem rastreamento ao vivo sem mod.

## Como outros jogos resolvem
- **Hearthstone Deck Tracker, Untapped (Marvel Snap), MTG Arena:** leem um log de texto que o **próprio jogo** grava no disco com os eventos da partida (no Arena, a opção "Detailed Logs"). O Live não grava esse log (testado na [Fase 0](fase-0-investigacao.md)).

## Achado principal
A [carta da equipe do Live de fev/2024](https://community.pokemon.com/en-us/discussion/9496/letter-to-the-community-feb-20-2024) diz que o Battle Log permite **revisar as ações durante a partida**; só a exportação (copiar) fica na tela de resultado. Se esse painel abre no meio do jogo, dá para ler o texto dele na tela com o OCR nativo do macOS e mandar para o parser que já temos. Isso é bem mais simples e confiável que reconhecer cartas pela imagem.

A confirmar no cliente: o painel abre durante a partida? Mostra o texto inteiro ou só os últimos eventos?

## Teste: OCR do painel durante a partida (2026-11-11)

Confirmado: o painel abre durante a partida, com as mesmas frases do log exportado, a mais recente no topo e um cabeçalho por turno com o número do turno. Rodei o OCR nativo do macOS (Vision) num print do painel aberto:

```
Oponente13's Turn
Oponente13 played Crispin.
Oponente13's Flareon ex is now in the Active Spot.
Oponente13 retreated Mega Kangaskhan e3 to the
Bench.
Oponente13 played Wellspring Mask Ogerpon ex
to the Bench.
Oponente13 played Tera Orb.
Oponente13 played latias ex to the Bench.
Oponente13 played Ultra Ball.
Oponente13 played Hoothoot to the Bench.
```

- Acertou praticamente tudo. Erros: o ícone "ex" lido como `e3` e uma maiúscula perdida (`latias`). Dá para corrigir comparando com a lista de nomes de cartas.
- Frases quebradas em duas linhas: juntar até achar o ponto final.
- **Limitação:** os detalhes (buscas, cartas compradas pela Lillie's, dano) ficam recolhidos atrás de uma setinha. Abrir exigiria clicar, e o app não deve automatizar cliques no jogo. As linhas principais (jogar, ligar energia, evoluir, atacar, nocaute, compra do turno) ficam visíveis.
- O painel precisa ficar aberto e cobre a lateral direita da mesa.
- Velocidade: ~1,7 s por print da tela inteira (programa já compilado). Recortando só o painel deve cair; a medir.
