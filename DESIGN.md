# DESIGN — Professor de Bolso

Como o site parece, fala e se comporta. Tokens e estilos: [tcghelper/site/app.css](tcghelper/site/app.css).
Base: Apple Human Interface Guidelines (era Liquid Glass). O ponto de partida foi o sistema do Collé ([docs/design/colle-DESIGN.md](docs/design/colle-DESIGN.md)), mas este projeto é independente e tem identidade própria.

## Direção do redesenho (decidida em 2026-11-17)
O visual descrito nas seções abaixo foi reprovado ("ideia boa, execução péssima") e está sendo refeito por etapas. O que já está decidido:

- **Só tema escuro.** Um tema só, bem acabado.
- **Mesa organizada como a do Pokémon TCG Live:** Ativo no centro, Banco atrás, prizes de um lado, deck e descarte do outro, mão embaixo.
- **Arte real das cartas,** buscada na internet e guardada em `dados/cartas/` (fora do Git). O verso é desenho próprio.
- **Mascote:** tirado das maquetes v1, mas volta como mascote de TIME (ver "Times" abaixo).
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

As seções seguintes descrevem o site como está hoje e serão reescritas quando a maquete for aprovada.

## 0. Três referências
- **Duolingo e Chess.com** para o que é exercício e lição (treino, trilha, página de lição): uma tarefa por tela, progresso no topo, ação fixa ao alcance do polegar, retorno imediato em verde ou vermelho, caminho de nós, um personagem que explica.
- **Apple (HIG)** para o resto (Início, Relatório, navegação, listas, tipografia, cores do sistema).
- Nada é copiado: mascote, cartas, cores e textos são próprios.

## 1. Essência
- **O que é:** um professor de Pokémon TCG que ensina com as partidas do próprio jogador.
- **Identidade própria:**
  - **acento índigo**, só no que se toca ou está escolhido;
  - **a mesa do treino:** um tapete índigo pontilhado, com o oponente em cima, você embaixo e a mão no rodapé, como no jogo. O jogador monta a linha tocando nas cartas, na ordem;
  - **cartas desenhadas:** proporção real (63×88), nome, uma janela na cor do tipo com um desenho próprio em traço (pata, pessoa, sacola, engrenagem, arena, raio) e o tipo por extenso. O verso tem listras em diagonal. Nenhuma arte oficial.
  - **o professor:** mascote próprio, uma carta de óculos e capelo. Ele apresenta o turno no treino, dá a dica e enuncia a regra na lição. Três humores: normal, feliz (acerto) e pensativo (erro).
- **Regra de marca:** o conteúdo (o turno, a lição) vem primeiro. Nada de logo, nome ou personagem oficial da Pokémon; o ícone é uma carta em branco com um visto.
- **Sem hindsight também no visual:** o treino só mostra o que o jogador sabia no início do turno, e o gabarito só chega do servidor depois da resposta.

## 2. Cor
Toda cor tem 4 versões (claro, escuro e as duas com "Aumentar contraste"). O site segue o aparelho; não há seletor de tema.

| Token | Papel | Claro | Escuro |
|---|---|---|---|
| `--texto` | Texto principal | #000000 | #FFFFFF |
| `--secundario` | Texto de apoio | #5C5C61 | #A1A1A8 |
| `--fundo` | A tela | #F2F2F7 | #000000 |
| `--grupo` | Blocos sobre a tela | #FFFFFF | #1C1C1E |
| `--campo` | Campos e a mesa, dentro de um bloco | #F2F2F7 | #2C2C2E |
| `--acento` / `--sobre-acento` | Ação principal, aba escolhida, links | #4B44C8 / #FFFFFF | #A09BFF / #0B0A2A |
| `--acento-fundo` | Bloco de destaque (lição do dia) | #ECEBFB | #1D1B3D |
| `--certo` / `--certo-fundo` | Acerto, vitória | #1A6E2F / #E3F4E7 | #30D158 / #0F2A17 |
| `--errado` / `--errado-fundo` | Erro, derrota | #B3261E / #FDECEB | #FF6961 / #3A1512 |

- **Cor por tipo de carta** (janela da carta e ponto das fichas; o tipo também vem escrito): Pokémon #E67700, Apoiador #D6336C, Item #1C7ED6, Ferramenta #7048E8, Estádio #2F9E44, Energia #0B7285. A mesa (#2A2769) e as cartas têm as mesmas cores no claro e no escuro, porque são uma ilustração.
- **Vida:** fundo da tela pontilhado, lição do dia num campo cheio de acento com três cartas viradas no canto, barra verde e vermelha no placar, um tom por unidade da trilha, chama e estrela coloridas no topo.
- **Um botão de acento cheio por tela,** na ação mais provável. Os outros são secundários (preenchimento + texto em acento).
- **Cor nunca sozinha:** vitória e derrota vêm com a palavra; certo e errado, com ícone e etiqueta ("Melhor linha", "Sua resposta").
- **Contraste** (WCAG, calculado por script em 2026-11-13): todo par texto/fundo tem 4,5:1 ou mais nos 4 modos. O menor é o placeholder no campo (4,7:1 no claro).

