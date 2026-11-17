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
    licao_titulo: "Lição do dia", treinar: "Treinar", ler_licao: "Ler a lição", treinar_licao: "Treinar esta lição",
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
    acertou: "Isso!", errou: "Ainda não", melhor_linha: "Melhor linha", sua_resposta: "Sua resposta",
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
    xp: (n) => `${n}\u00a0XP`, sequencia: (n) => `${n}\u00a0${n === 1 ? "dia" : "dias"}`, sequencia_rotulo: "Dias seguidos de treino",
    erro_rede: "Não deu para falar com o servidor local. Confira se o tcghelper web ainda está rodando e recarregue a página.",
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
    licao_titulo: "Lesson of the day", treinar: "Practice", ler_licao: "Read the lesson", treinar_licao: "Practice this lesson",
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
    acertou: "That's it!", errou: "Not yet", melhor_linha: "Best line", sua_resposta: "Your answer",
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
    xp: (n) => `${n}\u00a0XP`, sequencia: (n) => `${n}\u00a0${n === 1 ? "day" : "days"}`, sequencia_rotulo: "Practice streak",
    erro_rede: "Couldn't reach the local server. Check that tcghelper web is still running and reload the page.",
  },
};

const TELAS = ["inicio", "trilha", "treino", "licao", "relatorio"]; // "licao" atende #licao-1, #licao-2…
const MAX_LOG = 1_000_000; // igual a historico.MAX_LOG
const TOKEN = document.querySelector('meta[name="tcg-token"]').content;
const $ = (seletor, raiz = document) => raiz.querySelector(seletor);

const estado = {
  idioma: "pt", partidas: [], deck: null, painel: null, relatorio: { arquivo: null },
  padroes: [], treinos: [], avisoTreinos: null, progresso: { xp: 0, sequencia: 0, certos: [] },
  treinoAtual: 0, resposta: null, // resposta: {escolhida, acertou, certa, textos, explicacoes, ganhouXP}
  dica: false, // a dica do professor (a regra da lição) foi pedida neste treino
  linha: [], avisoLinha: "", // treino por cartas: as cartas jogadas, na ordem, e o recado da última tentativa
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
/** O professor (mascote do site), no humor pedido: "normal", "feliz" ou "pensa". */
function professor(humor = "normal") {
  const svg = $("#mascote").content.firstElementChild.cloneNode(true);
  svg.classList.add("h-" + humor);
  return svg;
}
const verso = (atributos = {}) => el("span", { class: "carta verso", ...atributos });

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
  return estado.treinos.map((t, i) => ({ t, i })).filter(({ t }) => t.licao === n);
}
function abrirTreino(indice) {
  estado.treinoAtual = indice;
  estado.resposta = null;
  estado.linha = [];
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
}

