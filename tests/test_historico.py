import unittest
from pathlib import Path

from tcghelper import historico

AMOSTRA = Path(__file__).parent.parent / "amostras" / "logs" / "2026-11-11_vs-alakazam_derrota.txt"


class TestHistorico(unittest.TestCase):
    def test_registra_uma_vez_e_ignora_duplicata(self):
        con = historico.conectar(":memory:")
        log = AMOSTRA.read_text(encoding="utf-8")
        _, nova = historico.registrar(con, log)
        _, de_novo = historico.registrar(con, log + "\n")
        self.assertTrue(nova)
        self.assertFalse(de_novo)
        [(_, _, p)] = historico.listar(con)
        self.assertEqual(p.resultado, "derrota")
        self.assertEqual(p.jogadas[0], (0, "Dwebble"))

    def test_log_invalido_nao_e_salvo(self):
        con = historico.conectar(":memory:")
        with self.assertRaises(ValueError):
            historico.registrar(con, "isto não é um log")
        self.assertEqual(historico.listar(con), [])

    def test_log_grande_demais_e_recusado(self):
        con = historico.conectar(":memory:")
        with self.assertRaises(ValueError):
            historico.registrar(con, "x" * (historico.MAX_LOG + 1))


if __name__ == "__main__":
    unittest.main()
