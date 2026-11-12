import json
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
        [r] = historico.listar(con)
        self.assertEqual(r["resultado"], "derrota")
        self.assertEqual(r["comecei"], 0)
        self.assertEqual(json.loads(r["jogadas"])[0], [0, "Dwebble"])


if __name__ == "__main__":
    unittest.main()