function desenharInicio() {
  // Partidas, da mais nova para a mais antiga.
  const lista = $("#partidas");
  $("#deck-atual").textContent = estado.deck ? T.deck(estado.deck) : T.sem_deck;
  lista.replaceChildren(...[...estado.partidas].reverse().map((p) => el("li", {},
    el("span", { class: "etiqueta " + (p.resultado === "vitoria" ? "certo" : p.resultado === "derrota" ? "errado" : "") },
      p.resultado === "vitoria" ? T.vitoria : p.resultado === "derrota" ? T.derrota : T.sem_resultado),
    el("span", { class: "principal" }, `#${p.id} ${T.contra(p.arquetipo)}`, el("span", { class: "nota" }, T.linha_partida(p))),
    el("span", { class: "fim" }, T.prizes(p.prizes[0], p.prizes[1])))));
  if (!estado.partidas.length) lista.replaceChildren(el("li", { class: "vazio" }, T.sem_partidas));

  // Lição do dia: a primeira lição com treino ainda não acertado; sem isso, a primeira lição.
  const licoes = estado.relatorio.licoes || [];
  const caixa = $("#licao-do-dia");
  if (!licoes.length) {
    caixa.replaceChildren(el("p", { class: "nota" }, T.sem_relatorio));
  } else {
    const pendente = estado.treinos.findIndex((t) => t.licao && !estado.progresso.certos.includes(t.id));
    const n = pendente >= 0 ? estado.treinos[pendente].licao : 1;
    const treino = pendente >= 0 ? pendente : (treinosDaLicao(n)[0] || {}).i;
    const botao = treino !== undefined
      ? el("button", { type: "button", class: "btn" }, T.treinar)
      : el("a", { class: "btn", href: `#licao-${n}` }, T.ler_licao);
    if (treino !== undefined) botao.addEventListener("click", () => abrirTreino(treino));
    caixa.replaceChildren(
      el("div", { class: "enfeite" }, professor()),
      emLinha((licoes[n - 1] || licoes[0]).titulo, el("p", { class: "regra", lang: "pt-BR" })),
      el("p", { class: "nota" }, T.origem_licao(n)), botao);
  }

  // Placar.
  const pn = estado.painel;
  const celula = (rotulo, vd) => {
    const total = vd.vitorias + vd.derrotas, fatia = el("span");
    fatia.style.transform = `scaleX(${total ? vd.vitorias / total : 0})`; // verde = vitórias; o resto da barra, derrotas
    return el("div", {}, el("dt", {}, rotulo), el("dd", {}, T.vd(vd.vitorias, vd.derrotas),
      el("span", { class: "proporcao" + (total ? "" : " vazia"), "aria-hidden": "true" }, fatia)));
  };
  $("#placar").replaceChildren(...(pn ? [celula(T.geral, pn), celula(T.em_primeiro, pn.primeiro), celula(T.em_segundo, pn.segundo)] : []));
  $("#placar").nextElementSibling?.remove();
  if (pn && pn.matchups.length) {
    $("#placar").after(el("ul", { class: "linhas matchups" }, ...pn.matchups.map((m) =>
      el("li", {}, el("span", { class: "principal" }, m.arquetipo), el("span", { class: "fim" }, T.matchup(m))))));
  }

  // Padrões.
  const classe = (s) => (s.startsWith("corrigido") ? "certo" : s.startsWith("em treino") ? "acento" : s.startsWith("recorrente") ? "errado" : "");
  const rotulo = (s) => { const chave = Object.keys(T.status).find((k) => s.startsWith(k)); return chave ? s.replace(chave, T.status[chave]) : s; };
  $("#padroes").replaceChildren(...estado.padroes.map((p) => el("li", {},
    el("span", { class: "principal", lang: "pt-BR" }, p.padrao, el("span", { class: "nota" }, p.regra)),
    el("span", { class: "etiqueta " + classe(p.status) }, rotulo(p.status)))));
  if (!estado.padroes.length) $("#padroes").replaceChildren(el("li", { class: "vazio" }, T.sem_padroes));
}

