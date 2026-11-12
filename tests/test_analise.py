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
        with tempfile.TemporaryDirectory() as d:
            arquivo = Path(d) / "deck.txt"
            arquivo.write_text("Pokémon: 4\n4 Mega Kangaskhan ex MEG 182\n", encoding="utf-8")
            self.assertEqual(analise.ler_deck(arquivo), {"Mega Kangaskhan ex": 4})

    def test_arquetipo(self):
        regras = [("Alakazam", "Alakazam / Dudunsparce")]
        self.assertEqual(analise.arquetipo(["Abra", "Alakazam"], regras), "Alakazam / Dudunsparce")
        self.assertEqual(analise.arquetipo(["Beldum"], regras), "Beldum")

    def test_painel_com_amostras(self):
        con = historico.conectar(":memory:")
        for nome in ("2026-11-11_vs-alakazam_derrota", "2026-11-11_vs-zacian_derrota_mulligan",
                     "2026-11-11_vs-kangaskhan-talonflame_derrota", "2026-11-11_vs-iron-thorns_vitoria"):
            historico.registrar(con, (AMOSTRAS / f"{nome}.txt").read_text(encoding="utf-8"))
        texto = analise.painel([p for _, _, p in historico.listar(con)], analise.ler_deck(), analise.ler_arquetipos())
        self.assertIn("Geral: 1V 3D (25%)", texto)
        self.assertIn("Indo em 2º: 1V 1D (50%)", texto)
        self.assertIn("- Alakazam / Dudunsparce: 0V 1D (0%)", texto)
        self.assertIn("Dwebble | 3 | 3 | 2/4 | 2 | 0", texto)
        self.assertIn("Zinnia's Trust | 1 | 0 | 0/4 | 0 | 0", texto)
        self.assertIn("Growing Grass Energy | 4 | 3 | 2/4 | 1 | 1", texto)
        self.assertNotIn("lista desatualizada", texto)

    def test_dossie_de_uma_partida(self):
        con = historico.conectar(":memory:")
        historico.registrar(con, (AMOSTRAS / "2026-11-11_vs-iron-thorns_vitoria.txt").read_text(encoding="utf-8"))
        texto = analise.dossie(historico.listar(con), analise.ler_deck(), analise.ler_arquetipos())
        self.assertIn("## Partida #1", texto)
        self.assertIn("vitoria vs Oponente6", texto)
        self.assertIn("Prizes que eu peguei: Team Rocket's Petrel, Hilda", texto)
        self.assertIn("  - T14: Pokégear 3.0, Pokégear 3.0", texto)
        self.assertIn("No Benched Pokémon for backup. GiovanniKA wins.", texto)


if __name__ == "__main__":
    unittest.main()
