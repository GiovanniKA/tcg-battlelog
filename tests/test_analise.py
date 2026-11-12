import unittest
from pathlib import Path

from tcghelper import analise, historico

AMOSTRAS = Path(__file__).parent.parent / "amostras" / "logs"


class TestAnalise(unittest.TestCase):
    def test_ler_deck_soma_60(self):
        deck = analise.ler_deck()
        self.assertEqual(sum(deck.values()), 60)
        self.assertEqual(deck["Boss's Orders"], 4)

    def test_ler_deck_com_codigo_de_set(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("Pokémon: 4\n4 Mega Kangaskhan ex MEG 182\n")
        self.assertEqual(analise.ler_deck(f.name), {"Mega Kangaskhan ex": 4})

    def test_arquetipo(self):
        regras = [("Alakazam", "Alakazam / Dudunsparce")]
        self.assertEqual(analise.arquetipo(["Abra", "Alakazam"], regras), "Alakazam / Dudunsparce")
        self.assertEqual(analise.arquetipo(["Beldum"], regras), "Beldum")

    def test_painel_com_amostras(self):
        con = historico.conectar(":memory:")
        for f in sorted(AMOSTRAS.glob("*.txt")):
            historico.registrar(con, f.read_text(encoding="utf-8"))
        texto = analise.painel(historico.listar(con), analise.ler_deck(), analise.ler_arquetipos())
        self.assertIn("Geral: 0V 3D (0%)", texto)
        self.assertIn("Indo em 1º: 0V 2D (0%)", texto)
        self.assertIn("- Alakazam / Dudunsparce: 0V 1D (0%)", texto)
        self.assertIn("Dwebble | 3 | 3 | 2/3 | 2", texto)
        self.assertIn("Special Red Card | 1 | 0 | 0/3 | 0", texto)


if __name__ == "__main__":
    unittest.main()
