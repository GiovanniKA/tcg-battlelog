// Professor de Bolso — a página fala só com a API local (tcghelper/web.py).
// Regra de segurança: todo texto que vem do servidor (log, relatório, nomes de jogador) entra na
// página por textContent, nunca por innerHTML. Os nomes de jogador são de terceiros.
"use strict";

// ---------- textos da interface (PT-BR e inglês; o conteúdo dos relatórios é só em português) ----------
const TEXTOS = {
  pt: {
    pular: "Pular para o conteúdo", secoes: "Seções",
    aba_inicio: "Início", aba_trilha: "Trilha", aba_treino: "Treino", aba_relatorio: "Relatório",
    idioma: "English", idioma_rotulo: "Mudar o idioma para inglês",
    conteudo_pt: "",
    registrar_titulo: "Registrar partida", registrar_rotulo: "Battle Log, copiado no fim da partida",
    registrar_botao: "Registrar partida", registrando: "Registrando…",
    log_vazio: "Cole o Battle Log no campo acima.",
    log_grande: "Texto grande demais para um Battle Log (máximo de 1 milhão de caracteres).",
    registrada: (p) => `Registrada: ${p.resultado === "vitoria" ? "vitória" : "derrota"} contra ${p.arquetipo} (partida #${p.id}). Rode /analisar no Claude Code para novas lições.`,
    ja_registrada: (p) => `Essa partida já estava registrada (#${p.id}).`,
    partidas_titulo: "Partidas", deck: (d) => `Deck atual: ${d}`, sem_deck: "Nenhum deck definido. Use: tcghelper deck definir",
    sem_partidas: "Nenhuma partida ainda. Cole o Battle Log da última partida para começar.",
    vitoria: "Vitória", derrota: "Derrota", sem_resultado: "Sem resultado",
    contra: (a) => `contra ${a}`, linha_partida: (p) => `${p.oponente} · fui ${p.ordem}º · ${p.turnos} turnos`,
    prizes: (a, b) => `Prizes ${a}×${b}`,
    licao_titulo: "Treino do dia", treinar: "Treinar", ler_licao: "Ler a lição", treinar_licao: "Treinar esta lição",
    sem_relatorio: "Ainda não há relatório. Registre partidas e rode /analisar no Claude Code: o conselho escreve as lições e os treinos.",
    origem_licao: (n) => `Do relatório do conselho, lição ${n}.`,
    placar_titulo: "Placar", geral: "Geral", em_primeiro: "Indo em 1º", em_segundo: "Indo em 2º",
    vd: (v, d) => `${v}V ${d}D`, matchup: (m) => `${m.vitorias}V ${m.derrotas}D`,
    padroes_titulo: "Padrões de decisão", sem_padroes: "Os padrões aparecem depois da primeira análise do conselho.",
    status: { novo: "novo", recorrente: "recorrente", "em treino": "em treino", corrigido: "corrigido" },
    passo_ler: "Ler a lição", passo_treino: (t) => `Treino: partida #${t.partida}, turno ${t.turno}`,
    feito: "Feito", sem_treino: "Esta lição ainda não tem treino.", outros_treinos: "Outros treinos",
    treino_titulo: "O que você faria?", treino_meta: (i, n, t) => `Treino ${i} de ${n} · partida #${t.partida}, turno ${t.turno} · contra ${t.arquetipo}`,
    sem_treinos: "Nenhum treino ainda. Os treinos saem dos relatórios do conselho: rode /analisar no Claude Code.",
    sem_hindsight: "Só o que você sabia no início do turno, depois da compra.",
    voce: "Você", oponente: "Oponente", prizes_restantes: (n) => `${n} prizes restantes`,
    ativo: "Ativo", em_jogo: "Em jogo", estadio: "Estádio", mao: (n) => `Mão (${n})`,
    mao_oponente: (n) => `Mão: ${n} cartas, contadas jogada a jogada`, descarte: "Descarte",
    carta_oculta: "Carta não nomeada no log", nenhum: "nenhum",
    alternativas: "Escolha uma linha de jogo", conferir: "Conferir", escolha: "Escolha uma alternativa antes de conferir.",
    acertou: "Boa jogada!", errou: "Não foi a melhor", melhor_linha: "Melhor linha", sua_resposta: "Sua resposta",
    aba_licao: "Lição", licao_n: (n) => `Lição ${n}`, voltar_trilha: "Voltar à trilha", sair_treino: "Sair do treino",
    sua_vez: "Sua vez", sua_vez_cartas: "Monte a linha: toque nas cartas da mão, na ordem em que você jogaria.",
    sua_vez_escolha: "Qual destas linhas você joga?", dica: "Dica", dica_rotulo: "Dica do professor",
    continuar: "Continuar", em_breve: "Sem treino ainda", no_licao: "Ler a lição", no_treino: (t) => `Partida #${t.partida}, turno ${t.turno}`,
    licao_nao_existe: "Essa lição não está no relatório atual.",
    banco: "Banco", anexos: "Energias e Ferramentas", sua_linha: "Sua linha", sua_mao: "Sua mão",
    linha_vazia: "Toque nas cartas da mão, na ordem em que você jogaria.",
    linha_dica: "Toque numa carta da linha para devolver à mão.",
    limpar: "Limpar", conferir_linha: "Conferir linha", jogar: (c) => `Jogar ${c}`, tirar: (c, n) => `Tirar ${c} da linha (jogada ${n})`,
    linha_obrigatoria: "Jogue pelo menos uma carta antes de conferir.",
    nao_analisada: "O conselho não analisou essa linha, então não há veredito para ela. Monte outra.",
    entrou: (c) => `${c} entrou na linha.`, saiu: (c) => `${c} voltou para a mão.`,
    tipos: { pokemon: "Pokémon", apoiador: "Apoiador", item: "Item", ferramenta: "Ferramenta", estadio: "Estádio", energia: "Energia" },
    xp_ganho: (n) => `+${n}\u00a0XP`, de_novo: "Tentar de novo", proximo: "Próximo treino",
    relatorio_arquivo: (a) => `Arquivo: relatorios/${a}`,
    relatorio_fala: "O relatório inteiro do conselho. Comece pelo veredito; cada lição vira treino na trilha, e as perguntas esperam a sua resposta.",
    xp: (n) => `${n}\u00a0XP`, sequencia: (n) => `${n}\u00a0${n === 1 ? "dia" : "dias"}`, sequencia_rotulo: "Dias seguidos de treino",
    erro_rede: "Não deu para falar com o servidor local. Confira se o tcghelper web ainda está rodando e recarregue a página.",
    // treino (mesa no estilo do TCG Live)
    prizes_de: (q, n) => (q === "meu" ? `Seus prizes · ${n}` : `Prizes dele · ${n}`),
    deck_n: (n) => `Deck · ${n}`, descarte_n: (n) => `Descarte · ${n}`,
    ver_descarte: (q, n) => (q === "meu" ? `Ver o seu descarte, ${n} cartas` : `Ver o descarte do oponente, ${n} cartas`),
    descarte_de: (q) => (q === "meu" ? "Seu descarte" : "Descarte do oponente"),
    ver_carta: (c) => `Ver a carta ${c}`, tambem_em_jogo: "Também em jogo",
    tambem_dica: "O log não diz em qual Pokémon cada Energia ou Ferramenta está presa.",
    banco_de: (q) => (q === "meu" ? "Seu Banco" : "Banco do oponente"), mao_dele: (n) => `Mão dele · ${n}`,
    partida_turno: (t) => `Partida #${t.partida} · turno ${t.turno} · contra ${t.arquetipo}`,
    pedido_cartas: "Jogue as cartas na ordem em que você jogaria neste turno.",
    tamanho_mesa: "Tamanho da mesa", professor_explica: "O professor explica", fechar: "Fechar",
    sem_resumo: "Ainda não há resumo desta carta.", carregando: "Carregando…",
    busca_titulo: (c, n) => `O ${c} mostrou ${n} cartas`,
    busca_nota: (de) => `Simulação: sorteadas entre as ${de} cartas que você não conhecia. Não é o que aconteceu na partida.`,
    busca_dica: "Toque numa carta para continuar a linha com ela.",
    busca_dica_tipo: (tipo) => `Ela só deixa pegar ${tipo}: toque num deles para continuar a linha.`, pegar: (c) => `Continuar a linha com ${c}`,
    ramos_titulo: (c) => `O que o ${c} pode mostrar`, na_simulacao: "Sua simulação", chance: (n) => `${n.toLocaleString("pt-BR")}%`,
    veredito_certo: "Melhor linha encontrada", veredito_errado: "Havia uma linha melhor", por_que: "Por quê",
    treino_n: (i, n) => `Treino ${i} de ${n}`,
    trilha_fala: (n) => `${n === 1 ? "Uma lição saída" : `${n} lições saídas`} das suas partidas. Leia a lição e faça o treino dela; o próximo passo fica aceso.`,
    licao_fala: "Guarde a regra e a exceção. Embaixo estão o turno em que ela apareceu, o que foi feito e o porquê.",
    lido: "Lida",
    revisao_titulo: (n) => `Revisão da partida #${n}`, "aba_partida": "Revisão", resumo_selos: "Resumo das decisões",
    selos: { boa: "boa jogada", boa_azar: "boa, deu azar", discutivel: "discutível", imprecisao: "imprecisão", erro: "erro", pergunta: "pergunta", neutro: "observação" },
    ver_mesa: (t) => `Mesa do T${t}`, mesa_turno: (t) => `Mesa no início do turno ${t}`,
    sem_mesa: "Sem mesa deste turno: é turno do oponente ou o log não mostra.",
    sem_revisao: "O conselho ainda não revisou esta partida. Rode /analisar no Claude Code.",
    discutivel_selo: "Discutível: o estilo do time",
    caminho_claro: "Aqui não tem estilo: o caminho é claro, e os dois times jogam igual.",
    // boas-vindas, times e início
    bv_titulo: "Escolha seu time", "aba_boas-vindas": "Boas-vindas",
    bv_texto: "Os dois treinam com as suas partidas e dão o mesmo veredito. Muda quem ensina e o jeito de comentar as jogadas que não têm uma resposta única. Dá para trocar depois, no botão do time, no topo.",
    bv_fala_titulo: "Como o líder comenta",
    times: { b: { nome: "Faísca", estilo: "Pressão e velocidade. Ataca primeiro e obriga o oponente a responder.", mascote: "Tostão, a moeda" },
             c: { nome: "Aurora", estilo: "Paciência e leitura. Prepara o Banco, lê o oponente e fecha a partida no controle.", mascote: "Dadá, o dado" } },
    time_rotulo: "Time", lider_de: (l, m) => `${l}, líder · ${m}`, entrar: (t) => `Entrar no ${t}`,
    ficha_time: (t) => `Seu time: ${t}. Trocar de time`,
    ex_certo: "Jogada com caminho certo", ex_certo_nota: "Os dois líderes dizem a mesma coisa.",
    ex_certo_fala: "Pokégear primeiro. Ele pode achar a Hilda, e o Apoiador que você já tem continua na mão.",
    ex_discutivel: "Jogada discutível (exemplo)", ex_discutivel_nota: "Mais de uma linha razoável: cada líder puxa para o estilo do time. O veredito não muda.",
    ex_fala: { b: "Bate agora. Um prize a mais deixa ele correndo atrás.", c: "Recua e arma o Banco. Ele não fecha a partida no próximo turno." },
    inicio_fala: (n) => (n ? `Uma lição, um treino. A de hoje apareceu em ${n} ${n === 1 ? "partida sua" : "partidas suas"}.` : "Uma lição, um treino. Comece pelo treino do dia."),
    semana_titulo: (d) => `Placar da semana · ${d === 0 ? "último dia" : `faltam ${d} ${d === 1 ? "dia" : "dias"}`}`,
    voce_lado: (t) => `${t} · você`, rival_lado: (t) => `${t} · sua semana passada`,
    semana_frente: "Você está na frente. Cada treino novo aumenta a vantagem.",
    semana_atras: (n) => `${n === 1 ? "Um treino novo vira" : `${n} treinos novos viram`} o placar.`,
    semana_empate: "Empate. O próximo treino desempata.",
    semana_aria: (a, b) => `Você ${a} XP contra ${b} XP da semana passada`,
  },
  en: {
    pular: "Skip to content", secoes: "Sections",
    aba_inicio: "Home", aba_trilha: "Path", aba_treino: "Practice", aba_relatorio: "Report",
    idioma: "Português", idioma_rotulo: "Switch language to Portuguese",
    conteudo_pt: "Lessons and drills are written by the council in Portuguese for now.",
    registrar_titulo: "Log a match", registrar_rotulo: "Battle Log, copied at the end of the match",
    registrar_botao: "Log match", registrando: "Logging…",
    log_vazio: "Paste the Battle Log in the field above.",
    log_grande: "Too long for a Battle Log (1 million characters at most).",
    registrada: (p) => `Logged: ${p.resultado === "vitoria" ? "win" : "loss"} against ${p.arquetipo} (match #${p.id}). Run /analisar in Claude Code for new lessons.`,
    ja_registrada: (p) => `That match was already logged (#${p.id}).`,
    partidas_titulo: "Matches", deck: (d) => `Current deck: ${d}`, sem_deck: "No deck set. Use: tcghelper deck definir",
    sem_partidas: "No matches yet. Paste the Battle Log of your last match to start.",
    vitoria: "Win", derrota: "Loss", sem_resultado: "No result",
    contra: (a) => `vs ${a}`, linha_partida: (p) => `${p.oponente} · went ${p.ordem === 1 ? "first" : "second"} · ${p.turnos} turns`,
    prizes: (a, b) => `Prizes ${a}×${b}`,
    licao_titulo: "Drill of the day", treinar: "Practice", ler_licao: "Read the lesson", treinar_licao: "Practice this lesson",
    sem_relatorio: "No report yet. Log matches and run /analisar in Claude Code: the council writes the lessons and drills.",
    origem_licao: (n) => `From the council's report, lesson ${n}.`,
    placar_titulo: "Record", geral: "Overall", em_primeiro: "Going first", em_segundo: "Going second",
    vd: (v, d) => `${v}W ${d}L`, matchup: (m) => `${m.vitorias}W ${m.derrotas}L`,
    padroes_titulo: "Decision patterns", sem_padroes: "Patterns show up after the council's first analysis.",
    status: { novo: "new", recorrente: "recurring", "em treino": "in practice", corrigido: "fixed" },
    passo_ler: "Read the lesson", passo_treino: (t) => `Drill: match #${t.partida}, turn ${t.turno}`,
    feito: "Done", sem_treino: "This lesson has no drill yet.", outros_treinos: "Other drills",
    treino_titulo: "What would you do?", treino_meta: (i, n, t) => `Drill ${i} of ${n} · match #${t.partida}, turn ${t.turno} · vs ${t.arquetipo}`,
    sem_treinos: "No drills yet. Drills come from the council's reports: run /analisar in Claude Code.",
    sem_hindsight: "Only what you knew at the start of the turn, after drawing.",
    voce: "You", oponente: "Opponent", prizes_restantes: (n) => `${n} prizes left`,
    ativo: "Active", em_jogo: "In play", estadio: "Stadium", mao: (n) => `Hand (${n})`,
    mao_oponente: (n) => `Hand: ${n} cards, counted play by play`, descarte: "Discard",
    carta_oculta: "Card not named in the log", nenhum: "none",
    alternativas: "Pick a line of play", conferir: "Check", escolha: "Pick an option before checking.",
    acertou: "Good play!", errou: "Not the best", melhor_linha: "Best line", sua_resposta: "Your answer",
    aba_licao: "Lesson", licao_n: (n) => `Lesson ${n}`, voltar_trilha: "Back to the path", sair_treino: "Leave the drill",
    sua_vez: "Your turn", sua_vez_cartas: "Build your line: tap the cards in your hand, in the order you would play them.",
    sua_vez_escolha: "Which of these lines do you play?", dica: "Hint", dica_rotulo: "Professor's hint",
    continuar: "Continue", em_breve: "No drill yet", no_licao: "Read the lesson", no_treino: (t) => `Match #${t.partida}, turn ${t.turno}`,
    licao_nao_existe: "That lesson isn't in the current report.",
    banco: "Bench", anexos: "Energy and Tools", sua_linha: "Your line", sua_mao: "Your hand",
    linha_vazia: "Tap the cards in your hand, in the order you would play them.",
    linha_dica: "Tap a card in the line to return it to your hand.",
    limpar: "Clear", conferir_linha: "Check line", jogar: (c) => `Play ${c}`, tirar: (c, n) => `Remove ${c} from the line (play ${n})`,
    linha_obrigatoria: "Play at least one card before checking.",
    nao_analisada: "The council didn't analyze that line, so there's no verdict for it. Build another one.",
    entrou: (c) => `${c} joined the line.`, saiu: (c) => `${c} went back to your hand.`,
    tipos: { pokemon: "Pokémon", apoiador: "Supporter", item: "Item", ferramenta: "Tool", estadio: "Stadium", energia: "Energy" },
    xp_ganho: (n) => `+${n}\u00a0XP`, de_novo: "Try again", proximo: "Next drill",
    relatorio_arquivo: (a) => `File: relatorios/${a}`,
    relatorio_fala: "The council's full report. Start with the verdict; each lesson becomes a drill on the path, and the questions wait for your answer.",
    xp: (n) => `${n}\u00a0XP`, sequencia: (n) => `${n}\u00a0${n === 1 ? "day" : "days"}`, sequencia_rotulo: "Practice streak",
    erro_rede: "Couldn't reach the local server. Check that tcghelper web is still running and reload the page.",
    prizes_de: (q, n) => (q === "meu" ? `Your prizes · ${n}` : `Their prizes · ${n}`),
    deck_n: (n) => `Deck · ${n}`, descarte_n: (n) => `Discard · ${n}`,
    ver_descarte: (q, n) => (q === "meu" ? `See your discard pile, ${n} cards` : `See the opponent's discard pile, ${n} cards`),
    descarte_de: (q) => (q === "meu" ? "Your discard pile" : "Opponent's discard pile"),
    ver_carta: (c) => `See the card ${c}`, tambem_em_jogo: "Also in play",
    tambem_dica: "The log doesn't say which Pokémon each Energy or Tool is attached to.",
    banco_de: (q) => (q === "meu" ? "Your Bench" : "Opponent's Bench"), mao_dele: (n) => `Their hand · ${n}`,
    partida_turno: (t) => `Match #${t.partida} · turn ${t.turno} · vs ${t.arquetipo}`,
    pedido_cartas: "Play the cards in the order you would play them this turn.",
    tamanho_mesa: "Board size", professor_explica: "The coach explains", fechar: "Close",
    sem_resumo: "No summary of this card yet.", carregando: "Loading…",
    busca_titulo: (c, n) => `${c} showed ${n} cards`,
    busca_nota: (de) => `Simulation: drawn from the ${de} cards you didn't know. Not what happened in the match.`,
    busca_dica: "Tap a card to continue your line with it.",
    busca_dica_tipo: (tipo) => `It only lets you take a ${tipo}: tap one to continue your line.`, pegar: (c) => `Continue the line with ${c}`,
    ramos_titulo: (c) => `What ${c} can show`, na_simulacao: "Your simulation", chance: (n) => `${n.toLocaleString("en")}%`,
    veredito_certo: "Best line found", veredito_errado: "There was a better line", por_que: "Why",
    treino_n: (i, n) => `Drill ${i} of ${n}`,
    trilha_fala: (n) => `${n === 1 ? "One lesson" : `${n} lessons`} taken from your matches. Read the lesson and do its drill; the next step is lit.`,
    licao_fala: "Remember the rule and the exception. Below: the turn where it showed up, what was played and why.",
    lido: "Read",
    revisao_titulo: (n) => `Review of match #${n}`, "aba_partida": "Review", resumo_selos: "Summary of the decisions",
    selos: { boa: "good play", boa_azar: "good, unlucky", discutivel: "debatable", imprecisao: "inaccuracy", erro: "mistake", pergunta: "question", neutro: "note" },
    ver_mesa: (t) => `Board on T${t}`, mesa_turno: (t) => `Board at the start of turn ${t}`,
    sem_mesa: "No board for this turn: it's the opponent's turn or the log doesn't show it.",
    sem_revisao: "The council hasn't reviewed this match yet. Run /analisar in Claude Code.",
    discutivel_selo: "Debatable: the team's style",
    caminho_claro: "No style here: the path is clear, and both teams play it the same way.",
    bv_titulo: "Choose your team", "aba_boas-vindas": "Welcome",
    bv_texto: "Both train with your matches and give the same verdict. What changes is who teaches and how they comment on plays without a single answer. You can switch later with the team button at the top.",
    bv_fala_titulo: "How the leader comments",
    times: { b: { nome: "Faísca", estilo: "Pressure and speed. Attacks first and makes the opponent answer.", mascote: "Tostão, the coin" },
             c: { nome: "Aurora", estilo: "Patience and reading. Builds the Bench, reads the opponent and closes the game in control.", mascote: "Dadá, the die" } },
    time_rotulo: "Team", lider_de: (l, m) => `${l}, leader · ${m}`, entrar: (t) => `Join ${t}`,
    ficha_time: (t) => `Your team: ${t}. Switch team`,
    ex_certo: "Play with a clear answer", ex_certo_nota: "Both leaders say the same thing.",
    ex_certo_fala: "Pokégear first. It can find Hilda, and the Supporter you already have stays in hand.",
    ex_discutivel: "Debatable play (example)", ex_discutivel_nota: "More than one reasonable line: each leader leans to the team's style. The verdict doesn't change.",
    ex_fala: { b: "Attack now. One more prize keeps them chasing.", c: "Retreat and build the Bench. They can't close the game next turn." },
    inicio_fala: (n) => (n ? `One lesson, one drill. Today's showed up in ${n} of your matches.` : "One lesson, one drill. Start with the drill of the day."),
    semana_titulo: (d) => `This week · ${d === 0 ? "last day" : `${d} ${d === 1 ? "day" : "days"} left`}`,
    voce_lado: (t) => `${t} · you`, rival_lado: (t) => `${t} · your last week`,
    semana_frente: "You're ahead. Each new drill widens the lead.",
    semana_atras: (n) => `${n === 1 ? "One new drill takes" : `${n} new drills take`} the lead.`,
    semana_empate: "Tied. The next drill breaks it.",
    semana_aria: (a, b) => `You ${a} XP against ${b} XP last week`,
  },
};