/** A trilha: uma faixa por lição e, abaixo dela, o caminho de nós (ler a lição, depois os treinos). */
function desenharTrilha() {
  const licoes = estado.relatorio.licoes || [];
  const raiz = $("#trilha");
  if (!licoes.length) return raiz.replaceChildren(el("p", { class: "grupo nota" }, T.sem_relatorio));
  const noTreino = ({ t, i }) => {
    const feito = estado.progresso.certos.includes(t.id);
    const a = el("a", { class: "no" + (feito ? " feito" : ""), href: "#treino" },
      el("span", { class: "disco" }, icone(feito ? "certo" : "alvo")),
      el("span", { class: "rotulo" }, T.no_treino(t), feito ? el("span", { class: "etiqueta certo" }, T.feito) : null));
    a.addEventListener("click", (e) => { e.preventDefault(); abrirTreino(i); });
    return el("li", {}, a);
  };
  const unidade = (classe, cabeca, nos) => el("section", { class: "unidade " + classe }, cabeca, el("ol", { class: "caminho" }, ...nos));
  const unidades = licoes.map((l, k) => {
    const treinos = treinosDaLicao(k + 1);
    return unidade(`u-${(k % 3) + 1}`,
      el("header", { class: "faixa" }, el("p", { class: "nota" }, T.licao_n(k + 1)), emLinha(l.titulo, el("h2", { lang: "pt-BR" }))),
      [el("li", {}, el("a", { class: "no leitura", href: `#licao-${k + 1}` },
          el("span", { class: "disco" }, icone("livro")), el("span", { class: "rotulo" }, T.no_licao))),
        ...treinos.map(noTreino),
        treinos.length ? null : el("li", {}, el("span", { class: "no vazio" },
          el("span", { class: "disco" }, icone("alvo")), el("span", { class: "rotulo" }, T.em_breve)))]);
  });
  const soltos = estado.treinos.map((t, i) => ({ t, i })).filter(({ t }) => !t.licao || t.licao > licoes.length);
  if (soltos.length) unidades.push(unidade("u-1", el("header", { class: "faixa" }, el("h2", {}, T.outros_treinos)), soltos.map(noTreino)));
  raiz.replaceChildren(...unidades);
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
  $("#t-licao").textContent = T.licao_n(n || "");
  const voltar = el("a", { class: "voltar", href: "#trilha" }, icone("seta", "icone seta"), T.voltar_trilha);
  if (!l) return raiz.replaceChildren(voltar, el("p", { class: "grupo nota" }, n ? T.licao_nao_existe : T.sem_relatorio));
  // Cada tópico ganha a cor do seu papel: o que foi feito, a alternativa e o porquê.
  const papel = (rotulo) => (/^feito/i.test(rotulo) ? ["feito", "errado"] : /^alternativa/i.test(rotulo) ? ["alternativa", "certo"]
    : /^por qu[eê]$/i.test(rotulo) ? ["porque", "olho"] : /^onde/i.test(rotulo) ? ["onde", "alvo"] : ["", "livro"]);
  const cartoes = partesDaLicao(l.texto).map((parte) => {
    const [classe, desenho] = papel(parte.rotulo);
    return el("section", { class: "cartao " + classe, lang: "pt-BR" },
      parte.rotulo ? el("h2", {}, icone(desenho), parte.rotulo) : null, prosa(parte.linhas.join("\n")));
  });
  const treino = treinosDaLicao(n)[0];
  const botao = treino && el("button", { type: "button", class: "btn jogo" }, T.treinar_licao);
  if (botao) botao.addEventListener("click", () => abrirTreino(treino.i));
  raiz.replaceChildren(voltar,
    el("div", { class: "fala grande" }, professor(), el("div", { class: "balao" }, emLinha(l.titulo, el("p", { class: "regra", lang: "pt-BR" })))),
    ...cartoes,
    botao ? el("div", { class: "acoes-licao" }, botao) : el("p", { class: "nota" }, T.sem_treino));
}

/** Cartas da mão que ainda não entraram na linha: {nome: cópias}. */
function maoRestante(t) {
  const mao = { ...t.estado.eu.mao };
  for (const c of estado.linha) mao[c] -= 1;
  return mao;
}

