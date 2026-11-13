"""Testes da linha de comando: fluxo básico e erros de entrada viram mensagens (código 2), não tracebacks."""

import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from tcghelper.__main__ import main

RAIZ = Path(__file__).parent.parent
AMOSTRA = RAIZ / "amostras" / "logs" / "2026-11-11_vs-alakazam_derrota.txt"
LISTA = RAIZ / "decks" / "kangaskhan-crustle.txt"


class TestCLI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "teste.db"

    def tearDown(self):
        self.tmp.cleanup()

    def rodar(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            codigo = main(list(args), caminho_db=self.db)
        return codigo, out.getvalue(), err.getvalue()

    def test_fluxo_basico(self):
        self.assertEqual(self.rodar("deck", "definir", "Kangaskhan", str(LISTA))[0], 0)
        codigo, out, _ = self.rodar("registrar", str(AMOSTRA))
        self.assertEqual(codigo, 0)
        self.assertIn("Registrada: derrota vs Oponente1", out)
        self.assertIn("Painel — 1 partida", self.rodar("painel")[1])
        self.assertIn("### T2", self.rodar("estado", "1")[1])
        self.assertIn("## Partida #1", self.rodar("exportar")[1])

    def test_erros_de_entrada(self):
        casos = [
            ("chance", "a", "4", "6"),
            ("chance", "10", "11", "1"),
            ("estado", "99"),
            ("exportar",),
            ("painel",),
            ("registrar", "/nao/existe.txt"),
            ("deck", "atribuir", "99", "1"),
            ("web", "--porta", "abc"),
            ("web", "--porta", "99999"),
            ("web", "--nada"),
        ]
        for args in casos:
            codigo, _, err = self.rodar(*args)
            self.assertEqual(codigo, 2, args)
            self.assertTrue(err.strip(), args)

    def test_troca_ilegal_retorna_1(self):
        self.rodar("deck", "definir", "Kangaskhan", str(LISTA))
        codigo, out, _ = self.rodar("troca", "-1 Eri", "+1 Growing Grass Energy")
        self.assertEqual(codigo, 1)
        self.assertIn("5 cópias", out)


if __name__ == "__main__":
    unittest.main()
