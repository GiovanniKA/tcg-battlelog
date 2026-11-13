# Site "Professor de Bolso" — rascunho para a beta

> **Atualização de 2026-11-13:** a beta foi construída a partir deste briefing. O código está em `tcghelper/web.py` e `tcghelper/site/`, o visual em [DESIGN.md](../DESIGN.md) e a situação em [PROXIMOS-PASSOS.md](../PROXIMOS-PASSOS.md). Diferenças em relação ao rascunho: `/api/treinos`, `/api/treinos/responder` e `/api/progresso` foram acrescentados, e o XP vem do servidor.

Protótipo clicável: [web/prototipo/index.html](../web/prototipo/index.html). É um arquivo único, sem dependências, com dados reais das 8 partidas. Este documento é o briefing para continuar o site (sessão de 2026-11-12 à noite).

## A ideia
Um "Duolingo de Pokémon TCG": o jogador cola o Battle Log e o app vira um professor. Ele:
- mostra o que aconteceu;
- transforma os erros recorrentes em lições e treinos;
- acompanha o progresso.

## Telas do protótipo
1. **Início:**
   - colar o log;
   - lição do dia (o padrão mais caro e recorrente);
   - partidas do deck atual;
   - padrões com status (novo, em treino, corrigido).
2. **Trilha:** unidades por tema (sequência do turno, Banco e prizes no stall, ler o oponente). Cada nó é uma lição ou um treino; os nós bloqueados abrem com XP.
3. **Treino "O que você faria?":**
   - um turno real congelado, montado com `tcghelper estado ID TURNO`, sem hindsight: mão, mesa, Estádio e mão do oponente contada;
   - 2 a 4 alternativas legais;
   - feedback com a conta (`chance`) e o porquê;
   - +XP no acerto.
4. **Relatório:** o relatório do conselho em formato bonito:
   - veredito numa frase;
   - as 3 lições como cartões, com botão "treinar esta lição".

## De onde vêm os dados (já existe no núcleo)
| Tela | Fonte |
|---|---|
| Partidas e placar | `historico.listar`, `parser.Partida` |
| Turno congelado do treino | `estado.reconstruir` (mão, mesa, desconhecidas, mão do oponente contada) |
| Chances do feedback | `probabilidade.pelo_menos` |
| Lições e padrões | `relatorios/<data>-<escopo>.md` e `relatorios/padroes.md` (gerados pelo conselho) |
| Validação de lista | `regras.validar` / `regras.aplicar_troca` |

## O que falta para a beta
1. **Servidor `tcghelper web`** com a biblioteca padrão (`http.server` + JSON):
   - escuta só em `127.0.0.1`;
   - token gerado na inicialização;
   - limite do corpo da requisição em `historico.MAX_LOG`.
2. **Endpoints:**
   - `POST /api/partidas` (registrar);
   - `GET /api/partidas`;
   - `GET /api/partidas/{id}/estado`;
   - `GET /api/painel`;
   - `GET /api/chance`;
   - `GET /api/relatorios`;
   - `GET /api/padroes`.
3. **Treinos gerados dos relatórios:** cada ponto de decisão vira um exercício. O formato do exercício precisa entrar no template do conselho, como bloco JSON no fim do relatório:
   - `{partida, turno, alternativas[{texto, certo, explicacao}]}`.
4. **Persistência do progresso** (XP, sequência, status dos padrões) numa tabela nova `progresso` no SQLite.
5. **Segurança:**
   - todo texto do log é exibido com `textContent`, nunca `innerHTML`, porque os nomes de jogador vêm de terceiros;
   - nenhum caminho de arquivo vem do navegador.

## Regras de design já seguidas
- **Temas:** claro e escuro, com tokens CSS.
- **Acessibilidade:** foco visível, `aria` nas abas e nas alternativas.
- **Layout:** funciona em celular a partir de 375 px.
- **Evitar:** fundo creme, itálico de destaque, rótulos 01/02/03 e botões em pílula.
- **Marca:** nada de logo, nome ou personagem oficial da Pokémon ("Professor de Bolso", não um professor do anime).
