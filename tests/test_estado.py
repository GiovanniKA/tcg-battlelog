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

    def test_mao_escondida_apos_mulligan_e_reconstruida(self):
        # As 7 cartas da mão pós-mulligan saem das jogadas: Azurill (Ativo) + as 6 que foram usadas depois.
        texto = (AMOSTRAS / "2026-11-11_vs-kangaskhan-crustle_vitoria_desistencia.txt").read_text(encoding="utf-8")
        primeira = estado.reconstruir(texto, analise.ler_deck())[0]
        self.assertTrue(primeira.eu["mao_deduzida"])
        self.assertEqual(primeira.eu["mao_oculta"], 0)
        self.assertEqual(primeira.eu["mao"], {
            "Dwebble": 1, "Growing Grass Energy": 1, "Team Rocket's Petrel": 1, "Lillie's Determination": 1,
            "Mega Kangaskhan ex": 1, "Tasty Rice Ball": 2})  # uma Rice Ball é a compra do T2

    def test_tamanho_da_mao_do_oponente(self):
        # Partida #1: no T5 o Powerful Hand pôs 26 contadores (2 por carta) => 13 cartas na mão dele.
        # Na foto do T4 ele tem 8; no T5: +1 compra, -1 Dawn, +3, -1 evolução, +3 (Dudunsparce), -1 Dunsparce,
        # -1 evolução, +3 (Psychic Draw), -1 Energia = 13.
        texto = (AMOSTRAS / "2026-11-11_vs-alakazam_derrota.txt").read_text(encoding="utf-8")
        fotos = {f.turno: f for f in estado.reconstruir(texto, analise.ler_deck())}
        self.assertEqual(fotos[2].oponente["mao_n"], 6)
        self.assertEqual(fotos[4].oponente["mao_n"], 8)

    def test_mao_do_oponente_nunca_negativa(self):
        lista = analise.ler_deck()
        for f in sorted(AMOSTRAS.glob("*.txt")):
            for foto in estado.reconstruir(f.read_text(encoding="utf-8"), lista):
                self.assertGreaterEqual(foto.oponente["mao_n"], 0, f"{f.name} T{foto.turno}")

    def test_cabecalho_de_turno_numerado(self):
        # Formato de logs mais antigos do Live: "Turn # N - Jogador's Turn".
        log = (
            "Setup\nA decided to go first.\nA drew 7 cards for the opening hand.\n- 7 drawn cards.\n"
            "B drew 7 cards for the opening hand.\n- 7 drawn cards.\n   • Raikou V, Ultra Ball\n"
            "A played Drifloon to the Active Spot.\nB played Raikou V to the Active Spot.\n\n"
            "Turn # 1 - A's Turn\nA drew a card.\nA ended their turn.\n\n"
            "Turn # 1 - B's Turn\nB drew Ultra Ball.\nB played Ultra Ball.\n"
        )
        fotos = estado.reconstruir(log, {"Raikou V": 1, "Ultra Ball": 2})
        self.assertEqual([f.turno for f in fotos], [2])
        self.assertEqual(fotos[0].eu["mao"], {"Ultra Ball": 2})

    def test_special_red_card_e_run_away_draw(self):
        # Partida vs Golisopod: o Special Red Card manda 6 cartas da minha mão para o fundo do deck,
        # e o "Dudunsparce used Run Away Draw" embaralha o próprio Pokémon (não a mão dele).
        texto = (AMOSTRAS / "2026-11-16_vs-golisopod-dudunsparce_vitoria_desistencia.txt").read_text(encoding="utf-8")
        fotos = {f.turno: f for f in estado.reconstruir(texto, analise.ler_deck())}
        self.assertIsNone(fotos[22].aviso)
        self.assertEqual(sum(fotos[22].eu["mao"].values()), fotos[22].eu["mao_n"])

    def test_crispin_liga_energia_do_deck(self):
        # #9: o Crispin do T9 liga Darkness do deck num Munkidori (sub-linha). No T14 há 2 Darkness em jogo.
        texto = (AMOSTRAS / "2026-11-16_vs-golisopod-dudunsparce_vitoria_desistencia.txt").read_text(encoding="utf-8")
        fotos = {f.turno: f for f in estado.reconstruir(texto, analise.ler_deck())}
        self.assertEqual(fotos[14].oponente["campo"].get("Basic Darkness Energy"), 2)


if __name__ == "__main__":
    unittest.main()