/** A mesa do turno, como no jogo: oponente em cima, você embaixo, a mão no rodapé. */
function mesa(t, jogavel) {
  const E = t.estado.eu, O = t.estado.oponente, tipos = t.tipos || {};
  const lado = (S, titulo, classe) => {
    const nomes = Object.keys(S.campo).sort();
    // O campo junta tudo que está em jogo. O Ativo sai da conta do Banco; o Estádio aparece no centro.
    const banco = [], anexos = [];
    for (const n of nomes) {
      const qtd = S.campo[n] - (tipos[n] === "pokemon" && n === S.ativo ? 1 : 0);
      if (tipos[n] === "estadio" || qtd < 1) continue;
      (tipos[n] === "pokemon" ? banco : anexos).push(el("li", { class: `ficha t-${tipos[n] || "desconhecida"}`, lang: "en", translate: "no" },
        qtd > 1 ? `${qtd}× ${n}` : n));
    }
    const grupo = (rotulo, fichas) => el("div", { class: "fichas" }, el("h3", {}, rotulo),
      fichas.length ? el("ul", {}, ...fichas) : el("p", {}, T.nenhum));
    return el("section", { class: "lado " + classe },
      el("h2", {}, titulo, el("span", {}, T.prizes_restantes(S.prizes))),
      el("div", { class: "campo" },
        el("div", { class: "ativo" }, el("h3", {}, T.ativo), S.ativo ? carta(S.ativo, tipos[S.ativo]) : el("p", {}, "?")),
        el("div", { class: "resto" }, grupo(T.banco, banco), grupo(T.anexos, anexos))));
  };

  const restante = maoRestante(t);
  const mao = Object.keys(E.mao).sort().filter((n) => restante[n] > 0).map((n) => {
    if (!jogavel) return el("li", {}, carta(n, tipos[n], { vezes: restante[n] }));
    const b = carta(n, tipos[n], { tag: "button", type: "button", vezes: restante[n], "aria-label": T.jogar(n), "data-chave": "mao:" + n });
    b.addEventListener("click", () => mexerNaLinha(() => estado.linha.push(n), T.entrou(n), "mao:" + n));
    return el("li", {}, b);
  });
  for (let k = 0; k < E.mao_oculta; k++) mao.push(el("li", {}, verso({ role: "img", "aria-label": T.carta_oculta })));
  const totalMao = Object.values(restante).reduce((a, b) => a + b, 0) + E.mao_oculta;

  const linha = jogavel && el("section", { class: "linha", id: "linha", tabindex: "-1" },
    el("h3", {}, T.sua_linha),
    estado.linha.length
      ? el("ol", {}, ...estado.linha.map((n, k) => {
          const b = carta(n, tipos[n], { tag: "button", type: "button", "aria-label": T.tirar(n, k + 1), "data-chave": "linha:" + k });
          b.append(el("span", { class: "ordem", "aria-hidden": "true" }, String(k + 1)));
          b.addEventListener("click", () => mexerNaLinha(() => estado.linha.splice(k, 1), T.saiu(n), "linha:" + Math.max(0, k - 1)));
          return el("li", {}, b);
        }))
      : el("p", {}, T.linha_vazia));

  return el("div", { class: "mesa" },
    lado(O, T.oponente, "dele"),
    el("div", { class: "fila" }, el("ul", { class: "leque", "aria-hidden": "true" },
        ...Array.from({ length: Math.min(O.mao_n, 10) }, () => el("li", {}, verso()))),
      el("p", {}, T.mao_oponente(O.mao_n))),
    el("div", { class: "centro" },
      el("p", { class: "estadio" }, el("span", {}, T.estadio), el("strong", { lang: "en", translate: "no" }, t.estado.estadio || T.nenhum))),
    lado(E, T.voce, "meu"),
    linha || null, // logo acima da mão: a carta sobe da mão para a linha, como no jogo
    el("section", { class: "mao" }, el("h3", {}, `${T.sua_mao} (${totalMao})`), el("ul", {}, ...mao)));
}

/** Muda a linha, redesenha e devolve o foco ao mesmo lugar (a carta tocada ou a linha). */
function mexerNaLinha(mudar, recado, chave) {
  mudar();
  estado.avisoLinha = "";
  desenharTreino();
  $("#treino-recado").textContent = recado;
  ($(`#treino [data-chave="${CSS.escape(chave)}"]`) || $("#linha")).focus({ preventScroll: true });
}

