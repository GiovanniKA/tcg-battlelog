# DESIGN — Professor de Bolso

Como o site parece, fala e se comporta. Tokens e estilos: [tcghelper/site/escuro.css](tcghelper/site/escuro.css) (temas e telas) sobre [tcghelper/site/app.css](tcghelper/site/app.css) (base, topo e abas).
Base: Apple Human Interface Guidelines (era Liquid Glass). O ponto de partida foi o sistema do Collé ([docs/design/colle-DESIGN.md](docs/design/colle-DESIGN.md)), mas este projeto é independente e tem identidade própria.

## Direção do redesenho (decidida em 2026-11-17)
O visual descrito nas seções abaixo foi reprovado ("ideia boa, execução péssima") e está sendo refeito por etapas. O que já está decidido:

- **Só tema escuro.** Um tema só, bem acabado.
- **Mesa organizada como a do Pokémon TCG Live:** Ativo no centro, Banco atrás, prizes de um lado, deck e descarte do outro, mão embaixo.
- **Arte real das cartas,** buscada na internet e guardada em `dados/cartas/` (fora do Git). O verso é desenho próprio.
- **Mascote:** o antigo (carta de óculos e capelo) saiu; cada time tem o seu (ver "Times" abaixo).
- **Dois temas, um por time:** B "Elétrico" (azul-noite, acento amarelo) e C "Framboesa" (ameixa, acento rosa). O A (verde-lima) saiu.
- **Personalidade própria, para não parecer o Duolingo:** títulos em itálico pesado e caixa alta; cantos cortados em vez de bolhas; brilho "foil" de carta rara nos destaques (veredito, treino do dia, passo feito); prizes como medidor de progresso; a trilha como fileiras de cartas; silhuetas dos Pokémon da partida ao fundo.
- **Times (decididos em 2026-11-17):** o usuário escolhe um de dois times rivais; o time define o tema, o mascote e o líder (quem ensina). Tudo original: nada de Pokémon, Treinadores ou equipes oficiais.
  - **Time Faísca** (tema B, azul-noite e amarelo): estilo de pressão e velocidade. Mascote: uma moeda de cara ou coroa elétrica, com rosto.
  - **Time Aurora** (tema C, ameixa e rosa): estilo de paciência, leitura do oponente e controle. Mascote: um dado de dano, com rosto.
  - **O estilo do líder só aparece quando não há caminho 100% certo.** Se a jogada tem resposta clara, os dois líderes dizem a mesma coisa. Quando o conselho marca a decisão como discutível (mais de uma linha razoável), o líder comenta pelo estilo do time ("o Faísca iria de..."). O veredito e o gabarito nunca mudam com o time.
  - **Placar semanal:** o XP da semana conta para o seu time contra o rival. Como o site tem um jogador só, o rival é simulado (proposta: a meta do rival é o seu XP da semana anterior, ou seja, você disputa contra você mesmo).
  - **Escolha:** tela de boas-vindas na primeira abertura (os dois líderes lado a lado) e troca livre depois, num item de ajustes no topo.
  - **Desenho:** mascotes e líderes começam como esboços simples em SVG (feitos pelo Claude, no repositório). A arte final vem depois, do dono ou de um ilustrador.
- **Descartes clicáveis:** o seu e o do oponente abrem a lista de cartas.
- **Impressão das cartas:** vale a coleção anotada em `cartas/<nome>.md` (o Crustle do deck é o de Grama, DRI).
- **Referências aprovadas:** Duolingo, Chess.com, TCG Live e Pocket, Hearthstone, Balatro, Limitless, Untapped, Apple Sports. **Reprovadas:** Lichess, Brilliant, Chessable, Dr. Wolf, Marvel Snap, Runeterra, Magic Arena (sóbrio demais, didático sem personalidade ou mesa carregada). Quadro em [docs/design/referencias/index.html](docs/design/referencias/index.html).
- **Processo:** maquete aprovada antes de qualquer código do site. Maquetes em `web/maquetes/`.
- **Aplicado no site em 2026-11-19,** tela por tela (Treino → Trilha e Lição → Início e boas-vindas → Relatório), cada uma aprovada pelo dono.

## 1. Essência
- **O que é:** um professor de Pokémon TCG que ensina com as partidas do próprio jogador, com cara de jogo de cartas e não de app de idiomas.
- **Times:** o jogador escolhe Faísca ou Aurora (seção acima). O time define o tema, o líder que fala em cada tela e o mascote do veredito e do placar da semana.
- **Conteúdo primeiro:** o turno, a regra e a carta vêm antes de qualquer enfeite. Nada de logo, nome ou personagem oficial da Pokémon; as cartas mostram a arte real (cache local) e, sem ela, uma carta desenhada pelo servidor com nome e tipo.
- **Sem hindsight também no visual:** o treino só mostra o que o jogador sabia no início do turno; o gabarito e os ramos de uma busca só chegam depois da resposta; o sorteio de uma busca é uma simulação entre as cartas desconhecidas, e a tela diz isso.

## 2. Cor e tema
Só tema escuro. Os tokens ficam em [tcghelper/site/escuro.css](tcghelper/site/escuro.css), por time, e valem também dentro de um elemento com a classe do time (os cartões da boas-vindas, o rival no placar).

