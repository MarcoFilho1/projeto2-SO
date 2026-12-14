# Equipe: Marco Antonio de Vasconcelos Souza Filho (20230047533) e Eliabe Rodrigues Pereira (20230047490)
# Testes do FIFO e da leitura da entrada
import unittest

from algoritmos import fifo
from main import ler_entrada


class TestLerEntrada(unittest.TestCase):

    def test_exemplo_do_pdf(self):
        texto = "4\n1\n2\n3\n4\n1\n2\n5\n1\n2\n3\n4\n5\n"
        self.assertEqual(ler_entrada(texto), (4, [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]))

    def test_espacos_no_fim_das_linhas(self):
        # o 2o caso de teste do PDF vem assim quando e copiado
        self.assertEqual(ler_entrada("3\n1 \n2 \n5 \n"), (3, [1, 2, 5]))

    def test_linhas_vazias_no_fim(self):
        self.assertEqual(ler_entrada("3\n1\n2\n\n\n"), (3, [1, 2]))

    def test_sem_quebra_de_linha_no_final(self):
        self.assertEqual(ler_entrada("3\n1\n2"), (3, [1, 2]))

    def test_arquivo_do_windows(self):
        # bloco de notas: caractere invisivel (BOM) no inicio e \r\n no fim das linhas
        self.assertEqual(ler_entrada("﻿3\r\n1\r\n2\r\n"), (3, [1, 2]))


class TestFifo(unittest.TestCase):

    def test_casos_do_pdf(self):
        casos = [
            (4, [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5], 10),
            (3, [1, 2, 3, 4, 2, 1, 5, 1, 2, 3], 8),
            (3, [1, 2, 5, 2, 3, 4, 7, 2, 7, 4, 5, 3, 5, 2], 9),
            (3, [1, 2, 3, 4, 5, 6], 6),
        ]
        for quadros, referencias, esperado in casos:
            with self.subTest(referencias=referencias):
                self.assertEqual(fifo(quadros, referencias), esperado)

    def test_anomalia_de_belady(self):
        # mesma sequencia do 1o caso do PDF: com menos quadros, o fifo tem menos faltas
        referencias = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        self.assertEqual(fifo(3, referencias), 9)
        self.assertEqual(fifo(4, referencias), 10)

    def test_mais_quadros_que_paginas(self):
        # so ha faltas na primeira vez de cada pagina
        self.assertEqual(fifo(5, [1, 2, 1, 3, 2, 1]), 3)

    def test_mesma_pagina_repetida(self):
        self.assertEqual(fifo(3, [7, 7, 7, 7]), 1)

    def test_um_quadro(self):
        # cada troca de pagina e uma falta
        self.assertEqual(fifo(1, [1, 1, 2, 1, 2, 2]), 4)

    def test_nao_muda_a_lista(self):
        referencias = [1, 2, 3, 4, 1, 2, 5]
        fifo(3, referencias)
        self.assertEqual(referencias, [1, 2, 3, 4, 1, 2, 5])


if __name__ == "__main__":
    unittest.main()
