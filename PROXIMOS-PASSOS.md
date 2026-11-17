# Próximos passos

Atualizado em 2026-11-13. As fases seguem o [PROJETO.md](PROJETO.md).

## Onde estamos
- **Fase 0 (investigação):** concluída.
  - O jogo não grava os eventos da partida no disco.
  - O painel do Battle Log durante a partida esconde detalhes atrás de cliques.
  - Engenharia reversa está fora, por causa dos termos de uso.
- **Fase 1 (registro):** concluída.
  - Parser testado em 8 partidas reais.
  - Histórico em SQLite.
  - Decks versionados.
- **Fase 2 (análise):**
  - painel, dossiê e conselho de análise com revisor;
  - estado por turno, para analisar sem hindsight;
  - base de conhecimento.
- **Fase 3 (probabilidades):** `chance` e validador de lista prontos. A calculadora ao vivo ainda não existe.

## Redesenho visual (em andamento desde 2026-11-17)
O visual do site foi reprovado e está sendo refeito: referências → decisões → maquetes → aprovação → código, tela por tela. Direção em [DESIGN.md](DESIGN.md) ("Direção do redesenho"); maquetes em `web/maquetes/`.
- **Times (decidido em 2026-11-17):** os temas B "Elétrico" (azul-noite, amarelo) e C "Framboesa" (ameixa, rosa) não competem mais. O usuário escolhe um de dois times rivais, e cada time tem mascote e líder próprios (o líder é quem ensina). Tudo original, nada oficial da Pokémon.
- **Decidido na mesma data:** Time Faísca (pressão) x Time Aurora (controle); o estilo do líder só aparece em decisões sem caminho 100% certo; placar semanal contra um rival simulado; escolha na boas-vindas e troca nos ajustes; mascotes e líderes em esboço SVG, arte final depois. Detalhes no DESIGN.md.
- **Para o site real:** o conselho precisa marcar no bloco `## Treinos` quais decisões são discutíveis e o que cada estilo faria (campo novo, a definir na skill `analisar`).
- **Depois:** maquete da escolha do time e das telas com mascote e líder; aprovada, aplicar no site na ordem Treino → Trilha e Lição → Início → Relatório.

## Agora: site "Professor de Bolso" (beta web local)
Situação em 2026-11-13: **a beta roda com dados reais.** `python3 -m tcghelper web` abre o site em `http://127.0.0.1:8765/`.

**Pronto:**
- **Servidor** ([tcghelper/web.py](tcghelper/web.py)): biblioteca padrão, só em `127.0.0.1`, token por sessão, checagem de Host, corpo limitado, CSP. Endpoints: partidas (listar e registrar), estado por turno, painel, chance, relatórios, padrões, treinos e progresso.
- **Página** ([tcghelper/site/](tcghelper/site/)): Início (registrar o log, lição do dia, placar, partidas, padrões), Trilha, Treino e Relatório. Interface em português e inglês.
- **Treinos gerados do relatório:** o conselho fecha o relatório com um bloco JSON `## Treinos` (formato na skill `analisar`). O site monta a mesa com o `estado` do turno e só entrega o gabarito depois da resposta. Já existe 1 treino real: #4 T8 (lição 1).
- **Treino jogável:** com `jogadas` em cada alternativa, o jogador monta a linha tocando nas cartas da mão, como no jogo, em vez de escolher entre alternativas. Sem `jogadas`, o treino continua de múltipla escolha.
- **Treino em modo aula, trilha em caminho e página de lição** (referências: Duolingo e Chess.com; Apple no resto), com o professor como mascote próprio. Ver [DESIGN.md](DESIGN.md).
- **Cartas desenhadas por tipo** (cor e desenho próprios; o tipo sai de `regras.tipo_da_carta`).
- **Progresso** no SQLite (tabela `progresso`): 20 XP por treino acertado (cada um conta uma vez) e sequência de dias.
- **Visual:** base Apple com identidade própria, descrito em [DESIGN.md](DESIGN.md). Auditoria `web-design-guidelines` aplicada.
- **Testes:** 82, incluindo a API com o servidor em porta efêmera.

**Próximas fatias:**
0. **Revisão da partida no estilo Chess.com:** cada decisão da "Revisão detalhada" do relatório com um selo (boa jogada, discutível, erro), turno a turno, na própria página.
1. **Mais treinos:** rodar `/analisar` de novo para o conselho gerar os treinos das lições 2 e 3 (hoje só a lição 1 tem treino).
2. **Status dos padrões pelo site:** passar "novo" para "em treino" e "corrigido" conforme os treinos e as partidas novas (hoje o status vem só do `padroes.md`).
3. **Partida por dentro:** tocar numa partida e ver o estado turno a turno (o endpoint já existe).
4. **Calculadora de chance na página** (o endpoint já existe).
5. **Zoom de 200% e leitor de tela:** conferir tela por tela.
6. O protótipo antigo ([web/prototipo/index.html](web/prototipo/index.html)) pode ser apagado quando você não precisar mais dele.

## Decisões pendentes (para você)
- **Arte real das cartas:** hoje as cartas são desenhadas. Dá para mostrar a imagem oficial buscando pela internet na hora (sem guardar no repositório), como o Collé faz. Pesa contra: é imagem com direito autoral, o que complica abrir o repositório ou publicar o site, e o site deixaria de funcionar só local.
- **Análise por IA para quem não usa Claude Code:** chave da API Claude do próprio usuário? A recomendação é sim, com o conselho rodando pela API, mantendo a skill para quem usa o Claude Code.
- ~~**Idioma**~~ **Decidido em 2026-11-13:** interface em inglês e PT-BR. Falta o conteúdo do conselho (lições e treinos) em inglês.
- **Repositório público?** Hoje é privado. Abrir só quando você decidir.

## Melhorias de qualidade de vida na fila
- **`tcghelper exportar --json`:** linha do tempo de eventos tipada mais o estado por turno. Alimenta a API e uma aba **Replay** no site. Ver [docs/estudo-battle-replay.md](docs/estudo-battle-replay.md).
- **Cobertura do log no `registrar`:** contar as linhas que o parser e o `estado` não entenderam, para avisar quando o formato mudar.
- `tcghelper relatorios`: lista e abre os relatórios.
- **Aviso de arquétipo desconhecido no `registrar`**, sugerindo a linha para o `arquetipos.txt`.
- **Contagem esperada de mulligans no painel** (hipergeométrica com os Básicos da lista), para comparar com o observado.
- **Painel por versão do deck** e comparação entre versões (seção M2 do PROJETO.md).
- **Calculadora ao vivo no estado:** "chance de comprar X no próximo turno", usando as cartas desconhecidas do turno.
- **Registro automático ao copiar o Battle Log** (`tcghelper vigiar`), lendo a área de transferência.

## Fase 4 (ao vivo): em espera
Só com leitura de tela das informações sempre visíveis: mão, mesa e contadores. É um experimento separado e não bloqueia a beta.

## Como retomar amanhã
1. `python3 -m unittest`: tudo tem de passar (82 testes).
2. `python3 -m tcghelper listar`: 8 partidas registradas.
3. Leia o relatório mais recente em `relatorios/`.
4. `python3 -m tcghelper web`: o site abre com as partidas.
5. Escolha uma das próximas fatias acima, ou decida as pendências.