const TELAS = ["boas-vindas", "inicio", "trilha", "treino", "licao", "relatorio", "partida"]; // "partida" atende #partida-9… // "licao" atende #licao-1, #licao-2…
const MAX_LOG = 1_000_000; // igual a historico.MAX_LOG
const TOKEN = document.querySelector('meta[name="tcg-token"]').content;
const $ = (seletor, raiz = document) => raiz.querySelector(seletor);

const estado = {
  idioma: "pt", partidas: [], deck: null, painel: null, relatorio: { arquivo: null },
  padroes: [], treinos: [], avisoTreinos: null, progresso: { xp: 0, sequencia: 0, certos: [] },
  treinoAtual: 0, resposta: null, // resposta: {escolhida, acertou, certa, textos, explicacoes, ganhouXP}
  dica: false, // a dica do professor (a regra da lição) foi pedida neste treino
  revisoes: {}, // {partida: resposta de /api/partidas/N/revisao}; turnoRevisao: o turno aberto na revisão
  turnoRevisao: null,
  linha: [], avisoLinha: "", // treino por cartas: [{nome, de?}] na ordem (de = a busca que trouxe a carta) e o recado
  reveladas: {}, // {carta de busca: {cartas, de, tipos}}: o sorteio do que ela mostrou
};
let T = TEXTOS.pt;