function desenharTreino() {
  const raiz = $("#treino"), n = estado.treinos.length;
  // No celular, o treino esconde as abas e põe a ação numa barra fixa embaixo (ver .em-aula no CSS).
  document.body.classList.toggle("em-aula", n > 0 && telaAtual() === "treino");
  if (!n) return raiz.replaceChildren(el("p", { class: "grupo nota" }, estado.avisoTreinos || T.sem_treinos));
  const i = Math.min(estado.treinoAtual, n - 1), t = estado.treinos[i], r = estado.resposta;
  const porCartas = t.modo === "cartas";
  const textos = r ? r.textos : t.alternativas;
  const licao = t.licao && (estado.relatorio.licoes || [])[t.licao - 1];

  // O professor apresenta o turno e diz o que fazer; a dica é a regra da lição.
  const fala = el("div", { class: "fala" }, professor(r ? (r.acertou ? "feliz" : "pensa") : "normal"),
    el("div", { class: "balao" },
      el("p", { lang: "pt-BR" }, t.contexto),
      r ? null : el("p", { class: "vez" }, el("strong", {}, T.sua_vez + ". "), porCartas ? T.sua_vez_cartas : T.sua_vez_escolha),
      !r && estado.dica && licao ? emLinha(licao.titulo, el("p", { class: "dica", lang: "pt-BR" }, el("strong", {}, T.dica_rotulo + ": "))) : null));

  // Uma alternativa: rádio antes da resposta (múltipla escolha); bloco com o porquê depois dela.
  const bloco = (k) => {
    const marca = r && (k === r.certa ? "certa" : k === r.escolhida ? "errada" : "");
    const conteudo = el("span", { class: "texto", lang: "pt-BR" },
      r && k === r.certa ? el("span", { class: "etiqueta certo" }, icone("certo"), T.melhor_linha) : null,
      r && k === r.escolhida && k !== r.certa ? el("span", { class: "etiqueta errado" }, icone("errado"), porCartas ? T.sua_linha : T.sua_resposta) : null,
      marca ? el("br") : null, textos[k],
      marca ? el("span", { class: "porque" }, r.explicacoes[k]) : null);
    if (porCartas) return el("div", { class: "alt " + marca }, conteudo);
    return el("label", { class: "alt " + (marca || "") },
      el("input", { type: "radio", name: "alternativa", value: k, checked: r ? k === r.escolhida : false, disabled: !!r }), conteudo);
  };
  let opcoes;
  if (!porCartas) opcoes = el("fieldset", {}, el("legend", { class: "so-leitor" }, T.alternativas), ...textos.map((_, k) => bloco(k)));
  else if (r) opcoes = el("div", {}, ...[...new Set([r.escolhida, r.certa])].map(bloco));

  const msg = el("p", { class: "nota falha", role: "alert" }, estado.avisoLinha);
  const botao = (id, classe, texto) => el("button", { type: "button", class: "btn jogo " + classe, id }, texto);
  const acoes = el("div", { class: "aula-acoes " + (r ? (r.acertou ? "certo" : "errado") : "") },
    r ? el("div", { class: "veredito", role: "status" },
          el("h2", {}, icone(r.acertou ? "certo" : "errado"), r.acertou ? T.acertou : T.errou),
          r.ganhouXP ? el("strong", { class: "xp-ganho" }, icone("estrela", "icone estrela"), T.xp_ganho(r.ganhouXP)) : null)
      : msg,
    el("div", { class: "botoes" },
      !r && licao && !estado.dica ? botao("dica", "neutro", T.dica) : null,
      !r && porCartas && estado.linha.length ? botao("limpar", "neutro", T.limpar) : null,
      r ? botao("de-novo", r.acertou ? "neutro" : "principal", T.de_novo)
        : el("button", { type: "submit", class: "btn jogo principal" }, porCartas ? T.conferir_linha : T.conferir),
      r ? botao("proximo", r.acertou ? "principal" : "neutro", n > 1 ? T.proximo : T.continuar) : null));

  const form = el("form", { class: "aula-painel", novalidate: true },
    opcoes || null,
    el("p", { class: "nota sem-hindsight" }, icone("olho"), T.sem_hindsight + (porCartas && !r ? " " + T.linha_dica : "")),
    acoes);

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const marcada = form.querySelector("input:checked");
    if (porCartas && !estado.linha.length) { msg.textContent = T.linha_obrigatoria; return; }
    if (!porCartas && !marcada) { msg.textContent = T.escolha; form.querySelector("input").focus(); return; }
    const enviar = form.querySelector("button[type=submit]");
    if (enviar.getAttribute("aria-busy")) return;
    enviar.setAttribute("aria-busy", "true");
    try {
      const antes = estado.progresso.xp;
      const dados = await api("/api/treinos/responder",
        porCartas ? { treino: t.id, jogadas: estado.linha } : { treino: t.id, alternativa: Number(marcada.value) });
      estado.progresso = dados.progresso;
      if (!dados.analisada) {
        estado.avisoLinha = T.nao_analisada;
        desenharTreino();
        $("#linha").focus({ preventScroll: true });
        return;
      }
      estado.resposta = { ...dados, ganhouXP: dados.progresso.xp - antes };
      desenharTudo();
      $("#treino .alt").scrollIntoView({ block: "center" });
      $("#treino .principal").focus({ preventScroll: true });
    } catch (erro) {
      enviar.removeAttribute("aria-busy");
      msg.textContent = erro.message;
    }
  });

  raiz.replaceChildren(el("article", { class: "aula" },
    el("header", { class: "aula-topo" },
      el("a", { class: "fechar", href: "#trilha", "aria-label": T.sair_treino }, icone("errado")),
      el("div", { class: "barra", "aria-hidden": "true" }, el("span")),
      el("p", { class: "nota" }, T.treino_meta(i + 1, n, t))),
    el("div", { class: "aula-corpo" }, fala, mesa(t, porCartas && !r), form),
    el("p", { class: "so-leitor", id: "treino-recado", role: "status" })));
  // O tamanho da barra entra pelo CSSOM: a CSP do site não aceita o atributo style.
  // Ela mostra os treinos já resolvidos, contando este depois da resposta certa.
  $(".barra span", raiz).style.transform = `scaleX(${Math.max(0.04, (i + (r && r.acertou ? 1 : 0)) / n)})`;
  $("#de-novo")?.addEventListener("click", () => abrirTreino(i));
  $("#proximo")?.addEventListener("click", () => (n > 1 ? abrirTreino((i + 1) % n) : (location.hash = "#trilha")));
  $("#limpar")?.addEventListener("click", () => mexerNaLinha(() => { estado.linha = []; }, "", "linha:0"));
  $("#dica")?.addEventListener("click", () => { estado.dica = true; desenharTreino(); $("#treino .dica").scrollIntoView({ block: "nearest" }); $("#treino button[type=submit]").focus({ preventScroll: true }); });
}

