"""Contraste das cores do site (WCAG 2): todo par texto/fundo dos dois temas precisa de 4,5:1 ou mais.

Lê os tokens direto de tcghelper/site/escuro.css, então uma cor trocada sem conferir faz o teste falhar.
"""

import re
import unittest
from pathlib import Path

CSS = (Path(__file__).parent.parent / "tcghelper" / "site" / "escuro.css").read_text(encoding="utf-8")
MINIMO = 4.5

# (texto, fundos onde ele aparece). Rótulos de 12 px contam como texto comum: sem desconto de texto grande.
PARES = [
    ("--f-texto", ["--f-fundo", "--f-bloco", "--f-bloco-2", "--feltro", "--feltro-luz"]),
    ("--f-apoio", ["--f-fundo", "--f-bloco", "--f-bloco-2"]),
    ("--f-acento", ["--f-fundo", "--f-bloco", "--f-bloco-2"]),
    ("--f-sobre-acento", ["--f-acento"]),
    ("--f-acento-2", ["--f-bloco", "--f-bloco-2"]),
    ("--f-erro", ["--f-bloco", "--f-bloco-2"]),
    ("--f-certo", ["--f-bloco", "--f-bloco-2"]),
]


def tokens(bloco):
    """{token: '#rrggbb'} de um bloco do CSS (só cores sólidas em hex)."""
    return dict(re.findall(r"(--[\w-]+):\s*(#[0-9a-fA-F]{6})\b", bloco))


def tema(classe):
    bloco = re.search(r"body\.escuro\." + classe + r"[^{]*\{(.*?)\}", CSS, re.S)[1]
    comum = re.search(r"body\.escuro \{(.*?)\}", CSS, re.S)[1]
    return {**tokens(comum), **tokens(bloco)}


def luminancia(hexa):
    canais = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def razao(a, b):
    claro, escuro = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (claro + 0.05) / (escuro + 0.05)


class TestContraste(unittest.TestCase):
    def test_pares_de_texto_e_fundo_nos_dois_temas(self):
        falhas = []
        for classe, nome in (("tema-b", "Faísca"), ("tema-c", "Aurora")):
            cores = tema(classe)
            for texto, fundos in PARES:
                for fundo in fundos:
                    r = razao(cores[texto], cores[fundo])
                    if r < MINIMO:
                        falhas.append(f"{nome}: {texto} sobre {fundo} = {r:.2f}:1")
        self.assertEqual(falhas, [], "pares abaixo de 4,5:1")

    def test_cores_dos_selos_da_revisao(self):
        selos = dict(re.findall(r"\.s-([\w]+) \{ --selo: (#[0-9a-fA-F]{6}); \}", CSS))
        self.assertGreaterEqual(len(selos), 5)
        falhas = [f"{nome}: selo {s} = {razao(cor, tema(classe)[fundo]):.2f}:1"
                  for classe, nome in (("tema-b", "Faísca"), ("tema-c", "Aurora"))
                  for s, cor in selos.items() for fundo in ("--f-bloco", "--f-bloco-2")
                  if razao(cor, tema(classe)[fundo]) < MINIMO]
        self.assertEqual(falhas, [])

    def test_conta_conhecida(self):
        self.assertAlmostEqual(razao("#000000", "#ffffff"), 21, places=3)


if __name__ == "__main__":
    unittest.main()