| Token | Faísca (`.tema-b`) | Aurora (`.tema-c`) | Papel |
|---|---|---|---|
| `--f-fundo` / `--f-bloco` / `--f-bloco-2` | #070b16 / #111829 / #1a2340 | #130f18 / #211a29 / #2f2439 | tela, blocos, campos |
| `--f-texto` / `--f-apoio` | #f2f5ff / #93a0c4 | #fbf4fa / #b9a8be | texto e apoio |
| `--f-acento` / `--f-sobre-acento` | #ffd60a / #171200 | #ff5c93 / #2b0412 | ação principal, selos, títulos de destaque |
| `--f-acento-2` | #3d8bff | #ffb23e | segundo tom: o porquê, as buscas, perguntas |
| `--feltro` / `--feltro-luz` | #0c142c / #1b2d63 | #25142b / #4b2552 | a mesa |
| `--f-certo` / `--f-erro` | #3ddc84 / #ff6b6b | iguais | alternativa certa, feito errado, derrota |

- **Foil** (`--foil`): degradê de carta rara só nos destaques (veredito, treino do dia, passo feito, cartão do time).
- **Um botão principal por bloco,** no acento. Os outros usam `--f-bloco-2`.
- **Cor nunca sozinha:** vitória e derrota têm V/D; certo e errado têm rótulo ("Melhor linha", "Sua linha").

## 3. Tipografia
Fonte do sistema. Títulos e rótulos em itálico pesado (900) e caixa alta; corpo em peso normal, 15 a 17 px; números tabulares. Rótulos de seção: 12 px, 800, caixa alta, espaçados, na cor do acento (`.sobre-tr`).

## 4. Forma e componentes
- **Cantos cortados** (clip-path) em blocos, botões e abas, no lugar de cantos arredondados. A carta mantém a proporção real (63×88).
- **Topo:** marca em itálico, abas cortadas (a atual no acento), sequência, XP, botão do time (mascote) e idioma. No celular as abas ficam numa barra no rodapé. No treino o topo some e o treino tem o seu.
- **Fala do líder** (`.tr-fala`): rosto recortado e balão com o nome. Aparece no topo de cada tela.
- **Treino:** mesa como a do TCG Live (oponente em cima, Estádio no meio, você embaixo, mão em leque), prizes e pilhas nas laterais, "Também em jogo" para Energias e Ferramentas (o log não diz onde estão presas). Tamanho ajustável de 100% a 160%. Descarte abre tocando na pilha. Mouse sobre a carta amplia; o "i" abre a carta grande com "O professor explica" (resumo de `cartas/<nome>.md`). Na resposta, veredito em foil com o mascote, a melhor linha, o porquê e os ramos das buscas com a chance de cada um.
- **Trilha:** cada lição é uma fileira de cartas (ler a lição, depois os treinos); feito em foil com visto, o próximo passo aceso.
- **Lição:** regra grande com a exceção separada, depois "Onde", "Feito" × "Alternativa" lado a lado, "Por quê" e o resto do relatório.
- **Início:** treino do dia em foil com cartas da mão, partidas com a carta do oponente e os prizes em pontos, placar da semana (seu XP desta semana contra o da semana passada), placar, registro do log e padrões.
- **Boas-vindas:** os dois times lado a lado (VS) e um exemplo de como cada líder comenta.
- **Relatório:** veredito, lições com "Treinar" e "Ler", perguntas e exercício abertos, o resto recolhido.

## 5. Voz
Claro, direto, de treinador. Botões começam com verbo. Títulos curtos. Interface em português e inglês; nomes de carta sempre em inglês; lições e treinos do conselho só em português por enquanto.

## 6. Movimento
Só o necessário: brilho lento do foil, carta que sobe ao passar o mouse, passo da trilha que sobe. Com "Reduzir movimento", tudo para.

## 7. Acessibilidade (critério de pronto)
- Teclado com foco visível no acento; o título recebe o foco ao trocar de tela; regiões `status`/`alert` no treino e no registro.
- Cartas jogáveis são botões com rótulo ("Jogar Pokégear 3.0"); cartas decorativas ficam fora do leitor de tela.
- Sem estouro horizontal de 320 a 1440 px (conferido no navegador em 2026-11-19, tela por tela).
- **Zoom de 200%** (janela de 640 px): sem estouro em nenhuma das seis telas (2026-11-19).
- **Contraste:** `tests/test_contraste.py` lê os tokens dos dois temas e exige 4,5:1 em todo par texto/fundo; todos passam.
- **Leitor de tela** (árvore de acessibilidade, 2026-11-19): toda tela tem um h1; todo botão e link tem nome; imagens têm alt ou ficam fora da árvore. O título do treino fica só para o leitor; a "Sua linha" é um grupo com rótulo.
- Pendente: teste com VoiceOver de verdade, de ponta a ponta.

## 8. Desvios conscientes
- **Só tema escuro:** decisão do redesenho; o site não segue o claro do aparelho.
- **Caixa alta e itálico nos títulos:** personalidade de jogo de cartas, contra a caixa de frase da HIG.
- **Imagens das cartas** vêm de um CDN público na primeira vez e ficam em `dados/cartas/` (fora do Git). A página só fala com o próprio servidor (CSP `'self'`).
