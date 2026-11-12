import unittest

from tcghelper.probabilidade import exatamente, pelo_menos


class TestProbabilidade(unittest.TestCase):
    def test_4_copias_na_mao_inicial(self):
        # Valor conhecido: ~39,95% de abrir com pelo menos 1 de 4 cópias.
        self.assertAlmostEqual(pelo_menos(60, 4, 7), 0.3995, places=4)

    def test_distribuicao_soma_1(self):
        self.assertAlmostEqual(sum(exatamente(47, 3, 6, k) for k in range(4)), 1.0)

    def test_casos_limite(self):
        self.assertEqual(pelo_menos(10, 0, 3), 0)
        self.assertEqual(pelo_menos(10, 10, 1), 1)
        self.assertEqual(pelo_menos(10, 3, 0), 0)

    def test_entrada_invalida(self):
        with self.assertRaises(ValueError):
            pelo_menos(10, 11, 1)


if __name__ == "__main__":
    unittest.main()
