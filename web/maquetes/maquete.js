// Script das MAQUETES (não faz parte do site): tema e estado pelo endereço, imagens das cartas e gavetas.
// Endereço: ?tema=b|c&estado=montando|certo
"use strict";

const consulta = new URLSearchParams(location.search);
const tema = consulta.get("tema") === "c" ? "c" : "b";
const estado = consulta.get("estado") === "certo" ? "certo" : "montando";
document.body.classList.add("tema-" + tema);
document.body.dataset.estado = estado;

// <img data-c="Crustle"> vira a imagem real da carta, guardada em dados/cartas/ (fora do Git).
for (const img of document.querySelectorAll("img[data-c]")) {
  img.src = `../../dados/cartas/${encodeURIComponent(img.dataset.c)}.png`;
  if (!img.hasAttribute("alt")) img.alt = img.dataset.c;
}
// <img data-s="Crustle"> é a arte usada como silhueta (dados/silhuetas/).
for (const img of document.querySelectorAll("img[data-s]")) {
  img.src = `../../dados/silhuetas/${encodeURIComponent(img.dataset.s)}.png`;
  img.alt = "";
}

// Barra de troca: mantém tema e estado ao mudar de tela.
const telas = [["boas-vindas", "Boas-vindas"], ["inicio", "Início"], ["trilha", "Trilha"], ["licao", "Lição"], ["treino", "Treino"]];
const aqui = location.pathname.split("/").pop().replace(".html", "");
const link = (texto, t, e, tela, atual) => {
  const a = document.createElement("a");
  a.textContent = texto;
  a.href = `${tela}.html?tema=${t}&estado=${e}`;
  if (atual) a.setAttribute("aria-current", "true");
  return a;
};
const rotulo = (texto) => Object.assign(document.createElement("span"), { textContent: texto });
const troca = document.createElement("nav");
troca.className = "troca";
troca.setAttribute("aria-label", "Opções da maquete");
troca.append(rotulo("Time"), link("Faísca", "b", estado, aqui, tema === "b"), link("Aurora", "c", estado, aqui, tema === "c"), rotulo("Tela"),
  ...telas.map(([id, nome]) => link(nome, tema, estado, id, id === aqui)));
if (aqui === "treino") troca.append(rotulo("Estado"), link("jogando", tema, "montando", aqui, estado === "montando"), link("acertou", tema, "certo", aqui, estado === "certo"));
document.body.append(troca);
// Os links das próprias telas (abas, botões) também levam o tema junto.
for (const a of document.querySelectorAll("a[data-tela]")) a.href = `${a.dataset.tela}.html?tema=${tema}&estado=${a.dataset.estado || "montando"}`;

// Gavetas (descarte): <button data-abre="id"> abre o <dialog id="id">.
for (const b of document.querySelectorAll("[data-abre]")) b.addEventListener("click", () => document.getElementById(b.dataset.abre).showModal());
for (const d of document.querySelectorAll("dialog")) {
  d.addEventListener("click", (e) => { if (e.target === d || e.target.closest(".fechar")) d.close(); });
}