function desenharRelatorio() {
  const r = estado.relatorio, raiz = $("#relatorio");
  if (!r.arquivo) return raiz.replaceChildren(el("p", { class: "grupo nota" }, T.sem_relatorio));
  const veredito = r.secoes.find((s) => s.titulo === "Veredito");
  const blocos = [el("header", { class: "grupo", lang: "pt-BR" },
    el("h2", {}, r.titulo), veredito ? prosa(veredito.texto) : null,
    el("p", { class: "nota" }, T.relatorio_arquivo(r.arquivo)))];
  r.licoes.forEach((l, k) => {
    const treino = treinosDaLicao(k + 1)[0];
    const botao = treino && el("button", { type: "button", class: "btn" }, T.treinar_licao);
    if (botao) botao.addEventListener("click", () => abrirTreino(treino.i));
    blocos.push(el("section", { class: "grupo licao", lang: "pt-BR" },
      emLinha(`${k + 1}. ${l.titulo}`, el("h2")), prosa(l.texto),
      el("div", { class: "acoes" }, botao || null, el("a", { class: "btn", href: `#licao-${k + 1}` }, T.ler_licao))));
  });
  for (const s of r.secoes.filter((s) => s !== veredito)) {
    blocos.push(el("details", { class: "grupo", lang: "pt-BR" },
      el("summary", {}, s.titulo, icone("seta", "icone seta")), prosa(s.texto)));
  }
  raiz.replaceChildren(...blocos);
}

function desenharTudo() {
  desenharTopo(); desenharInicio(); desenharTrilha(); desenharLicao(); desenharTreino(); desenharRelatorio();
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
  return TELAS.includes(id) && id !== "licao" ? id : "inicio";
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
  document.body.classList.toggle("em-aula", id === "treino" && estado.treinos.length > 0);
  for (const a of document.querySelectorAll(".abas a")) {
    if (a.dataset.aba === (id === "licao" ? "trilha" : id)) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
  }
  tituloDaAba();
  if (focar) focarTitulo(id);
}

// ---------- registrar partida ----------
async function registrar(evento) {
  evento.preventDefault();
  const campo = $("#log"), msg = $("#log-msg"), botao = $("#registrar");
  const falhar = (texto) => { msg.className = "nota falha"; msg.textContent = texto; campo.focus(); };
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
    msg.className = "nota ok";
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
  aplicarIdioma(TEXTOS[idioma] ? idioma : "pt");
  mostrarTela(false);
  window.addEventListener("hashchange", () => mostrarTela(true));
  $("#idioma").addEventListener("click", () => aplicarIdioma(estado.idioma === "pt" ? "en" : "pt"));
  $("#form-log").addEventListener("submit", registrar);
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
