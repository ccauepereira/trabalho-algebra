import math
import unittest

import numpy as np

from src.espectral import decomposicao_espectral_simetrica
from src.gram import matriz_gram_caracteristicas, matriz_gram_documentos
from src.svd import (
    aproximacao_posto_k,
    coordenadas_reduzidas,
    decompor_svd,
    energia_espectral_acumulada,
    erro_frobenius_teorico,
    parametros_svd_truncada,
    projetar_no_espaco_original,
    projetor_ortogonal,
)


class TestSVD(unittest.TestCase):
    def setUp(self):
        # Matriz retangular (4 x 3) bem condicionada
        self.A_ret = np.array(
            [
                [3.0, 1.0, 0.0],
                [1.0, 3.0, 0.0],
                [0.0, 0.0, 2.0],
                [1.0, -1.0, 1.0],
            ]
        )

    def test_dimensoes_reconstrucao_ortonormalidade_e_ordem(self):
        # SVD econômica
        U, s, Vt = decompor_svd(self.A_ret, completa=False)
        self.assertEqual(U.shape, (4, 3))
        self.assertEqual(s.shape, (3,))
        self.assertEqual(Vt.shape, (3, 3))
        self.assertTrue(np.all(s[:-1] >= s[1:]))
        self.assertTrue(np.all(s >= 0.0))

        np.testing.assert_allclose(U.T @ U, np.eye(3), rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(Vt @ Vt.T, np.eye(3), rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose((U * s) @ Vt, self.A_ret, rtol=1e-12, atol=1e-12)

        # SVD completa
        U_full, s_full, Vt_full = decompor_svd(self.A_ret, completa=True)
        self.assertEqual(U_full.shape, (4, 4))
        self.assertEqual(Vt_full.shape, (3, 3))
        Sigma_full = np.zeros_like(self.A_ret)
        np.fill_diagonal(Sigma_full, s_full)
        np.testing.assert_allclose(U_full @ Sigma_full @ Vt_full, self.A_ret, rtol=1e-12, atol=1e-12)

    def test_conexao_valores_singulares_com_autovalores_gram(self):
        _, s, _ = decompor_svd(self.A_ret)
        lam_docs, _ = decomposicao_espectral_simetrica(matriz_gram_documentos(self.A_ret))
        lam_feat, _ = decomposicao_espectral_simetrica(matriz_gram_caracteristicas(self.A_ret))
        np.testing.assert_allclose(s, np.sqrt(np.maximum(lam_docs, 0.0)), rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(s, np.sqrt(np.maximum(lam_feat[:3], 0.0)), rtol=1e-12, atol=1e-12)

    def test_posto_reduzido_erro_frobenius_e_energia(self):
        U, s, _ = decompor_svd(self.A_ret)
        energia = energia_espectral_acumulada(s)
        self.assertAlmostEqual(float(energia[-1]), 1.0, places=12)
        self.assertTrue(np.all(energia[:-1] <= energia[1:] + 1e-12))

        for k in range(0, 4):
            A_k = aproximacao_posto_k(self.A_ret, k)
            self.assertLessEqual(np.linalg.matrix_rank(A_k), k)
            erro_real = float(np.linalg.norm(self.A_ret - A_k, ord="fro"))
            erro_teor = erro_frobenius_teorico(s, k)
            self.assertAlmostEqual(erro_real, erro_teor, places=12)

        # Matriz singular (posto 1)
        A_sing = np.array([[1.0, 2.0, 3.0], [2.0, 4.0, 6.0]])
        _, s_sing, _ = decompor_svd(A_sing)
        self.assertAlmostEqual(float(s_sing[1]), 0.0, places=12)
        np.testing.assert_allclose(aproximacao_posto_k(A_sing, 1), A_sing, rtol=1e-12, atol=1e-12)

        # Matriz nula: energia acumulada = zeros (sem NaN)
        A_zero = np.zeros((3, 2))
        _, s_zero, _ = decompor_svd(A_zero)
        np.testing.assert_array_equal(energia_espectral_acumulada(s_zero), [0.0, 0.0])

    def test_projecoes_ortogonais_idempotencia_e_simetria(self):
        U, _, _ = decompor_svd(self.A_ret)
        U_k = U[:, :2]
        P_k = projetor_ortogonal(U_k)

        # Idempotência P_k^2 = P_k e simetria P_k^T = P_k
        np.testing.assert_allclose(P_k @ P_k, P_k, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(P_k.T, P_k, rtol=1e-12, atol=1e-12)

        # A_k = P_k A = U_k (U_k^T A)
        A_k = aproximacao_posto_k(self.A_ret, 2)
        np.testing.assert_allclose(P_k @ self.A_ret, A_k, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(projetar_no_espaco_original(U_k, self.A_ret), A_k, rtol=1e-12, atol=1e-12)

        # Erro (x - P_k x) é ortogonal à projeção P_k x
        x = np.array([1.0, -2.0, 3.0, 0.5])
        z = coordenadas_reduzidas(U_k, x)
        self.assertEqual(z.shape, (2,))
        x_proj = projetar_no_espaco_original(U_k, x)
        self.assertAlmostEqual(float(np.dot(x - x_proj, x_proj)), 0.0, places=12)

    def test_parametros_e_erros(self):
        self.assertEqual(parametros_svd_truncada(100, 80, 10), 10 * (100 + 80 + 1))
        with self.assertRaises(ValueError):
            aproximacao_posto_k(self.A_ret, -1)
        with self.assertRaises(ValueError):
            aproximacao_posto_k(self.A_ret, 4)
        with self.assertRaises(TypeError):
            aproximacao_posto_k(self.A_ret, True)
        with self.assertRaises(ValueError):
            decompor_svd([[np.nan, 1.0], [0.0, 1.0]])
        with self.assertRaises(ValueError):
            energia_espectral_acumulada([-1.0, 2.0])


if __name__ == "__main__":
    unittest.main()
