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
    xp_ganho: (n) => `+${n}\u00a0XP`, de_novo: "Try again", proximo: "Next drill",
    relatorio_arquivo: (a) => `File: relatorios/${a}`,
    xp: (n) => `${n}\u00a0XP`, sequencia: (n) => `${n}\u00a0${n === 1 ? "day" : "days"}`, sequencia_rotulo: "Practice streak",
    erro_rede: "Couldn't reach the local server. Check that tcghelper web is still running and reload the page.",
  },
};

const TELAS = ["inicio", "trilha", "treino", "relatorio"];
const MAX_LOG = 1_000_000; // igual a historico.MAX_LOG
const TOKEN = document.querySelector('meta[name="tcg-token"]').content;
const $ = (seletor, raiz = document) => raiz.querySelector(seletor);

const estado = {
  idioma: "pt", partidas: [], deck: null, painel: null, relatorio: { arquivo: null },
  padroes: [], treinos: [], avisoTreinos: null, progresso: { xp: 0, sequencia: 0, certos: [] },
  treinoAtual: 0, resposta: null, // resposta: {escolha, acertou, certa, explicacoes, ganhouXP}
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
  if (location.hash === "#treino") { desenharTreino(); focarTitulo("treino"); } else location.hash = "#treino";
}

function desenharTopo() {
  const { xp, sequencia } = estado.progresso;
  const s = $("#sequencia"), x = $("#xp");
  s.replaceChildren(icone("fogo"), el("span", { class: "so-leitor" }, T.sequencia_rotulo + ": "), T.sequencia(sequencia));
  x.replaceChildren(icone("estrela"), T.xp(xp));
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
      : el("a", { class: "btn", href: "#relatorio" }, T.ler_licao);
    if (treino !== undefined) botao.addEventListener("click", () => abrirTreino(treino));
    caixa.replaceChildren(
      emLinha((licoes[n - 1] || licoes[0]).titulo, el("p", { class: "regra", lang: "pt-BR" })),
      el("p", { class: "nota" }, T.origem_licao(n)), botao);
  }

  // Placar.
  const pn = estado.painel;
  const celula = (rotulo, vd) => el("div", {}, el("dt", {}, rotulo), el("dd", {}, T.vd(vd.vitorias, vd.derrotas)));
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

function desenharTrilha() {
  const licoes = estado.relatorio.licoes || [];
  const raiz = $("#trilha");
  if (!licoes.length) return raiz.replaceChildren(el("p", { class: "grupo nota" }, T.sem_relatorio));
  const passoTreino = ({ t, i }) => {
    const feito = estado.progresso.certos.includes(t.id);
    const b = el("a", { class: "passo" + (feito ? " feito" : ""), href: "#treino" },
      el("span", { class: "bolha" }, icone(feito ? "certo" : "alvo")),
      el("span", { class: "principal" }, T.passo_treino(t)),
      feito ? el("span", { class: "etiqueta certo" }, T.feito) : null, icone("seta", "icone seta"));
    b.addEventListener("click", (e) => { e.preventDefault(); abrirTreino(i); });
    return b;
  };
  const unidades = licoes.map((l, k) => {
    const treinos = treinosDaLicao(k + 1);
    return el("section", { class: "grupo unidade" },
      emLinha(`${k + 1}. ${l.titulo}`, el("h2", { lang: "pt-BR" })),
      el("a", { class: "passo leitura", href: `#relatorio` },
        el("span", { class: "bolha" }, icone("livro")), el("span", { class: "principal" }, T.passo_ler), icone("seta", "icone seta")),
      ...treinos.map(passoTreino),
      treinos.length ? null : el("p", { class: "nota" }, T.sem_treino));
  });
  const soltos = estado.treinos.map((t, i) => ({ t, i })).filter(({ t }) => !t.licao || t.licao > licoes.length);
  if (soltos.length) unidades.push(el("section", { class: "grupo unidade" }, el("h2", {}, T.outros_treinos), ...soltos.map(passoTreino)));
  raiz.replaceChildren(...unidades);
}

function mesa(t) {
  const E = t.estado.eu, O = t.estado.oponente;
  const cartas = [];
  for (const nome of Object.keys(E.mao).sort()) {
    cartas.push(el("li", { class: "carta", lang: "en", translate: "no" }, nome, E.mao[nome] > 1 ? el("span", { class: "vezes" }, `${E.mao[nome]}×`) : null));
  }
  for (let i = 0; i < E.mao_oculta; i++) cartas.push(el("li", { class: "carta verso", "aria-label": T.carta_oculta }));
  const linha = (rotulo, valor) => el("div", {}, el("dt", {}, rotulo), el("dd", { lang: "en", translate: "no" }, valor));
  const totalMao = Object.values(E.mao).reduce((a, b) => a + b, 0) + E.mao_oculta;
  return el("div", { class: "mesa" },
    el("section", { class: "lado" },
      el("h2", {}, T.voce, el("span", {}, T.prizes_restantes(E.prizes))),
      el("dl", {}, linha(T.ativo, E.ativo || "?"), linha(T.em_jogo, listaDeCartas(E.campo)),
        el("div", {}, el("dt", {}, T.mao(totalMao)), el("dd", {}, el("ul", { class: "cartas" }, ...cartas))))),
    el("section", { class: "lado" },
      el("h2", {}, T.oponente, el("span", {}, T.prizes_restantes(O.prizes))),
      el("dl", {}, linha(T.ativo, O.ativo || "?"), linha(T.em_jogo, listaDeCartas(O.campo)),
        linha(T.estadio, t.estado.estadio || T.nenhum),
        el("div", {}, el("dt", {}, T.mao_oponente(O.mao_n)),
          el("dd", {}, el("ul", { class: "cartas", "aria-hidden": "true" },
            ...Array.from({ length: Math.min(O.mao_n, 12) }, () => el("li", { class: "carta verso" }))))))));
}