// ---------- DOM ----------
/** Cria um elemento. Filhos em texto viram nós de texto (nunca HTML). */
function el(tag, atributos = {}, ...filhos) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(atributos)) {
    if (v === false || v == null) continue;
    if (k === "class") e.className = v; else e.setAttribute(k, v === true ? "" : v);
  }
  e.append(...filhos.filter((f) => f != null && f !== false));
  return e;
}

const ICONES = {
  certo: "M5 12.5l4.5 4.5L19 7.5",
  errado: "M6 6l12 12M18 6L6 18",
  seta: "M9 5l7 7-7 7",
  livro: "M5 4.5h9a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3zM9 9h4",
  alvo: "M12 3v4M12 17v4M3 12h4M17 12h4M12 12h.01",
  fogo: "M12 3c1 4 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3 2-4 .5 2 1.5 2.5 2 2.5C11 9 10.5 6 12 3z",
  estrela: "M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9L3.5 9.7l5.9-.8z",
  olho: "M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12zM12 9.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z",
};
// Desenho de cada tipo de carta: traços simples e próprios, sem nenhuma arte oficial.
const circulo = (x, y, r) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0`;
Object.assign(ICONES, {
  pokemon: `M12 12.5c-2.6 0-4.8 2.2-4.8 4.3 0 1.5 1.2 2.4 2.6 2.4.9 0 1.4-.4 2.2-.4s1.3.4 2.2.4c1.4 0 2.6-.9 2.6-2.4 0-2.1-2.2-4.3-4.8-4.3z${circulo(6.2, 10.2, 1.3)}${circulo(9.8, 6.6, 1.3)}${circulo(14.2, 6.6, 1.3)}${circulo(17.8, 10.2, 1.3)}`,
  apoiador: `${circulo(12, 8, 3.5)}M5 20c0-4 3-6.5 7-6.5s7 2.5 7 6.5`,
  item: "M5.5 9h13l-1 11h-11zM9 9V7.5a3 3 0 0 1 6 0V9",
  ferramenta: `${circulo(12, 12, 3.5)}M12 3.5v3M12 17.5v3M3.5 12h3M17.5 12h3M6 6l2.1 2.1M15.9 15.9L18 18M6 18l2.1-2.1M15.9 8.1L18 6`,
  estadio: "M3 20h18M5 20V10.5l7-5.5 7 5.5V20M10 20v-5h4v5",
  energia: "M13 3L5.5 13.5h5.5L10 21l8.5-10.5H13z",
  desconhecida: `${circulo(12, 12, 8)}M12 8v5M12 16h.01`,
});

/** Uma carta desenhada: nome, janela colorida pelo tipo e o tipo por extenso. tag "button" a torna jogável. */
function carta(nome, tipo, { tag = "div", vezes = 1, ...atributos } = {}) {
  return el(tag, { class: `carta t-${tipo || "desconhecida"}`, lang: "en", translate: "no", ...atributos },
    el("span", { class: "nome" }, nome),
    el("span", { class: "arte" }, icone(tipo || "desconhecida", "desenho")),
    el("span", { class: "tipo", lang: document.documentElement.lang }, T.tipos[tipo] || ""),
    vezes > 1 ? el("span", { class: "vezes" }, `${vezes}×`) : null);
}

function icone(nome, classe = "icone") {
  const NS = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(NS, "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("class", classe);
  svg.setAttribute("aria-hidden", "true");
  const caminho = document.createElementNS(NS, "path");
  caminho.setAttribute("d", ICONES[nome]);
  svg.append(caminho);
  return svg;
}

/** "2× Crustle, Mist Energy" a partir de {carta: cópias}. */
function listaDeCartas(cartas) {
  const nomes = Object.keys(cartas || {}).sort();
  return nomes.length ? nomes.map((n) => (cartas[n] > 1 ? `${cartas[n]}× ${n}` : n)).join(", ") : T.nenhum;
}

// ---------- Markdown mínimo dos relatórios → DOM (negrito, riscado, código, listas aninhadas) ----------
function emLinha(texto, destino) {
  // Links viram só o texto: apontam para arquivos do projeto, que o site não serve.
  texto = texto.replace(/\[([^\]]+)\]\([^)]*\)/g, "$1");
  const partes = texto.split(/(\*\*[^*]+\*\*|~~[^~]+~~|`[^`]+`)/);
  for (const parte of partes) {
    if (parte.startsWith("**") && parte.length > 4) destino.append(el("strong", {}, parte.slice(2, -2)));
    else if (parte.startsWith("~~") && parte.length > 4) destino.append(el("del", {}, parte.slice(2, -2)));
    else if (parte.startsWith("`") && parte.length > 2) destino.append(el("code", {}, parte.slice(1, -1)));
    else if (parte) destino.append(parte);
  }
  return destino;
}
function prosa(markdown) {
  const raiz = el("div", { class: "prosa" });
  const pilha = []; // [{recuo, ul}] das listas abertas
  for (const linha of markdown.split("\n")) {
    const item = linha.match(/^(\s*)(?:[-*]|\d+\.)\s+(.*)$/);
    if (item) {
      const recuo = item[1].length;
      while (pilha.length && pilha[pilha.length - 1].recuo > recuo) pilha.pop();
      if (!pilha.length || pilha[pilha.length - 1].recuo < recuo) {
        const ul = el("ul");
        const pai = pilha.length ? pilha[pilha.length - 1].ul.lastElementChild : null;
        (pai || raiz).append(ul);
        pilha.push({ recuo, ul });
      }
      pilha[pilha.length - 1].ul.append(emLinha(item[2], el("li")));
      continue;
    }
    pilha.length = 0;
    const t = linha.trim();
    if (!t || /^\|?[\s:|-]+\|?$/.test(t)) continue; // linha vazia ou traços de tabela
    if (t.startsWith("|")) raiz.append(emLinha(t.replace(/^\||\|$/g, "").split("|").map((c) => c.trim()).join(" · "), el("p")));
    else if (t.startsWith("**") && t.endsWith("**")) raiz.append(emLinha(t.slice(2, -2), el("h3")));
    else raiz.append(emLinha(t, el("p")));
  }
  return raiz;
}

// ---------- API ----------
async function api(caminho, corpo) {
  const opcoes = { headers: { "X-Token": TOKEN } };
  if (corpo !== undefined) {
    opcoes.method = "POST";
    opcoes.headers["Content-Type"] = "application/json";
    opcoes.body = JSON.stringify(corpo);
  }
  let resposta;
  try {
    resposta = await fetch(caminho, opcoes);
  } catch (_) {
    throw new Error(T.erro_rede);
  }
  const dados = await resposta.json().catch(() => ({}));
  if (!resposta.ok) throw new Error(dados.erro || T.erro_rede);
  return dados;
}

// ---------- telas ----------
function treinosDaLicao(n) {
  return estado.treinos.map((t, i) => ({ t, i })).filter(({ t }) => t.atual && t.licao === n);
}
function abrirTreino(indice) {
  estado.treinoAtual = indice;
  estado.resposta = null;
  estado.linha = [];
  estado.reveladas = {};
  estado.avisoLinha = "";
  estado.dica = false;
  if (location.hash === "#treino") { desenharTreino(); focarTitulo("treino"); } else location.hash = "#treino";
}

function desenharTopo() {
  const { xp, sequencia } = estado.progresso;
  const s = $("#sequencia"), x = $("#xp");
  s.replaceChildren(icone("fogo", "icone fogo"), el("span", { class: "so-leitor" }, T.sequencia_rotulo + ": "), T.sequencia(sequencia));
  x.replaceChildren(icone("estrela", "icone estrela"), T.xp(xp));
  s.hidden = x.hidden = false;
  const time = timeAtual(), ficha = $("#ficha-time");
  ficha.replaceChildren(personagem(TIMES[time].mascote, "mascote-mini", "0 0 100 100"), el("span", {}, T.times[time].nome));
  ficha.setAttribute("aria-label", T.ficha_time(T.times[time].nome));
  ficha.hidden = false;
}

/** Boas-vindas: os dois times lado a lado e um exemplo de como cada líder comenta. */
function desenharBoasVindas() {
  const cartaoTime = (k) => {
    const t = TIMES[k], txt = T.times[k];
    const botao = el("button", { type: "button", class: "btn-tr principal" }, T.entrar(txt.nome));
    botao.addEventListener("click", () => {
      guardar("time", k);
      location.hash = "#inicio";
      desenharTudo();
    });
    return el("section", { class: "time tema-" + k + (timeAtual() === k && guardado("time", null) ? " escolhido" : ""), "aria-labelledby": "t-time-" + k },
      el("div", {},
        el("div", { class: "retrato", "aria-hidden": "true" }, personagem(t.desenho, "lider", "0 0 120 140"), personagem(t.mascote, "mascote", "0 0 100 100")),
        el("p", { class: "sobre-tr" }, T.time_rotulo),
        el("h2", { class: "nome-time", id: "t-time-" + k, translate: "no" }, txt.nome),
        el("p", { class: "estilo" }, txt.estilo),
        el("p", { class: "nota-tr" }, T.lider_de(t.lider, txt.mascote)),
        botao));
  };
  $("#times").replaceChildren(cartaoTime("b"), el("span", { class: "versus", "aria-hidden": "true" }, "VS"), cartaoTime("c"));
  const fala = (k, texto) => el("div", { class: "tema-" + k + " fala-time" },
    falaComo(k, el("p", {}, texto)));
  $("#exemplos").replaceChildren(
    el("div", { class: "exemplo" }, el("p", { class: "selo-tr" }, T.ex_certo), el("p", { class: "nota-tr" }, T.ex_certo_nota),
      fala(timeAtual(), T.ex_certo_fala)),
    el("div", { class: "exemplo" }, el("p", { class: "selo-tr neutro" }, T.ex_discutivel), el("p", { class: "nota-tr" }, T.ex_discutivel_nota),
      fala("b", T.ex_fala.b), fala("c", T.ex_fala.c)));
}

