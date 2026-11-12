import unittest
from pathlib import Path

from tcghelper.parser import parse

AMOSTRAS = Path(__file__).parent.parent / "amostras" / "logs"


class TestAmostraAlakazam(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        texto = (AMOSTRAS / "2026-11-11_vs-alakazam_derrota.txt").read_text(encoding="utf-8")
        cls.p = parse(texto)

    def test_jogadores(self):
        self.assertEqual(self.p.eu, "GiovanniKA")
        self.assertEqual(self.p.oponente, "Oponente1")

    def test_quem_comecou(self):
        self.assertEqual(self.p.comecou, "Oponente1")

    def test_resultado(self):
        self.assertEqual(self.p.vencedor, "Oponente1")
        self.assertEqual(self.p.resultado, "derrota")
        self.assertEqual(self.p.motivo, "Knocked Out with no Benched Pokémon.")

    def test_turnos(self):
        self.assertEqual(self.p.turnos, 5)

    def test_prizes(self):
        self.assertEqual(self.p.prizes, {"GiovanniKA": 0, "Oponente1": 2})

    def test_mao_inicial(self):
        self.assertEqual(self.p.mao_inicial, [
            "Dwebble", "Jumbo Ice Cream", "Spiky Energy", "Jumbo Ice Cream",
            "Boss's Orders", "Mist Energy", "Dwebble",
        ])

    def test_jogadas(self):
        # (turno, carta) — turno 0 = Setup. O Crustle da Ascension veio do deck, não conta.
        self.assertEqual(self.p.jogadas, [
            (0, "Dwebble"),
            (2, "Dwebble"),
            (2, "Mist Energy"),
            (4, "Growing Grass Energy"),
            (4, "Boss's Orders"),
        ])

    def test_pokemon_oponente(self):
        self.assertEqual(self.p.pokemon_oponente, [
            "Fan Rotom", "Dunsparce", "Abra", "Kadabra", "Dudunsparce", "Pikipek", "Alakazam",
        ])


class TestAmostraZacianMulligan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        texto = (AMOSTRAS / "2026-11-11_vs-zacian_derrota_mulligan.txt").read_text(encoding="utf-8")
        cls.p = parse(texto)

    def test_basico(self):
        self.assertEqual(self.p.eu, "GiovanniKA")
        self.assertEqual(self.p.oponente, "Oponente9")
        self.assertEqual(self.p.comecou, "GiovanniKA")
        self.assertEqual(self.p.resultado, "derrota")
        self.assertEqual(self.p.turnos, 2)
        self.assertEqual(self.p.prizes, {"GiovanniKA": 0, "Oponente9": 1})

    def test_mulligans(self):
        self.assertEqual(self.p.mulligans, {"GiovanniKA": 1, "Oponente9": 1})

    def test_mao_inicial_desconhecida_apos_mulligan(self):
        # O log mostra a mão descartada no mulligan, mas não a nova.
        self.assertIsNone(self.p.mao_inicial)

    def test_jogadas(self):
        self.assertEqual(self.p.jogadas, [(0, "Azurill")])

    def test_pokemon_oponente_com_apostrofo_no_nome(self):
        self.assertEqual(self.p.pokemon_oponente, ["Hop's Zacian ex", "Hop's Snorlax", "Beldum"])


class TestAmostraKangaskhanTalonflame(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        texto = (AMOSTRAS / "2026-11-11_vs-kangaskhan-talonflame_derrota.txt").read_text(encoding="utf-8")
        cls.p = parse(texto)

    def test_partida(self):
        p = self.p
        self.assertEqual((p.eu, p.oponente, p.comecou), ("GiovanniKA", "Oponente11", "GiovanniKA"))
        self.assertEqual(p.resultado, "derrota")
        self.assertEqual(p.turnos, 2)
        self.assertEqual(p.prizes, {"GiovanniKA": 0, "Oponente11": 1})
        self.assertEqual(p.mulligans, {"GiovanniKA": 0, "Oponente11": 0})
        self.assertEqual(len(p.mao_inicial), 7)
        self.assertEqual(p.jogadas, [(0, "Dwebble")])
        # O Mega Kangaskhan ex descartado pelo Ultra Ball não entra em duplicidade.
        self.assertEqual(p.pokemon_oponente, ["Mega Kangaskhan ex", "Talonflame ex"])


class TestCasosSinteticos(unittest.TestCase):
    def test_habilidade_jogada_como_played_nao_conta_como_carta(self):
        # O log mostra a habilidade do Dudunsparce como "played Dudunsparce."
        log = (
            "Setup\nEu drew 7 cards for the opening hand.\n- 7 drawn cards.\n   • Dunsparce\n"
            "Ele drew 7 cards for the opening hand.\n- 7 drawn cards.\n"
            "Eu played Dunsparce to the Active Spot.\n\n"
            "Eu's Turn\nEu drew Dudunsparce.\n"
            "Eu evolved Dunsparce to Dudunsparce in the Active Spot.\n"
            "Eu played Dudunsparce.\n- Eu drew 3 cards.\n"
        )
        p = parse(log)
        self.assertEqual(p.jogadas, [(0, "Dunsparce"), (1, "Dudunsparce")])

    def test_apostrofo_curvo(self):
        log = (
            "Setup\nEu drew 7 cards for the opening hand.\n- 7 drawn cards.\n   • Abra\n"
            "Ele drew 7 cards for the opening hand.\n- 7 drawn cards.\n\n"
            "Ele’s Turn\nEle’s Fan Rotom used Fan Call.\n"
        )
        p = parse(log)
        self.assertEqual(p.turnos, 1)
        self.assertEqual(p.pokemon_oponente, ["Fan Rotom"])


if __name__ == "__main__":
    unittest.main()
