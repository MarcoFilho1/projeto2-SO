# Equipe: Marco Antonio de Vasconcelos Souza Filho (20230047533) e Eliabe Rodrigues Pereira (20230047490)
# Testes do OTM e do LRU
import unittest

from algoritmos import fifo, otm, lru

# Casos do PDF: (quadros, referencias, faltas no OTM, faltas no LRU)
CASOS_PDF = [
    (4, [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5], 6, 8),
    (3, [1, 2, 3, 4, 2, 1, 5, 1, 2, 3], 6, 7),
    (3, [1, 2, 5, 2, 3, 4, 7, 2, 7, 4, 5, 3, 5, 2], 8, 10),
    (3, [1, 2, 3, 4, 5, 6], 6, 6),
]


class TestOtm(unittest.TestCase):

    def test_casos_do_pdf(self):
        for quadros, referencias, esperado, _ in CASOS_PDF:
            with self.subTest(referencias=referencias):
                self.assertEqual(otm(quadros, referencias), esperado)

    def test_nunca_perde_para_fifo_nem_lru(self):
        for quadros, referencias, _, _ in CASOS_PDF:
            with self.subTest(referencias=referencias):
                faltas = otm(quadros, referencias)
                self.assertLessEqual(faltas, fifo(quadros, referencias))
                self.assertLessEqual(faltas, lru(quadros, referencias))

    def test_empate_entre_paginas_que_nao_voltam(self):
        # na chegada do 4, as paginas 2 e 3 nunca mais aparecem; qualquer uma pode sair, mas o 1 fica
        self.assertEqual(otm(3, [1, 2, 3, 4, 1]), 4)

    def test_um_quadro(self):
        self.assertEqual(otm(1, [1, 1, 2, 1]), 3)

    def test_mais_quadros_que_paginas(self):
        # so ha faltas na primeira vez de cada pagina
        self.assertEqual(otm(5, [1, 2, 1, 3, 2, 1]), 3)

    def test_nao_muda_a_lista(self):
        referencias = [1, 2, 3, 4, 1, 2, 5]
        otm(3, referencias)
        self.assertEqual(referencias, [1, 2, 3, 4, 1, 2, 5])


class TestLru(unittest.TestCase):

    def test_casos_do_pdf(self):
        for quadros, referencias, _, esperado in CASOS_PDF:
            with self.subTest(referencias=referencias):
                self.assertEqual(lru(quadros, referencias), esperado)

    def test_acerto_muda_a_ordem(self):
        # o acerto no 1 faz o 2 virar o menos usado; no fifo o 1 continua sendo o mais antigo
        referencias = [1, 2, 1, 3, 1]
        self.assertEqual(lru(2, referencias), 3)
        self.assertEqual(fifo(2, referencias), 4)

    def test_um_quadro(self):
        self.assertEqual(lru(1, [1, 1, 2, 1]), 3)

    def test_mais_quadros_que_paginas(self):
        self.assertEqual(lru(5, [1, 2, 1, 3, 2, 1]), 3)

    def test_nao_muda_a_lista(self):
        referencias = [1, 2, 3, 4, 1, 2, 5]
        lru(3, referencias)
        self.assertEqual(referencias, [1, 2, 3, 4, 1, 2, 5])


if __name__ == "__main__":
    unittest.main()
