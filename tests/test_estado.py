import unittest
from pathlib import Path

from tcghelper import analise, estado

AMOSTRAS = Path(__file__).parent.parent / "amostras" / "logs"


class TestEstado(unittest.TestCase):
    def test_contagem_fecha_em_todas_as_amostras(self):
        lista = analise.ler_deck()
        for f in sorted(AMOSTRAS.glob("*.txt")):
            for foto in estado.reconstruir(f.read_text(encoding="utf-8"), lista):
                self.assertIsNone(foto.aviso, f"{f.name} T{foto.turno}")

    def test_dragapult_t10(self):
        texto = (AMOSTRAS / "2026-11-11_vs-dragapult-dusknoir_vitoria_desistencia.txt").read_text(encoding="utf-8")
        fotos = {f.turno: f for f in estado.reconstruir(texto, analise.ler_deck())}
        t4, t10 = fotos[4], fotos[10]
        self.assertEqual(t4.eu["ativo"], "Crustle")
        self.assertEqual(t4.eu["mao"]["Pokégear 3.0"], 1)
        self.assertEqual(sum(t10.eu["mao"].values()), 10)
        self.assertEqual((t10.eu["prizes"], t10.oponente["prizes"]), (4, 4))
        self.assertEqual(t10.eu["deck"], 41)
        self.assertEqual(sum(t10.desconhecidas.values()), 45)

    def test_mulligan_mao_oculta(self):
        texto = (AMOSTRAS / "2026-11-11_vs-kangaskhan-crustle_vitoria_desistencia.txt").read_text(encoding="utf-8")
        primeira = estado.reconstruir(texto, analise.ler_deck())[0]
        self.assertGreater(primeira.eu["mao_oculta"], 0)


if __name__ == "__main__":
    unittest.main()
