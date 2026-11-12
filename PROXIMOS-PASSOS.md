# Próximos passos

Atualizado em 2026-11-12. As fases seguem o [PROJETO.md](PROJETO.md).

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

## Agora: beta web local
Objetivo: alguém sem Claude Code consegue usar o app pelo navegador.
1. **`tcghelper web`:** servidor local (`http.server` da biblioteca padrão), que só escuta em `127.0.0.1` e abre o navegador.
2. **Telas:**
   - colar o log e registrar;
   - histórico;
   - painel do deck com gráficos simples;
   - decks e versões;
   - estado por turno de uma partida;
   - calculadora de chances;
   - leitura dos relatórios.
3. **Segurança da web:**
   - só localhost;
   - token de sessão gerado na inicialização;
   - limite de tamanho do corpo da requisição (já existe `MAX_LOG`);
   - escapar todo texto do log ao exibir (o log vem de terceiros, por exemplo nomes de jogador);
   - nenhum caminho de arquivo vindo do navegador.
4. Testes da API com o servidor em porta efêmera.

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