## 3. Tipografia
- Fonte do sistema, uma família só. Nenhum arquivo de fonte.
- Escala do iPhone em `rem`: título grande 34, título de bloco 22, subtítulo 20, corpo 17, apoio 15, nota 13, legenda 12, mínimo 11.
- Pesos: regular, medium, semibold e bold. Números tabulares.

## 4. Espaço, forma e camadas
- Espaços múltiplos de 4. Margem lateral de 16, 24 e 40 px conforme a largura.
- Raios concêntricos: bloco 20 → interno 12 (20 − 8); controle 10; botões e barra de abas em cápsula; a carta usa 5%/3,6%.
- Alvos de toque de 44 px (36 nos controles compactos do topo).
- Sombra só na barra de abas flutuante. Vidro só nela, e opaco com "Reduzir transparência" ou "Aumentar contraste".
- Sem degradês de cor, sem emoji, sem rótulos em monospace. As texturas (pontilhado, listras do verso) são padrões repetidos, não degradês.

## 5. Componentes
- **Abas** (Início, Trilha, Treino, Relatório): cápsula de vidro no rodapé do celular; dentro da barra de topo a partir de 860 px. São links (`#inicio`…), então o endereço guarda a tela.
- **Blocos** (`.grupo`): sem borda nem sombra; separados da tela pelo tom.
- **Listas** (`.linhas`): separador fino, valor alinhado à direita.
- **Mesa do treino** (`.mesa`, `.carta`): dois lados, cartas na proporção real.
- **Treino em modo aula:** no topo, sair (×) e a barra de progresso; o professor fala o contexto e "Sua vez"; a mesa fica à esquerda e a ação à direita (tela larga). No celular as abas somem e a ação vira uma barra fixa embaixo, que fica verde ou vermelha com o veredito. "Dica" mostra a regra da lição.
- **Botões de jogo** (`.btn.jogo`): só em treino, trilha e lição. Cantos de 14 px e uma borda embaixo que some ao apertar. No resto do site valem os botões em cápsula.
- **Trilha:** uma faixa colorida por lição e, abaixo, o caminho de nós em zigue-zague: ler a lição, depois os treinos (dourado quando feito; tracejado quando a lição ainda não tem treino).
- **Página de lição** (`#licao-N`): a regra no balão do professor e um cartão por tópico do relatório, com cor por papel: Feito (vermelho), Alternativa (verde), Por quê (acento).
- **Treino por cartas:** as cartas da mão são botões; cada toque põe a carta na "Sua linha", numerada, e tocar nela devolve à mão. O servidor reconhece a linha pela sequência (ver `jogadas` na skill `analisar`). Linha que o conselho não analisou não recebe veredito.
- **Alternativas (múltipla escolha):** para decisões que não são cartas da mão. Rádios nativos dentro de rótulos grandes; depois da resposta, a melhor linha fica verde e a escolhida errada, vermelha, cada uma com o porquê.
- **Estados vazios:** explicam e dizem o próximo passo ("rode /analisar").

## 6. Voz
- Claro, direto, de treinador. Botões começam com verbo ("Registrar partida", "Conferir").
- Só a primeira letra maiúscula. Erros perto do problema, dizendo como resolver.
- Interface em português e inglês (botão no topo). Nomes de carta sempre em inglês. As lições e os treinos do conselho são só em português por enquanto, e a interface em inglês avisa isso.

## 7. Movimento
Só o necessário: o botão encolhe ao toque, o retorno do treino sobe 8 px em 220 ms. Só `transform` e `opacity`. Com "Reduzir movimento", tudo é instantâneo.

## 8. Acessibilidade (critério de pronto)
- Navegação por teclado com foco visível; link "Pular para o conteúdo"; o título recebe o foco ao trocar de tela.
- Regiões `status`/`alert` para o registro e o retorno do treino.
- Sem estouro horizontal de 320 a 1280 px (medido com o playwright-cli).

## 9. Verificação (2026-11-13)
- [x] Auditoria `web-design-guidelines`: achados corrigidos (foco atrás da barra de abas, transições só em `transform`/`opacity`, hierarquia de títulos, espaço que não quebra em "20 XP", `translate="no"` em nomes de carta).
- [x] Capturas em claro e escuro, celular e desktop; fluxo de treino e de registro exercitados no navegador.
- [x] Contraste por script (seção 2).
- [ ] Zoom de 200% e leitor de tela: não testados.
- [ ] Inspetor da skill `design-taste-frontend`: não rodado. Ele mede páginas de marketing (exige fotos e 8 animações) e não se aplica a este app.

## 10. Desvios conscientes
- **Títulos e botões em caixa de frase**, não em Title Case (regra das Web Interface Guidelines): português e HIG pedem caixa de frase.
- **Índigo como acento**, que a skill de gosto evita por ser padrão de IA: foi escolha do dono.
- **Separadores finos nas listas:** padrão do iOS.
- **Ícones próprios em traço:** SF Symbols não pode ser usado na web.
