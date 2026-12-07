import unittest

import numpy as np

from src.vetores import (
    tokenizar, vocabulario, vetorizar, matriz_termo_documento,
    produto_escalar, norma, cosseno, escores_cosseno, ranking_lexical,
)


class TestVetores(unittest.TestCase):
    def setUp(self):
        self.docs = ["matemática matemática matemática computação computação",
                     "matemática computação computação", "futebol futebol futebol futebol"]
        self.termos = vocabulario(self.docs)
        self.A = matriz_termo_documento(self.docs, self.termos)
        self.q = vetorizar("matemática computação", self.termos)

    def test_tokenizacao(self):
        self.assertEqual(tokenizar("MATEMÁTICA, computação!"), ["matemática", "computação"])

    def test_matriz(self):
        self.assertEqual(self.termos, ["computação", "futebol", "matemática"])
        np.testing.assert_array_equal(self.A, [[2, 2, 0], [0, 0, 4], [3, 1, 0]])

    def test_produto_norma(self):
        self.assertEqual(produto_escalar([3, 4], [1, 2]), 11)
        self.assertEqual(norma([3, 4]), 5)

    def test_cosseno_geometrico(self):
        self.assertAlmostEqual(cosseno([1, 0], [2, 0]), 1)
        self.assertAlmostEqual(cosseno([1, 0], [0, 1]), 0)
        self.assertAlmostEqual(cosseno([1, 0], [-1, 0]), -1)

    def test_zero(self):
        self.assertEqual(cosseno([0, 0], [1, 0]), 0)
        self.assertEqual(ranking_lexical(self.A, vetorizar("desconhecido", self.termos)), [])

    def test_escores(self):
        esperado = [5 / np.sqrt(26), 3 / np.sqrt(10), 0]
        np.testing.assert_allclose(escores_cosseno(self.A, self.q), esperado)
        np.testing.assert_allclose(escores_cosseno(self.A, self.q),
                                   [cosseno(self.q, d) for d in self.A.T])

    def test_ranking(self):
        self.assertEqual([i for i, _ in ranking_lexical(self.A, self.q)], [0, 1])
        self.assertEqual(ranking_lexical(self.A, self.q, 0), [])

    def test_empate(self):
        self.assertEqual([i for i, _ in ranking_lexical(np.ones((2, 3)), np.ones(2))],
                         [0, 1, 2])

    def test_dimensao(self):
        with self.assertRaises(ValueError):
            produto_escalar([1], [1, 2])
        with self.assertRaises(ValueError):
            escores_cosseno(self.A, np.ones(2))

    def test_colecao_vazia(self):
        A = matriz_termo_documento([], ["a"])
        self.assertEqual(A.shape, (1, 0))
        self.assertEqual(ranking_lexical(A, np.ones(1)), [])


if __name__ == "__main__":
    unittest.main()
