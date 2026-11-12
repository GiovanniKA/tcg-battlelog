import unittest
from pathlib import Path

from tcghelper import historico

AMOSTRAS = Path(__file__).parent.parent / "amostras" / "logs"
LISTA_A = "4 Mega Kangaskhan ex\n3 Dwebble\n"
LISTA_B = "4 Mega Kangaskhan ex\n4 Dwebble\n"


def log(nome):
    return (AMOSTRAS / f"{nome}.txt").read_text(encoding="utf-8")


class TestDecks(unittest.TestCase):
    def setUp(self):
        self.con = historico.conectar(":memory:")

    def test_sem_deck_a_partida_fica_sem_deck(self):
        historico.registrar(self.con, log("2026-11-11_vs-alakazam_derrota"))
        self.assertIsNone(historico.deck_da_partida(self.con, 1))

    def test_partida_fica_ligada_a_versao_em_uso(self):
        v1, nova1 = historico.definir_deck(self.con, "Kangaskhan", LISTA_A)
        historico.registrar(self.con, log("2026-11-11_vs-alakazam_derrota"))
        v2, nova2 = historico.definir_deck(self.con, "Kangaskhan", LISTA_B)
        historico.registrar(self.con, log("2026-11-11_vs-iron-thorns_vitoria"))
        self.assertTrue(nova1 and nova2)
        self.assertEqual(historico.deck_da_partida(self.con, 1)[0], v1)
        self.assertEqual(historico.deck_da_partida(self.con, 2)[4], 2)  # versão 2
        self.assertEqual(len(historico.listar(self.con, "Kangaskhan")), 2)

    def test_mesma_lista_nao_cria_versao(self):
        v1, _ = historico.definir_deck(self.con, "Kangaskhan", LISTA_A)
        historico.definir_deck(self.con, "Outro", LISTA_B)
        v1b, nova = historico.definir_deck(self.con, "Kangaskhan", LISTA_A + "\n")
        self.assertEqual((v1b, nova), (v1, False))
        self.assertEqual(historico.deck_atual(self.con)[0], v1)

    def test_atribuir_e_filtrar_por_deck(self):
        historico.registrar(self.con, log("2026-11-11_vs-alakazam_derrota"))
        outro, _ = historico.definir_deck(self.con, "Outro", LISTA_B)
        historico.atribuir(self.con, outro, [1])
        self.assertEqual(len(historico.listar(self.con, "Outro")), 1)
        self.assertEqual(historico.listar(self.con, "Kangaskhan"), [])
        with self.assertRaises(ValueError):
            historico.atribuir(self.con, 99, [1])


if __name__ == "__main__":
    unittest.main()
