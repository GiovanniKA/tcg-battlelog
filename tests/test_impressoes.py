"""Toda carta com resumo em cartas/ precisa ter impressão conhecida (coleção e número) para o site achar a imagem."""

import unittest
from pathlib import Path

from tcghelper import web

PASTA_CARTAS = Path(__file__).resolve().parent.parent / "cartas"


class TestImpressoes(unittest.TestCase):
    def test_toda_carta_tem_impressao(self):
        # Sem internet: só lê cartas/impressoes.txt e os títulos de cartas/<nome>.md.
        nomes = sorted(p.stem for p in PASTA_CARTAS.glob("*.md"))
        self.assertTrue(nomes, "nenhum resumo de carta em cartas/")
        faltam = [n for n in nomes if web.impressao(n) is None]
        self.assertEqual(faltam, [], "cartas sem impressão; acrescente 'Nome = COL NNN' em cartas/impressoes.txt: "
                         + ", ".join(faltam))


if __name__ == "__main__":
    unittest.main()
