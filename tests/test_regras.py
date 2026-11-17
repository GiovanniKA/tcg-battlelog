import unittest

from tcghelper import analise, regras


class TestRegras(unittest.TestCase):
    def setUp(self):
        self.deck = analise.ler_deck()

    def test_tipo_da_carta_para_o_site(self):
        casos = {"Boss's Orders": "apoiador", "Pokégear 3.0": "item", "Hero's Cape": "ferramenta",
                 "Festival Grounds": "estadio", "Mist Energy": "energia", "Carta Que Não Existe": None,
                 "../pyproject": None}
        for nome, tipo in casos.items():
            self.assertEqual(regras.tipo_da_carta(nome), tipo, nome)
        # Pokémon conhecidos pela lista ou pelo log não dependem do texto do arquivo.
        lista = "Pokémon: 2\n1 Fan Rotom\n1 Crustle\n\nTreinador: 1\n1 Switch\n"
        self.assertEqual(regras.pokemon_da_lista(lista), {"Fan Rotom", "Crustle"})
        self.assertEqual(regras.tipo_da_carta("Fan Rotom", {"Fan Rotom"}), "pokemon")

    def test_lista_atual_e_legal(self):
        self.assertEqual(regras.validar(self.deck), [])

    def test_quinta_copia_de_energia_especial_e_ilegal(self):
        novo, prob = regras.aplicar_troca(self.deck, ["-1 Eri", "+1 Growing Grass Energy"])
        self.assertEqual(prob, [])
        self.assertTrue(any("Growing Grass Energy: 5 cópias" in p for p in regras.validar(novo)))

    def test_energia_basica_nao_tem_limite(self):
        novo, _ = regras.aplicar_troca(self.deck, ["-1 Eri", "+5 Grass Energy", "-4 Jumbo Ice Cream"])
        self.assertEqual(regras.validar(novo), [])
        self.assertTrue(regras.energia_basica("Basic Psychic Energy"))
        self.assertFalse(regras.energia_basica("Spiky Energy"))

    def test_troca_que_nao_fecha_60(self):
        novo, _ = regras.aplicar_troca(self.deck, ["+1 Dwebble"])
        self.assertTrue(any("61 cartas" in p for p in regras.validar(novo)))

    def test_tirar_carta_que_nao_existe(self):
        _, prob = regras.aplicar_troca(self.deck, ["-1 Special Red Card"])
        self.assertTrue(prob)

    def test_nome_de_carta_nao_sai_da_pasta(self):
        for nome in ("../PROJETO", "..", "a/b", "a\\b", ".oculto", ""):
            self.assertIsNone(regras.arquivo_da_carta(nome), nome)
        self.assertFalse(regras.ace_spec("../README"))
        self.assertIsNotNone(regras.arquivo_da_carta("Hero's Cape"))


if __name__ == "__main__":
    unittest.main()
