# DESIGN — Professor de Bolso

Como o site parece, fala e se comporta. Tokens e estilos: [tcghelper/site/app.css](tcghelper/site/app.css).
Base: Apple Human Interface Guidelines (era Liquid Glass). O ponto de partida foi o sistema do Collé ([docs/design/colle-DESIGN.md](docs/design/colle-DESIGN.md)), mas este projeto é independente e tem identidade própria.

## 1. Essência
- **O que é:** um professor de Pokémon TCG que ensina com as partidas do próprio jogador.
- **Identidade própria:**
  - **acento índigo**, só no que se toca ou está escolhido;
  - **a mesa do treino:** a mão aparece como cartas na proporção real (63×88), só com o nome. A mão do oponente aparece virada, na quantidade contada.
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
- Sem gradientes, sem emoji, sem rótulos em monospace, sem numeração decorativa.

## 5. Componentes
- **Abas** (Início, Trilha, Treino, Relatório): cápsula de vidro no rodapé do celular; dentro da barra de topo a partir de 860 px. São links (`#inicio`…), então o endereço guarda a tela.
- **Blocos** (`.grupo`): sem borda nem sombra; separados da tela pelo tom.
- **Listas** (`.linhas`): separador fino, valor alinhado à direita.
- **Mesa do treino** (`.mesa`, `.carta`): dois lados, cartas na proporção real.
- **Alternativas:** rádios nativos dentro de rótulos grandes; depois da resposta, a melhor linha fica verde e a escolhida errada, vermelha, cada uma com o porquê.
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