function desenharTreino() {
  const raiz = $("#treino"), n = estado.treinos.length;
  if (!n) return raiz.replaceChildren(el("p", { class: "grupo nota" }, estado.avisoTreinos || T.sem_treinos));
  const i = Math.min(estado.treinoAtual, n - 1), t = estado.treinos[i], r = estado.resposta;

  const opcoes = t.alternativas.map((texto, k) => {
    const marca = r && (k === r.certa ? "certa" : k === r.escolha ? "errada" : "");
    return el("label", { class: "alt " + (marca || "") },
      el("input", { type: "radio", name: "alternativa", value: k, checked: r ? k === r.escolha : false, disabled: !!r }),
      el("span", { class: "texto", lang: "pt-BR" },
        r && k === r.certa ? el("span", { class: "etiqueta certo" }, T.melhor_linha) : null,
        r && k === r.escolha && k !== r.certa ? el("span", { class: "etiqueta errado" }, T.sua_resposta) : null,
        r && (k === r.certa || k === r.escolha) ? el("br") : null,
        texto,
        r && (k === r.certa || k === r.escolha) ? el("span", { class: "porque" }, r.explicacoes[k]) : null));
  });

  const msg = el("p", { class: "nota falha", role: "alert" });
  const form = el("form", { novalidate: true },
    el("fieldset", {}, el("legend", {}, T.alternativas), ...opcoes),
    r ? el("div", { class: "retorno " + (r.acertou ? "certo" : "errado"), role: "status" },
          el("h2", {}, icone(r.acertou ? "certo" : "errado"), r.acertou ? T.acertou : T.errou),
          r.ganhouXP ? el("p", {}, el("strong", {}, T.xp_ganho(r.ganhouXP))) : null)
      : null,
    el("div", { class: "acoes" },
      r ? el("button", { type: "button", class: "btn" + (r.acertou ? "" : " primario"), id: "de-novo" }, T.de_novo)
        : el("button", { type: "submit", class: "btn primario" }, T.conferir),
      r && n > 1 ? el("button", { type: "button", class: "btn" + (r.acertou ? " primario" : ""), id: "proximo" }, T.proximo) : null,
      r ? null : msg));

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const marcada = form.querySelector("input:checked");
    if (!marcada) { msg.textContent = T.escolha; form.querySelector("input").focus(); return; }
    const botao = form.querySelector("button[type=submit]");
    if (botao.getAttribute("aria-busy")) return;
    botao.setAttribute("aria-busy", "true");
    try {
      const antes = estado.progresso.xp;
      const dados = await api("/api/treinos/responder", { treino: t.id, alternativa: Number(marcada.value) });
      estado.progresso = dados.progresso;
      estado.resposta = { escolha: Number(marcada.value), ...dados, ganhouXP: dados.progresso.xp - antes };
      desenharTudo();
      $("#treino .retorno h2").scrollIntoView({ block: "nearest" });
      ($("#proximo") || $("#de-novo")).focus({ preventScroll: true });
    } catch (erro) {
      botao.removeAttribute("aria-busy");
      msg.textContent = erro.message;
    }
  });

  raiz.replaceChildren(el("article", { class: "grupo" },
    el("div", { class: "meta" },
      el("p", { class: "nota" }, T.treino_meta(i + 1, n, t)),
      el("div", { class: "barra", "aria-hidden": "true" }, el("span"))),
    el("p", { lang: "pt-BR" }, t.contexto),
    mesa(t),
    el("p", { class: "nota sem-hindsight" }, icone("olho"), T.sem_hindsight),
    form));
  // O tamanho da barra entra pelo CSSOM: a CSP do site não aceita o atributo style.
  $(".barra span", raiz).style.transform = `scaleX(${(i + 1) / n})`;
  $("#de-novo")?.addEventListener("click", () => abrirTreino(i));
  $("#proximo")?.addEventListener("click", () => abrirTreino((i + 1) % n));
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
      emLinha(`${k + 1}. ${l.titulo}`, el("h2")), prosa(l.texto), botao ? el("div", { class: "acoes" }, botao) : null));
  });
  for (const s of r.secoes.filter((s) => s !== veredito)) {
    blocos.push(el("details", { class: "grupo", lang: "pt-BR" },
      el("summary", {}, s.titulo, icone("seta", "icone seta")), prosa(s.texto)));
  }
  raiz.replaceChildren(...blocos);
}

function desenharTudo() {
  desenharTopo(); desenharInicio(); desenharTrilha(); desenharTreino(); desenharRelatorio();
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
  return TELAS.includes(id) ? id : "inicio";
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
  for (const a of document.querySelectorAll(".abas a")) {
    if (a.dataset.aba === id) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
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