function desenharInicio() {
  // O líder abre a página; a lição do dia é a primeira com treino ainda não acertado (sem isso, a primeira lição).
  const licoes = estado.relatorio.licoes || [];
  const pendente = estado.treinos.findIndex((t) => t.atual && t.licao && !estado.progresso.certos.includes(t.id));
  const n = pendente >= 0 ? estado.treinos[pendente].licao : 1;
  const treino = pendente >= 0 ? pendente : (treinosDaLicao(n)[0] || {}).i;
  const licao = licoes[n - 1] || licoes[0];
  const vezes = licao ? (licao.texto.match(/#\d+/g) || []).filter((v, k, a) => a.indexOf(v) === k).length : 0;
  $("#inicio-fala").replaceChildren(falaDoLider(el("p", {}, T.inicio_fala(vezes))));

  const caixa = $("#licao-do-dia");
  if (!licao) {
    caixa.replaceChildren(el("p", { class: "nota-tr" }, T.sem_relatorio));
  } else {
    const botao = treino !== undefined
      ? el("button", { type: "button", class: "btn-tr principal" }, T.treinar)
      : el("a", { class: "btn-tr principal", href: `#licao-${n}` }, T.ler_licao);
    if (treino !== undefined) botao.addEventListener("click", () => abrirTreino(treino));
    const t = treino !== undefined ? estado.treinos[treino] : null;
    const mao = t ? Object.keys(t.estado.eu.mao).slice(0, 3) : [];
    caixa.replaceChildren(
      emLinha(regraEExcecao(licao.titulo)[0], el("p", { class: "regra", lang: "pt-BR" })),
      el("p", { class: "nota-tr" }, T.origem_licao(n)),
      botao,
      mao.length ? el("div", { class: "amostra", "aria-hidden": "true" }, ...mao.map((c) => cartaReal(c, (t.tipos || {})[c]))) : null);
  }

  // Partidas, da mais nova para a mais antiga: a carta do oponente, o resultado e os prizes de cada lado.
  const lista = $("#partidas");
  $("#deck-atual").textContent = estado.deck ? T.deck(estado.deck) : T.sem_deck;
  const pips = (tomados, classe) => el("span", { class: classe }, ...Array.from({ length: 6 }, (_, k) => el("i", { class: k < tomados ? "on" : "" })));
  lista.replaceChildren(...[...estado.partidas].reverse().map((p) => el("li", {}, el("a", { href: `#partida-${p.id}` },
    p.carta ? cartaReal(p.carta, "pokemon", { "aria-hidden": "true" }) : versoTr(),
    el("p", { class: "nome" },
      el("span", { class: "res " + (p.resultado === "vitoria" ? "v" : "d"), "aria-label": p.resultado === "vitoria" ? T.vitoria : p.resultado === "derrota" ? T.derrota : T.sem_resultado },
        p.resultado === "vitoria" ? "V" : p.resultado === "derrota" ? "D" : "?"),
      `#${p.id} ${T.contra(p.arquetipo)}`, el("span", { class: "det" }, T.linha_partida(p))),
    el("div", { class: "pips", role: "img", "aria-label": T.prizes(p.prizes[0], p.prizes[1]) }, pips(p.prizes[0], "eu"), pips(p.prizes[1], "ele"))))));
  if (!estado.partidas.length) lista.replaceChildren(el("li", { class: "vazio" }, T.sem_partidas));

  // Placar da semana: o XP desta semana joga pelo seu time; o rival joga com o XP da semana passada.
  const sem = estado.progresso.semana || { xp: 0, anterior: 0, faltam_dias: 0 };
  const meu = timeAtual(), rival = meu === "b" ? "c" : "b";
  // Treinos novos (cada um vale XP_POR_TREINO = 20) para passar a semana passada.
  const total = sem.xp + sem.anterior, faltam = Math.floor((sem.anterior - sem.xp) / 20) + 1;
  const cabo = el("span", { class: "cabo", role: "img", "aria-label": T.semana_aria(sem.xp, sem.anterior) }, el("i"));
  $("#semana").replaceChildren(
    el("div", { class: "cab" }, el("h2", { class: "sobre-tr", id: "t-semana" }, T.semana_titulo(sem.faltam_dias)), personagem(TIMES[meu].mascote, "mascote-mini", "0 0 100 100")),
    el("div", { class: "duelo" },
      el("div", {}, el("span", {}, T.voce_lado(T.times[meu].nome)), el("strong", {}, String(sem.xp), el("small", {}, " XP"))),
      el("span", { class: "x" }, "x"),
      el("div", { class: "rival tema-" + rival }, el("span", {}, T.rival_lado(T.times[rival].nome)), el("strong", {}, String(sem.anterior), el("small", {}, " XP")))),
    cabo,
    el("p", { class: "nota-tr" }, sem.xp > sem.anterior ? T.semana_frente : sem.xp === sem.anterior && sem.xp > 0 ? T.semana_empate
      : T.semana_atras(faltam)));
  cabo.firstChild.style.width = `${total ? (100 * sem.xp) / total : 50}%`; // CSSOM: a CSP barra style=""
  cabo.classList.add("rival-" + rival);

  // Placar: geral e por ordem, com a fatia de vitórias; depois os matchups.
  const pn = estado.painel;
  const celula = (rotulo, vd) => {
    const total = vd.vitorias + vd.derrotas, fatia = el("i");
    fatia.style.width = `${total ? (100 * vd.vitorias) / total : 0}%`;
    return el("div", {}, el("dt", {}, rotulo), el("dd", {}, String(vd.vitorias), el("small", {}, "V "), String(vd.derrotas), el("small", {}, "D")),
      el("span", { class: "fatia", "aria-hidden": "true" }, fatia));
  };
  $("#placar").replaceChildren(...(pn ? [celula(T.geral, pn), celula(T.em_primeiro, pn.primeiro), celula(T.em_segundo, pn.segundo)] : []));
  $("#placar").nextElementSibling?.remove();
  if (pn && pn.matchups.length) {
    $("#placar").after(el("ul", { class: "matchups-tr" }, ...pn.matchups.map((m) =>
      el("li", {}, el("span", {}, m.arquetipo), el("span", { class: "nota-tr" }, T.matchup(m))))));
  }

  // Padrões de decisão, com o status como selo.
  const classe = (st) => (st.startsWith("corrigido") ? "" : st.startsWith("em treino") ? "" : "ruim");
  const rotulo = (st) => { const chave = Object.keys(T.status).find((k) => st.startsWith(k)); return chave ? st.replace(chave, T.status[chave]) : st; };
  $("#padroes").replaceChildren(...estado.padroes.map((p) => el("li", {},
    el("div", { class: "cab", lang: "pt-BR" }, p.padrao, el("span", { class: "selo-tr " + classe(p.status) }, rotulo(p.status))),
    el("p", { class: "nota-tr", lang: "pt-BR" }, p.regra))));
  if (!estado.padroes.length) $("#padroes").replaceChildren(el("li", { class: "vazio" }, T.sem_padroes));
}

/** "Regra. Exceção: …" → [regra, "Exceção: …"]. Os títulos das lições trazem a exceção no fim. */
function regraEExcecao(titulo) {
  const m = titulo.match(/^(.*?)\s*(Exceç(?:ão|ões):.*)$/s);
  return m ? [m[1], m[2]] : [titulo, ""];
}
/** Lições já abertas, por relatório (só neste navegador): a trilha mostra o passo como feito. */
const chaveLidas = () => "lidas:" + (estado.relatorio.arquivo || "");
const licoesLidas = () => { try { return JSON.parse(guardado(chaveLidas(), "[]")); } catch (_) { return []; } };

/** A trilha: cada lição é uma fileira de cartas (ler a lição, depois os treinos). O próximo passo fica aceso. */
function desenharTrilha() {
  const licoes = estado.relatorio.licoes || [];
  const raiz = $("#trilha");
  if (!licoes.length && !estado.treinos.length) return raiz.replaceChildren(el("p", { class: "cartao-tr" }, T.sem_relatorio));
  const lidas = licoesLidas();
  const grupos = licoes.map((l, k) => ({ n: k + 1, titulo: l.titulo, treinos: treinosDaLicao(k + 1) }));
  const soltos = estado.treinos.map((t, i) => ({ t, i })).filter(({ t }) => !t.atual || !t.licao || t.licao > licoes.length);
  if (soltos.length) grupos.push({ n: 0, titulo: T.outros_treinos, treinos: soltos });
  // O passo aceso: a primeira lição não lida ou o primeiro treino não acertado, na ordem da trilha.
  const passos = grupos.flatMap((g) => [...(g.n ? [{ licao: g.n }] : []), ...g.treinos.map((x) => ({ treino: x.i }))]);
  const agora = passos.find((p) => (p.licao ? !lidas.includes(p.licao) : !estado.progresso.certos.includes(estado.treinos[p.treino].id)));

  const passoLicao = (n) => {
    const feito = lidas.includes(n), aceso = agora && agora.licao === n;
    return el("li", {}, el("a", { class: "passo" + (feito ? " feito" : aceso ? " agora" : ""), href: `#licao-${n}` },
      el("span", { class: "moldura" }, versoTr(), feito ? el("span", { class: "marca-feito", "aria-hidden": "true" }, "✓") : null),
      el("span", {}, T.no_licao), feito ? el("span", { class: "so-leitor" }, ` (${T.lido})`) : null));
  };
  const passoTreino = ({ t, i }) => {
    const feito = estado.progresso.certos.includes(t.id), aceso = agora && agora.treino === i;
    const ativo = t.estado.oponente.ativo;
    const a = el("a", { class: "passo" + (feito ? " feito" : aceso ? " agora" : ""), href: "#treino" },
      el("span", { class: "moldura" }, ativo ? cartaReal(ativo, (t.tipos || {})[ativo], { "aria-hidden": "true" }) : versoTr(),
        feito ? el("span", { class: "marca-feito", "aria-hidden": "true" }, "✓") : null),
      el("span", {}, T.no_treino(t)), feito ? el("span", { class: "so-leitor" }, ` (${T.feito})`) : null);
    a.addEventListener("click", (e) => { e.preventDefault(); abrirTreino(i); });
    return el("li", {}, a);
  };
  const unidades = grupos.map((g) => {
    const [regra, excecao] = g.n ? regraEExcecao(g.titulo) : [g.titulo, ""];
    return el("section", { class: "unidade-tr" },
      el("div", {}, g.n ? el("p", { class: "numero" }, String(g.n).padStart(2, "0")) : null,
        emLinha(regra, el("h2", { lang: "pt-BR" })), excecao ? emLinha(excecao, el("p", { class: "nota-tr", lang: "pt-BR" })) : null),
      el("ol", { class: "fileira" }, ...(g.n ? [passoLicao(g.n)] : []), ...g.treinos.map(passoTreino),
        g.treinos.length ? null : el("li", {}, el("span", { class: "passo" }, el("span", { class: "moldura" }, el("span", { class: "cr casa num", "aria-hidden": "true" }, "+")), T.em_breve))));
  });
  raiz.replaceChildren(falaDoLider(el("p", {}, T.trilha_fala(licoes.length))), ...unidades);
}

// ---------- lição (uma página por lição do relatório) ----------
function licaoAtual() {
  const m = location.hash.match(/^#licao-(\d+)$/);
  return m ? Number(m[1]) : 0;
}
/** Os tópicos da lição ("- **Onde:** …") viram partes com rótulo; o que vem recuado embaixo é o corpo. */
function partesDaLicao(texto) {
  const partes = [];
  for (const linha of texto.split("\n")) {
    const m = linha.match(/^- \*\*(.+?):?\*\*:?\s*(.*)$/);
    if (m) partes.push({ rotulo: m[1], linhas: [m[2]] });
    else if (partes.length) partes[partes.length - 1].linhas.push(linha.replace(/^ {2}/, ""));
    else if (linha.trim()) partes.push({ rotulo: "", linhas: [linha] });
  }
  return partes;
}
function desenharLicao() {
  const n = licaoAtual(), l = (estado.relatorio.licoes || [])[n - 1], raiz = $("#licao");
  $("#t-licao").textContent = T.licao_n(String(n || "").padStart(2, "0"));
  const voltar = el("a", { class: "volta-tr", href: "#trilha" }, "‹ " + T.voltar_trilha);
  if (!l) return raiz.replaceChildren(voltar, el("p", { class: "cartao-tr" }, n ? T.licao_nao_existe : T.sem_relatorio));
  if (telaAtual() === "licao" && !licoesLidas().includes(n)) guardar(chaveLidas(), JSON.stringify([...licoesLidas(), n]));

  // Os tópicos do relatório ("- **Feito:** …") viram cartões; o feito e a alternativa ficam lado a lado.
  const [regra, excecao] = regraEExcecao(l.titulo);
  const partes = partesDaLicao(l.texto);
  const acha = (re) => partes.find((p) => re.test(p.rotulo));
  const feito = acha(/^feito/i), alternativa = acha(/^alternativa/i), porque = acha(/^por qu/i), onde = acha(/^onde/i);
  const cartao = (parte, classe) => el("section", { class: "cartao-tr " + classe, lang: "pt-BR" },
    parte.rotulo ? el("p", { class: "sobre-tr" }, parte.rotulo) : null, prosa(parte.linhas.join("\n")));
  const treino = treinosDaLicao(n)[0];
  const botao = treino && el("button", { type: "button", class: "btn-tr principal" }, T.treinar_licao);
  if (botao) botao.addEventListener("click", () => abrirTreino(treino.i));
  raiz.replaceChildren(voltar,
    el("header", { class: "enunciado-tr" }, emLinha(regra, el("p", { class: "regra", lang: "pt-BR" })),
      excecao ? emLinha(excecao, el("p", { class: "excecao", lang: "pt-BR" })) : null),
    falaDoLider(el("p", {}, T.licao_fala)),
    onde ? cartao(onde, "") : null,
    feito || alternativa ? el("div", { class: "comparar-tr" }, feito ? cartao(feito, "feita") : null, alternativa ? cartao(alternativa, "melhor") : null) : null,
    porque ? cartao(porque, "porque") : null,
    ...partes.filter((p) => ![feito, alternativa, porque, onde].includes(p)).map((p) => cartao(p, "")),
    el("div", { class: "fecho-tr" }, botao || el("p", { class: "nota-tr" }, T.sem_treino)));
}

// ---------- treino: a mesa no estilo do TCG Live (ver DESIGN.md, "Direção do redesenho") ----------
// Os times escolhem o tema e quem ensina. A escolha do time chega com a tela de boas-vindas; até lá vale o
// que estiver guardado (padrão: Faísca).
const TIMES = {
  b: { lider: "Rai", desenho: "lider-faisca", mascote: "moeda" },
  c: { lider: "Lume", desenho: "lider-aurora", mascote: "dado" },
};
const guardado = (chave, padrao) => { try { return localStorage.getItem(chave) ?? padrao; } catch (_) { return padrao; } };
const guardar = (chave, valor) => { try { localStorage.setItem(chave, valor); } catch (_) { /* vale só nesta visita */ } };
const timeAtual = () => (guardado("time", "b") === "c" ? "c" : "b");
/** Tamanho da mesa escolhido pelo jogador: de 1 (o padrão, nunca menor) a 1,6. */
const escalaMesa = () => Math.min(1.6, Math.max(1, Number(guardado("escala-mesa", "1")) || 1));

/** Um desenho de personagens.svg. Os líderes têm viewBox 0 0 120 140; o rosto é um recorte dele. */
function personagem(id, classe, viewBox) {
  const NS = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(NS, "svg");
  svg.setAttribute("viewBox", viewBox);
  svg.setAttribute("class", classe);
  svg.setAttribute("aria-hidden", "true");
  const uso = document.createElementNS(NS, "use");
  uso.setAttribute("href", "/personagens.svg#" + id);
  uso.setAttribute("width", id.startsWith("lider") ? "120" : "100");
  uso.setAttribute("height", id.startsWith("lider") ? "140" : "100");
  svg.append(uso);
  return svg;
}
const mascoteDoTime = (feliz) => personagem(TIMES[timeAtual()].mascote + (feliz ? "-feliz" : ""), "mascote-time", "0 0 100 100");
/** O líder do time fala: rosto, nome e o que ele diz. */
const falaDoLider = (...conteudo) => falaComo(timeAtual(), ...conteudo);
function falaComo(k, ...conteudo) {
  const time = TIMES[k];
  return el("div", { class: "tr-fala" }, personagem(time.desenho, "rosto", "22 30 76 76"),
    el("div", { class: "tr-balao" }, el("b", { class: "quem", translate: "no" }, time.lider), ...conteudo));
}

/** A arte real da carta, servida pelo próprio servidor (cache em dados/cartas/). Sem imagem, a carta desenhada. */
function cartaReal(nome, tipo, atributos = {}) {
  const botao = atributos.tag === "button";
  const e = el(botao ? "button" : "span", { class: "cr", lang: "en", translate: "no", "data-nome": nome, "data-tipo": tipo || "",
    ...(botao ? { type: "button" } : {}), ...Object.fromEntries(Object.entries(atributos).filter(([k]) => k !== "tag")) });
  const img = el("img", { src: `/cartas/${encodeURIComponent(nome)}.png`, alt: botao ? "" : nome });
  img.addEventListener("error", () => img.replaceWith(carta(nome, tipo)), { once: true });
  e.append(img);
  return e;
}
/** Carta da mesa que só serve para ver de perto: um toque abre a carta grande. */
const cartaParaVer = (nome, tipo) => cartaReal(nome, tipo, { tag: "button", "data-ver": "", "aria-label": T.ver_carta(nome) });
const versoTr = () => el("span", { class: "cr verso-tr", "aria-hidden": "true" });
const casaVazia = () => el("span", { class: "cr casa", "aria-hidden": "true" });
const soma = (cartas) => Object.values(cartas || {}).reduce((a, b) => a + b, 0);

/** Cartas da mão que ainda não entraram na linha: {nome: cópias}. As que vieram de uma busca não contam. */
function maoRestante(t) {
  const mao = { ...t.estado.eu.mao };
  for (const c of estado.linha) if (!c.de) mao[c.nome] -= 1;
  return mao;
}

/** Um lado da mesa. quem: "dele" (em cima) ou "meu" (embaixo). */
function ladoDaMesa(t, S, quem) {
  const tipos = t.tipos || {};
  // O log não diz onde cada Energia ou Ferramenta está presa: elas ficam juntas em "Também em jogo".
  // Pokémon do Banco um por um (cada um ocupa uma casa); o resto, uma carta por nome com o número de cópias.
  const banco = [], soltos = [];
  for (const n of Object.keys(S.campo).sort()) {
    const qtd = S.campo[n] - (n === S.ativo ? 1 : 0);
    if (qtd < 1 || tipos[n] === "estadio") continue;
    if (tipos[n] === "pokemon") for (let k = 0; k < qtd; k++) banco.push(n);
    else soltos.push([n, qtd]);
  }
  const nomesDescarte = Object.keys(S.descarte || {}), nDescarte = soma(S.descarte);
  const botaoDescarte = (classe) => {
    const b = el("button", { type: "button", class: classe, "aria-label": T.ver_descarte(quem, nDescarte) },
      classe === "pilha" ? (nDescarte ? cartaReal(nomesDescarte[nomesDescarte.length - 1], tipos[nomesDescarte[nomesDescarte.length - 1]]) : casaVazia()) : T.descarte_n(nDescarte),
      classe === "pilha" ? el("b", {}, String(nDescarte)) : null);
    b.addEventListener("click", () => abrirDescarte(S, quem, tipos));
    return b;
  };
  const prizes = el("div", { class: "pilhas" }, el("span", { class: "rotulo" }, T.prizes_de(quem, S.prizes)),
    el("div", { class: "prizes", "aria-hidden": "true" }, ...Array.from({ length: S.prizes }, versoTr)));
  const pilhas = el("div", { class: "pilhas" },
    el("span", { class: "rotulo" }, T.deck_n(S.deck)), el("span", { class: "pilha", "aria-hidden": "true" }, versoTr(), el("b", {}, String(S.deck))),
    el("span", { class: "rotulo" }, T.descarte_n(nDescarte)), botaoDescarte("pilha"));
  const ativo = el("div", { class: "ativo" }, S.ativo ? cartaParaVer(S.ativo, tipos[S.ativo]) : casaVazia());
  const bancoEl = el("div", { class: "banco", role: "group", "aria-label": T.banco_de(quem) },
    ...banco.map((n) => cartaParaVer(n, tipos[n])), ...Array.from({ length: Math.max(0, 5 - banco.length) }, casaVazia));
  const soltosEl = soltos.length ? el("div", { class: "solto", title: T.tambem_dica },
    el("span", { class: "rotulo" }, T.tambem_em_jogo), ...soltos.map(([n, q]) => {
      const c = cartaParaVer(n, tipos[n]);
      if (q > 1) c.append(el("span", { class: "vezes", "aria-hidden": "true" }, `${q}×`));
      if (q > 1) c.setAttribute("aria-label", `${T.ver_carta(n)} (${q}×)`);
      return c;
    })) : null;
  const maoDele = quem === "dele" ? el("div", { class: "mao-dele" },
    el("div", { class: "leque", "aria-hidden": "true" }, ...Array.from({ length: Math.min(S.mao_n, 10) }, versoTr)),
    el("span", { class: "rotulo" }, T.mao_dele(S.mao_n))) : null;
  return el("section", { class: "lado " + quem, "aria-label": quem === "meu" ? T.voce : T.oponente },
    prizes,
    el("div", { class: "campo" }, ...(quem === "dele" ? [maoDele, bancoEl, ativo, soltosEl] : [ativo, bancoEl, soltosEl])),
    pilhas,
    // No celular as pilhas laterais somem; a contagem e o descarte ficam numa linha só.
    el("p", { class: "contagem" }, `${T.prizes_de(quem, S.prizes)} · ${T.deck_n(S.deck)} · `, botaoDescarte("link")));
}

/** A mesa do turno: oponente em cima, você embaixo, o Estádio no meio e a mão no rodapé, em leque. */
function mesaDoTreino(t, jogavel) {
  const E = t.estado.eu, tipos = t.tipos || {}, estadio = t.estado.estadio;
  const restante = jogavel ? maoRestante(t) : { ...E.mao }, cartasDaMao = [];
  for (const n of Object.keys(E.mao).sort()) for (let k = 0; k < restante[n]; k++) cartasDaMao.push(n);
  const mao = cartasDaMao.map((n, k) => {
    const li = el("li", {},
      jogavel ? cartaReal(n, tipos[n], { tag: "button", class: "cr jogar", "aria-label": T.jogar(n), "data-chave": "mao:" + n }) : cartaReal(n, tipos[n]),
      el("button", { type: "button", class: "info", "data-ver": "", "data-nome": n, "data-tipo": tipos[n] || "", "aria-label": T.ver_carta(n) }, "i"));
    // Leque como no jogo: as cartas das pontas giram e descem um pouco. Entra pelo CSSOM (a CSP barra style="").
    const meio = (cartasDaMao.length - 1) / 2;
    li.style.setProperty("--giro", `${(k - meio) * 3.5}deg`);
    li.style.setProperty("--desce", `${Math.abs(k - meio) * 5}px`);
    return li;
  });
  for (let k = 0; k < E.mao_oculta; k++) mao.push(el("li", {}, el("span", { class: "cr verso-tr", role: "img", "aria-label": T.carta_oculta })));
  // Estádio Lendário (ex.: Legendary Pyroduct) tem duas metades; a direita sai de cartas/impressoes.txt.
  const metades = estadio ? [cartaParaVer(estadio, "estadio")] : [];
  if (estadio && estadio.startsWith("Legendary ")) { // Estádio Lendário: duas metades
    const direita = cartaReal(`${estadio} (direita)`, "estadio", { "aria-hidden": "true" });
    direita.querySelector("img").addEventListener("error", () => direita.remove(), { once: true });
    metades.push(direita);
  }
  return el("section", { class: "mesa-tr" },
    ladoDaMesa(t, t.estado.oponente, "dele"),
    el("div", { class: "meio" }, el("div", { class: "estadio-tr" }, el("span", { class: "metades" }, ...(metades.length ? metades : [casaVazia()])),
      el("div", {}, el("span", { class: "rotulo" }, T.estadio), el("strong", { lang: "en", translate: "no" }, estadio || T.nenhum)))),
    ladoDaMesa(t, E, "meu"),
    el("ul", { class: "mao-tr", "aria-label": T.sua_mao }, ...mao));
}

/** Diálogo único do treino: o descarte, a carta grande ou a explicação do professor. */
function gaveta(titulo, ...conteudo) {
  const d = $("#gaveta");
  d.replaceChildren(el("div", { class: "tr-gaveta-in" },
    el("header", {}, el("h2", { id: "gaveta-titulo" }, titulo),
      el("button", { type: "button", class: "fechar-tr", "aria-label": T.fechar, "data-fechar": "" }, "×")),
    ...conteudo));
  if (!d.open) d.showModal();
  return d;
}
function abrirDescarte(S, quem, tipos = {}) {
  const lista = Object.entries(S.descarte || {}).map(([n, q]) =>
    el("li", {}, cartaParaVer(n, tipos[n]), q > 1 ? el("span", { class: "vezes" }, `${q}×`) : null));
  gaveta(`${T.descarte_de(quem)} · ${soma(S.descarte)}`, lista.length ? el("ul", { class: "grade" }, ...lista) : el("p", {}, T.nenhum));
}
/** A carta grande, para ler; o botão pede ao professor o resumo da carta (cartas/<nome>.md). */
function abrirCarta(nome, tipo) {
  const explicacao = el("div", { class: "explicacao", "aria-live": "polite" });
  const botao = el("button", { type: "button", class: "btn-tr" }, T.professor_explica);
  botao.addEventListener("click", async () => {
    botao.remove();
    explicacao.replaceChildren(el("p", {}, T.carregando));
    try {
      const r = await api(`/api/cartas?nome=${encodeURIComponent(nome)}`);
      explicacao.replaceChildren(falaDoLider(el("p", { class: "titulo-carta", lang: "pt-BR" }, r.titulo), prosa(r.texto)));
    } catch (_) {
      explicacao.replaceChildren(falaDoLider(el("p", {}, T.sem_resumo)));
    }
  });
  gaveta(nome, el("div", { class: "carta-grande" }, cartaReal(nome, tipo), el("div", { class: "lado-texto" }, botao, explicacao)));
}

// Passar o mouse sobre uma carta a amplia no canto oposto da tela, para ler (só com mouse; no toque, o toque abre a carta).
let lupaTempo = 0;
function ligarLupa(raiz) {
  if (!matchMedia("(hover: hover) and (pointer: fine)").matches) return;
  const lupa = $("#lupa");
  raiz.addEventListener("mouseover", (e) => {
    const c = e.target.closest(".cr[data-nome]");
    if (!c || !c.querySelector("img")) return;
    clearTimeout(lupaTempo);
    lupaTempo = setTimeout(() => {
      lupa.replaceChildren(el("img", { src: c.querySelector("img").src, alt: "" }));
      lupa.classList.toggle("esquerda", c.getBoundingClientRect().left > innerWidth / 2);
      lupa.hidden = false;
    }, 250);
  });
  raiz.addEventListener("mouseout", (e) => {
    if (e.relatedTarget && e.target.closest(".cr[data-nome]") === e.relatedTarget.closest?.(".cr[data-nome]")) return;
    clearTimeout(lupaTempo);
    lupa.hidden = true;
  });
}

/** Muda a linha, redesenha e devolve o foco ao mesmo lugar (a carta tocada ou a linha). */
function mexerNaLinha(mudar, recado, chave) {
  mudar();
  estado.avisoLinha = "";
  desenharTreino();
  $("#treino-recado").textContent = recado;
  ($(`#treino [data-chave="${CSS.escape(chave)}"]`) || $("#linha")).focus({ preventScroll: true });
}
/** Joga uma carta da mão. Se ela é uma busca do treino (ex.: Pokégear 3.0), pede ao servidor o sorteio do que ela mostra. */
async function jogarCarta(t, nome) {
  mexerNaLinha(() => estado.linha.push({ nome }), T.entrou(nome), "mao:" + nome);
  if (!t.buscas.some((b) => b.carta === nome) || estado.reveladas[nome]) return;
  try {
    estado.reveladas[nome] = await api("/api/treinos/revelar", { treino: t.id, carta: nome });
    desenharTreino();
    $("#treino .revelada")?.scrollIntoView({ block: "nearest" }); // no celular ela fica acima da mesa
  } catch (erro) {
    estado.avisoLinha = erro.message;
    desenharTreino();
  }
}
/** Tira uma carta da linha. Tirar a busca tira junto o que veio dela e esquece o sorteio. */
function tirarDaLinha(k) {
  const c = estado.linha[k];
  mexerNaLinha(() => {
    estado.linha.splice(k, 1);
    if (!c.de && estado.reveladas[c.nome] && !estado.linha.some((x) => x.nome === c.nome && !x.de)) {
      delete estado.reveladas[c.nome];
      estado.linha = estado.linha.filter((x) => x.de !== c.nome);
    }
  }, T.saiu(c.nome), "linha:" + Math.max(0, k - 1));
}

function desenharTreino() {
  const raiz = $("#treino"), n = estado.treinos.length;
  aplicarModo();
  if (!n) return raiz.replaceChildren(el("p", { class: "grupo nota" }, estado.avisoTreinos || T.sem_treinos));
  const i = Math.min(estado.treinoAtual, n - 1), t = estado.treinos[i], r = estado.resposta;
  const porCartas = t.modo === "cartas", tipos = t.tipos || {};
  const licao = t.licao && t.atual && (estado.relatorio.licoes || [])[t.licao - 1];

  // Topo: sair, os treinos como prizes (o resolvido brilha), sequência, XP e o tamanho da mesa.
  const escala = el("input", { type: "range", min: "1", max: "1.6", step: "0.1", value: String(escalaMesa()), "aria-label": T.tamanho_mesa });
  const topo = el("header", { class: "tr-topo" },
    el("a", { class: "sair", href: "#trilha", "aria-label": T.sair_treino }, "×"),
    el("div", { class: "premios", role: "img", "aria-label": T.treino_n(i + 1, n) }, ...estado.treinos.slice(0, 12).map((x, k) =>
      el("span", { class: "cr verso-tr" + (estado.progresso.certos.includes(x.id) ? " pego" : "") + (k === i ? " agora" : "") }))),
    el("span", { class: "nota-tr" }, T.treino_n(i + 1, n)),
    el("span", { class: "vazio" }),
    el("label", { class: "tamanho" }, el("span", {}, T.tamanho_mesa), escala),
    el("span", { class: "ficha-tr" }, T.sequencia(estado.progresso.sequencia)),
    el("span", { class: "ficha-tr" }, T.xp(estado.progresso.xp)));

  // Painel: quem é o oponente, o pedido e o líder contando a situação; a dica é a regra da lição.
  const situacao = el("div", { class: "cartao-tr" },
    el("p", { class: "contra" }, T.partida_turno(t)),
    r ? null : el("h2", { class: "titulo-tr" }, T.sua_vez),
    r ? null : el("p", { class: "pedido" }, porCartas ? T.pedido_cartas : T.sua_vez_escolha),
    falaDoLider(el("p", { lang: "pt-BR" }, t.contexto)),
    !r && estado.dica && licao ? emLinha(licao.titulo, el("p", { class: "dica-tr", lang: "pt-BR" }, el("strong", {}, T.dica_rotulo + ": "))) : null);

  // A linha montada (cartas da mão e o que veio das buscas), com casas vazias até 3.
  const linha = estado.linha.map((c, k) => {
    const b = cartaReal(c.nome, tipos[c.nome] || (estado.reveladas[c.de]?.tipos || {})[c.nome],
      { tag: "button", "aria-label": T.tirar(c.nome, k + 1), "data-chave": "linha:" + k });
    b.append(el("span", { class: "ordem", "aria-hidden": "true" }, String(k + 1)));
    b.addEventListener("click", () => tirarDaLinha(k));
    return el("li", {}, b);
  });
  for (let k = linha.length; k < 3; k++) linha.push(el("li", {}, el("span", { class: "cr casa num", "aria-hidden": "true" }, String(k + 1))));

  // O que cada busca mostrou (sorteio do servidor). Tocar numa carta continua a linha com ela.
  const revelacoes = Object.entries(estado.reveladas).map(([busca, rev]) => el("div", { class: "revelada" },
    el("p", { class: "sobre-tr" }, T.busca_titulo(busca, rev.cartas.length)),
    el("ul", {}, ...rev.cartas.map((nome) => {
      // Só dá para pegar o que a carta permite (o Pokégear pega Apoiador) e uma carta por busca.
      const pode = !r && (!rev.pega || rev.tipos[nome] === rev.pega) && !estado.linha.some((c) => c.de === busca);
      const b = cartaReal(nome, rev.tipos[nome], { tag: "button", "aria-label": T.pegar(nome), disabled: pode ? null : true });
      b.addEventListener("click", () => mexerNaLinha(() => estado.linha.push({ nome, de: busca }), T.entrou(nome), "linha:" + estado.linha.length));
      return el("li", {}, b);
    })),
    el("p", { class: "nota-tr" }, T.busca_nota(rev.de) + (r ? "" : " " + (rev.pega ? T.busca_dica_tipo(T.tipos[rev.pega]) : T.busca_dica)))));

  const msg = el("p", { class: "falha-tr", role: "alert" }, estado.avisoLinha);
  const botao = (id, classe, texto) => el("button", { type: "button", class: "btn-tr " + classe, id }, texto);
  const opcoes = !porCartas ? el("fieldset", { class: "alts-tr" }, el("legend", { class: "so-leitor" }, T.alternativas),
    ...(r ? r.textos : t.alternativas).map((texto, k) => el("label", { class: "alt-tr" + (r ? (k === r.certa ? " certa" : k === r.escolhida ? " errada" : "") : "") },
      el("input", { type: "radio", name: "alternativa", value: k, checked: r ? k === r.escolhida : false, disabled: !!r }),
      el("span", { lang: "pt-BR" }, texto, r && (k === r.certa || k === r.escolhida) ? el("span", { class: "porque" }, r.explicacoes[k]) : null)))) : null;

  const acao = r ? null : el("form", { class: "acao-tr", novalidate: true },
    porCartas ? el("div", { class: "linha-tr", id: "linha", tabindex: "-1", role: "group", "aria-label": T.sua_linha }, el("p", { class: "sobre-tr" }, T.sua_linha), el("ol", {}, ...linha)) : opcoes,
    msg,
    el("div", { class: "botoes-tr" },
      licao && !estado.dica ? botao("dica", "neutro", T.dica) : null,
      porCartas && estado.linha.length ? botao("limpar", "neutro", T.limpar) : null,
      el("button", { type: "submit", class: "btn-tr principal" }, porCartas ? T.conferir_linha : T.conferir)));

  const veredito = r ? el("div", { class: "veredito-tr " + (r.acertou ? "certo" : "errado"), role: "status" },
    el("div", { class: "cabeca" }, mascoteDoTime(r.acertou),
      el("div", {}, el("p", { class: "sobre-tr" }, r.acertou ? T.veredito_certo : T.veredito_errado), el("p", { class: "titulo-tr" }, r.acertou ? T.acertou : T.errou)),
      r.ganhouXP ? el("span", { class: "moeda-xp" }, el("b", {}, `+${r.ganhouXP}`), "XP") : null),
    // O líder comenta pelo estilo do time só quando o conselho marcou a decisão como discutível.
    r.discutivel && r.estilos
      ? falaDoLider(el("span", { class: "selo-tr neutro" }, T.discutivel_selo), el("p", { lang: "pt-BR" }, r.estilos[timeAtual() === "b" ? "faisca" : "aurora"]))
      : falaDoLider(el("p", {}, T.caminho_claro)),
    el("div", { class: "botoes-tr" }, botao("de-novo", r.acertou ? "neutro" : "principal", T.de_novo),
      botao("proximo", r.acertou ? "principal" : "neutro", n > 1 ? T.proximo : T.continuar))) : null;

  // Depois da resposta: a melhor linha e o porquê; se a sua foi outra, ela também, com o porquê.
  const explicacao = r && porCartas ? el("div", { class: "cartao-tr" },
    ...[...new Set([r.certa, r.escolhida])].map((k) => el("div", { class: "alt-tr " + (k === r.certa ? "certa" : "errada") },
      el("p", { class: "sobre-tr" }, k === r.certa ? T.melhor_linha : T.sua_linha),
      el("p", { lang: "pt-BR" }, r.textos[k]), el("p", { class: "porque", lang: "pt-BR" }, r.explicacoes[k])))) : null;
  // Os ramos de cada busca: o que pode vir, a chance e a melhor jogada em cada caso.
  const ramos = r && (r.buscas || []).length ? el("div", { class: "cartao-tr" }, ...r.buscas.map((b) => {
    const vistas = estado.reveladas[b.carta]?.cartas;
    const caiu = vistas && (b.ramos.find((x) => x.carta && vistas.includes(x.carta)) || b.ramos.find((x) => !x.carta));
    return el("div", { class: "ramos" }, el("p", { class: "sobre-tr" }, T.ramos_titulo(b.carta)),
      el("ol", {}, ...b.ramos.map((x) => el("li", { class: x === caiu ? "caiu" : "" },
        el("strong", { class: "chance" }, T.chance(x.chance)),
        el("div", {}, el("p", { lang: "pt-BR" }, x.se, x === caiu ? el("span", { class: "selo-tr" }, T.na_simulacao) : null),
          el("p", { class: "melhor", lang: "pt-BR" }, el("strong", {}, T.melhor_linha + ": "), x.melhor))))));
  })) : null;

  const painel = el("aside", { class: "painel-tr" }, situacao, veredito, explicacao, ramos, ...revelacoes, acao,
    el("p", { class: "nota-tr" }, T.sem_hindsight + (porCartas && !r ? " " + T.linha_dica : "")));

  acao?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const marcada = acao.querySelector("input:checked");
    if (porCartas && !estado.linha.length) { msg.textContent = T.linha_obrigatoria; return; }
    if (!porCartas && !marcada) { msg.textContent = T.escolha; acao.querySelector("input").focus(); return; }
    const enviar = acao.querySelector("button[type=submit]");
    if (enviar.getAttribute("aria-busy")) return;
    enviar.setAttribute("aria-busy", "true");
    try {
      const antes = estado.progresso.xp;
      const dados = await api("/api/treinos/responder",
        porCartas ? { treino: t.id, jogadas: estado.linha.map((c) => c.nome) } : { treino: t.id, alternativa: Number(marcada.value) });
      estado.progresso = dados.progresso;
      if (!dados.analisada) {
        estado.avisoLinha = T.nao_analisada;
        desenharTreino();
        $("#linha").focus({ preventScroll: true });
        return;
      }
      estado.resposta = { ...dados, ganhouXP: dados.progresso.xp - antes };
      desenharTudo();
      $("#treino .veredito-tr").scrollIntoView({ block: "nearest" });
      $("#proximo").focus({ preventScroll: true });
    } catch (erro) {
      enviar.removeAttribute("aria-busy");
      msg.textContent = erro.message;
    }
  });

  const artigo = el("article", { class: "tr" }, topo,
    el("div", { class: "palco-tr" }, mesaDoTreino(t, porCartas && !r), painel),
    el("p", { class: "so-leitor", id: "treino-recado", role: "status" }));
  // Mesa ampliada: o painel desce para baixo dela quando a tela não tem largura para os dois (ver .tr.grande).
  const aplicarEscala = (v) => { artigo.style.setProperty("--escala", String(v)); artigo.classList.toggle("grande", v >= 1.25); };
  aplicarEscala(escalaMesa());
  raiz.replaceChildren(artigo);

  escala.addEventListener("input", () => { guardar("escala-mesa", escala.value); aplicarEscala(Number(escala.value)); });
  for (const b of raiz.querySelectorAll(".mao-tr button.jogar")) b.addEventListener("click", () => jogarCarta(t, b.dataset.nome));
  artigo.addEventListener("click", (e) => {
    const ver = e.target.closest("[data-ver]");
    if (ver) abrirCarta(ver.dataset.nome, ver.dataset.tipo);
  });
  ligarLupa(artigo);
  $("#de-novo")?.addEventListener("click", () => abrirTreino(i));
  $("#proximo")?.addEventListener("click", () => (n > 1 ? abrirTreino((i + 1) % n) : (location.hash = "#trilha")));
  $("#limpar")?.addEventListener("click", () => mexerNaLinha(() => { estado.linha = []; estado.reveladas = {}; }, "", "linha:0"));
  $("#dica")?.addEventListener("click", () => { estado.dica = true; desenharTreino(); $("#treino .dica-tr").scrollIntoView({ block: "nearest" }); });
}

/** O relatório do conselho: veredito, as lições (com treino e página), perguntas e exercício abertos, o resto recolhido. */
function desenharRelatorio() {
  const r = estado.relatorio, raiz = $("#relatorio");
  if (!r.arquivo) return raiz.replaceChildren(el("p", { class: "cartao-tr" }, T.sem_relatorio));
  const veredito = r.secoes.find((s) => s.titulo === "Veredito");
  const abertas = r.secoes.filter((s) => /^(perguntas|exerc[ií]cio)/i.test(s.titulo));
  const blocos = [
    falaDoLider(el("p", {}, T.relatorio_fala)),
    el("header", { class: "cartao-tr veredito-rel", lang: "pt-BR" },
      el("p", { class: "sobre-tr" }, veredito ? veredito.titulo : T.aba_relatorio),
      el("h2", { class: "titulo-rel" }, r.titulo), veredito ? prosa(veredito.texto) : null,
      el("p", { class: "nota-tr" }, T.relatorio_arquivo(r.arquivo)))];
  r.licoes.forEach((l, k) => {
    const [regra, excecao] = regraEExcecao(l.titulo);
    const treino = treinosDaLicao(k + 1)[0];
    const botao = treino && el("button", { type: "button", class: "btn-tr principal" }, T.treinar_licao);
    if (botao) botao.addEventListener("click", () => abrirTreino(treino.i));
    blocos.push(el("section", { class: "cartao-tr licao-rel", lang: "pt-BR" },
      el("p", { class: "numero" }, String(k + 1).padStart(2, "0")),
      el("div", {}, emLinha(regra, el("h2", {})), excecao ? emLinha(excecao, el("p", { class: "nota-tr" })) : null),
      el("div", { class: "botoes-tr" }, botao || null, el("a", { class: "btn-tr", href: `#licao-${k + 1}` }, T.ler_licao))));
  });
  for (const s of abertas) blocos.push(el("section", { class: "cartao-tr aberta", lang: "pt-BR" }, el("p", { class: "sobre-tr" }, s.titulo), prosa(s.texto)));
  for (const s of r.secoes.filter((s) => s !== veredito && !abertas.includes(s))) {
    blocos.push(el("details", { class: "cartao-tr recolhida", lang: "pt-BR" },
      el("summary", {}, el("span", {}, s.titulo), icone("seta", "icone seta")), prosa(s.texto)));
  }
  raiz.replaceChildren(...blocos);
}

// ---------- revisão da partida, turno a turno (estilo Chess.com) ----------
function partidaAtual() {
  const m = location.hash.match(/^#partida-(\d{1,9})$/);
  return m ? Number(m[1]) : 0;
}
/** Selos na ordem do resumo: símbolo (como no xadrez) e classe de cor. "!?" é a jogada discutível. */
const SELOS = [["boa", "!"], ["boa_azar", "!"], ["discutivel", "!?"], ["imprecisao", "?!"], ["erro", "?"], ["pergunta", "…"], ["neutro", "·"]];
async function abrirRevisao(n) {
  if (!n) return;
  if (!estado.revisoes[n]) {
    $("#partida").replaceChildren(el("p", { class: "nota-tr" }, T.carregando));
    try {
      estado.revisoes[n] = await api(`/api/partidas/${n}/revisao`);
    } catch (erro) {
      return $("#partida").replaceChildren(el("a", { class: "volta-tr", href: "#inicio" }, "‹ " + T.aba_inicio), el("p", { class: "cartao-tr" }, erro.message));
    }
  }
  const r = estado.revisoes[n];
  const primeiro = r.decisoes.find((d) => d.turnos && r.mesas[d.turnos[0]]);
  estado.turnoRevisao = primeiro ? primeiro.turnos[0] : null;
  desenharRevisao();
}
function desenharRevisao() {
  const n = partidaAtual(), r = estado.revisoes[n], raiz = $("#partida");
  if (!r) return;
  const p = r.partida;
  $("#t-partida").textContent = T.revisao_titulo(n);
  const pips = (tomados, classe) => el("span", { class: classe }, ...Array.from({ length: 6 }, (_, k) => el("i", { class: k < tomados ? "on" : "" })));
  const contagem = SELOS.filter(([s]) => s !== "neutro").map(([s, simbolo]) => [s, simbolo, r.decisoes.filter((d) => d.selo === s).length]).filter(([, , q]) => q);
  const resumo = el("header", { class: "cartao-tr resumo-rev" },
    p.carta ? cartaReal(p.carta, "pokemon", { "aria-hidden": "true" }) : versoTr(),
    el("div", {},
      el("p", { class: "nome" }, el("span", { class: "res " + (p.resultado === "vitoria" ? "v" : "d") }, p.resultado === "vitoria" ? "V" : "D"),
        `#${p.id} ${T.contra(p.arquetipo)}`),
      el("p", { class: "nota-tr" }, T.linha_partida(p) + (r.relatorio ? ` · ${T.relatorio_arquivo(r.relatorio + ".md")}` : "")),
      el("div", { class: "pips", role: "img", "aria-label": T.prizes(p.prizes[0], p.prizes[1]) }, pips(p.prizes[0], "eu"), pips(p.prizes[1], "ele"))),
    contagem.length ? el("ul", { class: "contagem-rev", "aria-label": T.resumo_selos }, ...contagem.map(([s, simbolo, q]) =>
      el("li", { class: "selo-rev s-" + s }, el("b", { "aria-hidden": "true" }, simbolo), el("span", {}, `${q} ${T.selos[s]}`)))) : null);

  // A linha do tempo: um item por decisão; tocar num item com mesa mostra a mesa daquele turno.
  const linha = r.decisoes.map((d) => {
    const [, simbolo] = SELOS.find(([s]) => s === d.selo);
    const turnos = d.turnos ? Array.from({ length: d.turnos[1] - d.turnos[0] + 1 }, (_, k) => d.turnos[0] + k).filter((t) => r.mesas[t]) : [];
    const aberto = turnos.includes(estado.turnoRevisao);
    const cabeca = el("div", { class: "cab-rev" },
      el("span", { class: "selo-rev s-" + d.selo, "aria-hidden": "true" }, el("b", {}, simbolo)),
      el("p", {}, el("strong", {}, d.rotulo || T.selos.neutro), el("span", { class: "so-leitor" }, ` (${T.selos[d.selo]})`)));
    const botoes = turnos.map((t) => {
      const b = el("button", { type: "button", class: "turno-rev" + (t === estado.turnoRevisao ? " atual" : ""), "aria-pressed": String(t === estado.turnoRevisao) }, T.ver_mesa(t));
      b.addEventListener("click", () => { estado.turnoRevisao = t; desenharRevisao(); $("#partida .mesa-rev")?.scrollIntoView({ block: "nearest" }); });
      return b;
    });
    return el("li", { class: "item-rev s-" + d.selo + (aberto ? " aberto" : "") }, cabeca, prosa(d.texto),
      botoes.length ? el("div", { class: "turnos-rev" }, ...botoes) : (d.turnos ? el("p", { class: "nota-tr" }, T.sem_mesa) : null));
  });
  const t = estado.turnoRevisao && r.mesas[estado.turnoRevisao];
  const mesa = t ? el("section", { class: "mesa-rev", "aria-label": T.mesa_turno(estado.turnoRevisao) },
    el("p", { class: "sobre-tr" }, T.mesa_turno(estado.turnoRevisao)), mesaDoTreino(t, false)) : null;
  raiz.replaceChildren(el("a", { class: "volta-tr", href: "#inicio" }, "‹ " + T.aba_inicio), resumo,
    r.decisoes.length ? el("div", { class: "corpo-rev" }, el("ol", { class: "linha-rev" }, ...linha), mesa)
      : el("p", { class: "cartao-tr" }, T.sem_revisao));
  const artigo = $("#partida .mesa-rev");
  if (artigo) {
    artigo.addEventListener("click", (e) => { const ver = e.target.closest("[data-ver]"); if (ver) abrirCarta(ver.dataset.nome, ver.dataset.tipo); });
    ligarLupa(artigo);
  }
}

function desenharTudo() {
  desenharTopo(); desenharBoasVindas(); desenharInicio(); desenharTrilha(); desenharLicao(); desenharTreino(); desenharRelatorio();
}

// ---------- idioma ----------
function aplicarIdioma(idioma) {
  estado.idioma = idioma;
  T = TEXTOS[idioma];
  document.documentElement.lang = idioma === "pt" ? "pt-BR" : "en";
  for (const e of document.querySelectorAll("[data-i18n]")) e.textContent = T[e.dataset.i18n];
  for (const e of document.querySelectorAll("[data-i18n-aria]")) e.setAttribute("aria-label", T[e.dataset.i18nAria]);
  for (const e of document.querySelectorAll(".conteudo-pt")) e.hidden = idioma === "pt";
  const b = $("#idioma");
  b.textContent = T.idioma;
  b.setAttribute("aria-label", T.idioma_rotulo);
  b.setAttribute("lang", idioma === "pt" ? "en" : "pt-BR");
  try { localStorage.setItem("idioma", idioma); } catch (_) { /* sem armazenamento: vale só nesta visita */ }
  desenharTudo();
  tituloDaAba();
}

// ---------- navegação (o endereço guarda a tela: #inicio, #trilha, #treino, #relatorio) ----------
function telaAtual() {
  const id = location.hash.slice(1);
  if (licaoAtual()) return "licao";
  if (partidaAtual()) return "partida";
  return TELAS.includes(id) && id !== "licao" && id !== "partida" ? id : "inicio";
}
/** Telas já redesenhadas (todas menos o relatório) ficam escuras, no tema do time; o treino esconde topo e abas. */
function aplicarModo() {
  const id = telaAtual(), b = document.body.classList;
  const emAula = id === "treino" && estado.treinos.length > 0, escuro = true; // todas as telas já estão no visual novo
  b.toggle("em-aula", emAula);
  b.toggle("na-escolha", id === "boas-vindas");
  b.toggle("escuro", escuro);
  b.toggle("tema-b", escuro && timeAtual() === "b");
  b.toggle("tema-c", escuro && timeAtual() === "c");
}
function tituloDaAba() {
  document.title = `${T["aba_" + telaAtual()]} · Professor de Bolso`;
}
function focarTitulo(id) {
  $(`#t-${id}`).focus({ preventScroll: true });
  window.scrollTo(0, 0);
}
function mostrarTela(focar) {
  const id = telaAtual();
  for (const t of TELAS) $(`#tela-${t}`).hidden = t !== id;
  if (id === "licao") desenharLicao();
  if (id === "partida") abrirRevisao(partidaAtual());
  if (id === "trilha") desenharTrilha(); // a lição aberta acende o próximo passo
  if (id === "inicio" || id === "boas-vindas") { aplicarModo(); desenharTopo(); desenharBoasVindas(); desenharInicio(); }
  aplicarModo();
  for (const a of document.querySelectorAll(".abas a")) {
    if (a.dataset.aba === ({ licao: "trilha", partida: "inicio", "boas-vindas": "inicio" }[id] || id)) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
  }
  tituloDaAba();
  if (focar) focarTitulo(id);
}

// ---------- registrar partida ----------
async function registrar(evento) {
  evento.preventDefault();
  const campo = $("#log"), msg = $("#log-msg"), botao = $("#registrar");
  const falhar = (texto) => { msg.className = "nota-tr falha-tr"; msg.textContent = texto; campo.focus(); };
  if (botao.getAttribute("aria-busy")) return;
  if (!campo.value.trim()) return falhar(T.log_vazio);
  if (campo.value.length > MAX_LOG) return falhar(T.log_grande);
  botao.setAttribute("aria-busy", "true");
  botao.textContent = T.registrando;
  try {
    const r = await api("/api/partidas", { log: campo.value });
    const [partidas, painel] = await Promise.all([api("/api/partidas"), api("/api/painel")]);
    Object.assign(estado, { partidas: partidas.partidas, deck: partidas.deck, painel });
    desenharInicio();
    campo.value = "";
    msg.className = "nota-tr";
    msg.textContent = [r.nova ? T.registrada(r.partida) : T.ja_registrada(r.partida), ...r.avisos].join(" ");
  } catch (erro) {
    falhar(erro.message);
  } finally {
    botao.removeAttribute("aria-busy");
    botao.textContent = T.registrar_botao;
  }
}

// ---------- início ----------
async function iniciar() {
  let idioma = (navigator.language || "pt").toLowerCase().startsWith("pt") ? "pt" : "en";
  try { idioma = localStorage.getItem("idioma") || idioma; } catch (_) { /* segue o navegador */ }
  // Primeira abertura (nenhum time guardado): começa pela escolha do time.
  if (guardado("time", null) === null && telaAtual() === "inicio") history.replaceState(null, "", "#boas-vindas");
  aplicarIdioma(TEXTOS[idioma] ? idioma : "pt");
  mostrarTela(false);
  window.addEventListener("hashchange", () => mostrarTela(true));
  $("#idioma").addEventListener("click", () => aplicarIdioma(estado.idioma === "pt" ? "en" : "pt"));
  $("#form-log").addEventListener("submit", registrar);
  $("#gaveta").addEventListener("click", (e) => {
    const d = $("#gaveta"), ver = e.target.closest("[data-ver]");
    if (e.target === d || e.target.closest("[data-fechar]")) d.close();
    else if (ver) abrirCarta(ver.dataset.nome, ver.dataset.tipo);
  });
  try {
    const [partidas, painel, relatorio, padroes, treinos, progresso] = await Promise.all([
      api("/api/partidas"), api("/api/painel"), api("/api/relatorios"),
      api("/api/padroes"), api("/api/treinos"), api("/api/progresso")]);
    Object.assign(estado, {
      partidas: partidas.partidas, deck: partidas.deck, painel, relatorio,
      padroes: padroes.padroes, treinos: treinos.treinos, avisoTreinos: treinos.aviso || null, progresso,
    });
    desenharTudo();
  } catch (erro) {
    const aviso = $("#erro-geral");
    aviso.textContent = erro.message;
    aviso.hidden = false;
  }
}

iniciar();
