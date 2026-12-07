import math
import unittest

import numpy as np

from src.espectral import (
    analisar_espectro_gram,
    decomposicao_espectral_simetrica,
    eh_simetrica,
    reconstruir_espectral,
    residuos_autovetores,
)


class TestEspectral(unittest.TestCase):
    def setUp(self):
        self.A_p1 = np.array(
            [
                [2.0, 2.0, 0.0],
                [0.0, 0.0, 4.0],
                [3.0, 1.0, 0.0],
            ]
        )

    def test_espectro_gram_exemplo_p1(self):
        res = analisar_espectro_gram(self.A_p1)
        lam = res["autovalores"]
        Q = res["autovetores"]
        G = res["gram"]

        esperado = np.array([9.0 + math.sqrt(65.0), 16.0, 9.0 - math.sqrt(65.0)])
        np.testing.assert_allclose(lam, esperado, rtol=1e-12, atol=1e-12)
        self.assertTrue(np.all(lam >= -1e-12))

        # Reconstrução espectral e ortogonalidade Q^T Q = I
        self.assertLess(res["erro_reconstrucao_frobenius"], 1e-12)
        self.assertLess(res["erro_ortogonalidade_frobenius"], 1e-12)
        np.testing.assert_allclose(Q.T @ Q, np.eye(3), rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(reconstruir_espectral(lam, Q), G, rtol=1e-12, atol=1e-12)

        # Resíduos ||G q_i - lambda_i q_i||_2 ~ 0 (invariante ao sinal do autovetor)
        np.testing.assert_allclose(res["residuos"], np.zeros(3), atol=1e-12)
        # Autovetor associado a lambda=16 aponta na direção +-e3
        self.assertAlmostEqual(abs(float(Q[2, 1])), 1.0, places=12)

    def test_matriz_singular_e_dependencia_linear(self):
        # Coluna 1 = Coluna 0 => posto 2 => menor autovalor é 0 e autovetor está em ker(A)
        A_sing = np.array([[2.0, 2.0, 0.0], [1.0, 1.0, 3.0], [0.0, 0.0, 1.0]])
        res = analisar_espectro_gram(A_sing)
        lam = res["autovalores"]
        Q = res["autovetores"]
        self.assertAlmostEqual(float(lam[-1]), 0.0, places=12)
        # Autovetor associado ao autovalor nulo satisfaz A q_null = 0
        np.testing.assert_allclose(A_sing @ Q[:, -1], np.zeros(3), atol=1e-12)

    def test_autovalores_repetidos_equivalencia_autoespaco(self):
        # Bloco com autovalor 5 repetido (multiplicidade 2) e autovalor 2 (multiplicidade 1)
        G_rep = np.diag([5.0, 5.0, 2.0])
        lam, Q = decomposicao_espectral_simetrica(G_rep)
        np.testing.assert_allclose(lam, [5.0, 5.0, 2.0], rtol=1e-12, atol=1e-12)
        # Equivalência de autoespaço via projetor ortogonal Q_sub Q_sub^T (independente de base/sinal)
        Q_sub = Q[:, :2]
        P_sub = Q_sub @ Q_sub.T
        np.testing.assert_allclose(P_sub, np.diag([1.0, 1.0, 0.0]), rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(reconstruir_espectral(lam, Q), G_rep, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(residuos_autovetores(G_rep, lam, Q), np.zeros(3), atol=1e-12)

    def test_validacoes_erros_e_vazia(self):
        self.assertTrue(eh_simetrica([[1.0, 2.0], [2.0, 3.0]]))
        self.assertFalse(eh_simetrica([[1.0, 2.0], [0.0, 3.0]]))

        with self.assertRaises(ValueError):
            decomposicao_espectral_simetrica([[1.0, 2.0], [0.0, 3.0]])
        with self.assertRaises(ValueError):
            decomposicao_espectral_simetrica([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
        for inv in [np.nan, np.inf, -np.inf]:
            with self.assertRaises(ValueError):
                decomposicao_espectral_simetrica([[inv, 0.0], [0.0, 1.0]])

        lam_v, Q_v = decomposicao_espectral_simetrica(np.zeros((0, 0)))
        self.assertEqual(lam_v.shape, (0,))
        self.assertEqual(Q_v.shape, (0, 0))


if __name__ == "__main__":
    unittest.main()
