# Próximos passos

Atualizado em 2026-11-12 (fim da manhã). As fases seguem o [PROJETO.md](PROJETO.md).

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

## Agora: site "Professor de Bolso" (beta web local)
Situação em 2026-11-12, fim da manhã:
- **Protótipo clicável pronto:** [web/prototipo/index.html](web/prototipo/index.html). É um arquivo único com dados reais das 8 partidas e quatro abas:
  - Início: colar o log, lição do dia, partidas, padrões;
  - Trilha: estilo Duolingo, com unidades e nós;
  - Treino: "O que você faria?", com o turno real #4 T8 sem hindsight, alternativas, feedback com a conta e XP;
  - Relatório: em cartões.
- **Briefing completo para continuar:** [docs/site-professor.md](docs/site-professor.md). Traz as telas, de onde vem cada dado, os endpoints e as regras de segurança e design.
- **Núcleo pronto para alimentar o site:**
  - parser, histórico, decks versionados e regras;
  - `estado`, com a mão escondida depois do mulligan reconstruída e a mão do oponente contada jogada a jogada.

**Ordem sugerida para hoje à noite:**
1. `tcghelper web`: servidor da biblioteca padrão, só em `127.0.0.1`, com token e limite de corpo; API JSON com os endpoints do briefing.
2. Trocar os dados embutidos do protótipo pela API, mantendo `textContent` para todo texto vindo do log.
3. Exercícios do Treino gerados dos relatórios: acrescentar ao template do conselho um bloco JSON `{partida, turno, alternativas[{texto, certo, explicacao}]}`, montado com `estado ID TURNO`.
4. Tabela `progresso` no SQLite: XP, sequência de dias, status dos padrões.
5. Testes da API com o servidor em porta efêmera.

**Concluído:** a pesquisa de thinning, sequenciamento e Banco está em `conhecimento/thinning-sequencia-banco.md`, e o conselho já lê esse arquivo.

## Decisões pendentes (para você)
- **Análise por IA para quem não usa Claude Code:** chave da API Claude do próprio usuário? A recomendação é sim, com o conselho rodando pela API, mantendo a skill para quem usa o Claude Code.
- **Idioma:** a recomendação é interface em inglês com PT-BR, porque o Battle Log é em inglês e o público é global. Hoje está tudo em português.
- **Repositório público?** Hoje é privado. Abrir só quando você decidir.

## Melhorias de qualidade de vida na fila
- `tcghelper relatorios`: lista e abre os relatórios.
- **Aviso de arquétipo desconhecido no `registrar`**, sugerindo a linha para o `arquetipos.txt`.
- **Contagem esperada de mulligans no painel** (hipergeométrica com os Básicos da lista), para comparar com o observado.
- **Painel por versão do deck** e comparação entre versões (seção M2 do PROJETO.md).
- **Calculadora ao vivo no estado:** "chance de comprar X no próximo turno", usando as cartas desconhecidas do turno.
- **Registro automático ao copiar o Battle Log** (`tcghelper vigiar`), lendo a área de transferência.

## Fase 4 (ao vivo): em espera
Só com leitura de tela das informações sempre visíveis: mão, mesa e contadores. É um experimento separado e não bloqueia a beta.

## Como retomar amanhã
1. `python3 -m unittest`: tudo tem de passar.
2. `python3 -m tcghelper listar`: 8 partidas registradas.
3. Leia o relatório mais recente em `relatorios/`.
4. Escolha: começar a beta web, ou primeiro decidir as pendências acima.
