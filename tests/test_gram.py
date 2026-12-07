import math
import unittest

import numpy as np

from src.gram import (
    documentos_semelhantes,
    matriz_gram_caracteristicas,
    matriz_gram_documentos,
    matriz_similaridade_cosseno,
)
from src.tfidf import pesos_idf, ponderar_matriz
from src.vetores import cosseno, norma, produto_escalar

try:
    from sklearn.metrics.pairwise import cosine_similarity
except ImportError:  # pragma: no cover - dependência opcional de validação
    cosine_similarity = None


class TestGram(unittest.TestCase):
    def setUp(self):
        # Matriz obrigatória da P1 / Seção 9 da P4 (m = 3 termos, n = 3 documentos)
        self.A_p1 = np.array(
            [
                [2.0, 2.0, 0.0],
                [0.0, 0.0, 4.0],
                [3.0, 1.0, 0.0],
            ]
        )

    def test_exemplo_manual_p1_dimensoes_simetria_diagonal_e_ortogonalidade(self):
        G_docs = matriz_gram_documentos(self.A_p1)
        G_esperado = np.array(
            [
                [13.0, 7.0, 0.0],
                [7.0, 5.0, 0.0],
                [0.0, 0.0, 16.0],
            ]
        )
        self.assertEqual(G_docs.shape, (3, 3))
        np.testing.assert_allclose(G_docs, G_esperado, rtol=1e-12, atol=1e-12)

        # Simetria: G^T = G
        np.testing.assert_allclose(G_docs, G_docs.T, rtol=1e-12, atol=1e-12)

        # Diagonal principal: G_ii = ||d_i||_2^2
        for i in range(self.A_p1.shape[1]):
            self.assertAlmostEqual(G_docs[i, i], norma(self.A_p1[:, i]) ** 2, places=12)

        # Ortogonalidade: D3 ortogonal a D1 e D2
        self.assertAlmostEqual(G_docs[0, 2], 0.0, places=12)
        self.assertAlmostEqual(G_docs[1, 2], 0.0, places=12)
        self.assertAlmostEqual(produto_escalar(self.A_p1[:, 0], self.A_p1[:, 2]), 0.0, places=12)

        # Similaridade entre D1 e D2: 7 / sqrt(65)
        C = matriz_similaridade_cosseno(self.A_p1)
        self.assertAlmostEqual(C[0, 1], 7.0 / math.sqrt(65.0), places=12)
        self.assertAlmostEqual(C[1, 0], 7.0 / math.sqrt(65.0), places=12)
        np.testing.assert_allclose(np.diag(C), [1.0, 1.0, 1.0], rtol=1e-12, atol=1e-12)
        self.assertAlmostEqual(C[0, 2], 0.0, places=12)
        self.assertAlmostEqual(C[1, 2], 0.0, places=12)

        # Distinção de dimensões entre A^T A (n x n) e A A^T (m x m) em matriz retangular
        A_ret = np.array(
            [
                [1.0, 2.0, 0.0, 1.0],
                [0.0, 1.0, 3.0, 2.0],
            ]
        )  # m = 2, n = 4
        G_d = matriz_gram_documentos(A_ret)
        G_c = matriz_gram_caracteristicas(A_ret)
        self.assertEqual(G_d.shape, (4, 4))
        self.assertEqual(G_c.shape, (2, 2))
        np.testing.assert_allclose(G_d, G_d.T, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(G_c, G_c.T, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(G_c, [[6.0, 4.0], [4.0, 14.0]], rtol=1e-12, atol=1e-12)

    def test_semidefinicao_positiva(self):
        # x^T G x = ||A x||_2^2 >= 0 para vetores variados (inclusive com coordenadas negativas)
        A = np.array(
            [
                [2.0, -1.0, 2.0, 0.0],
                [1.0, 3.0, 1.0, -2.0],
                [-1.0, 2.0, -1.0, 1.0],
            ]
        )
        G = matriz_gram_documentos(A)
        rng = np.random.default_rng(123)
        vetores_x = [
            np.array([1.0, 0.0, -1.0, 0.0]),  # vetor do núcleo: x^T G x = 0
            np.array([1.0, 1.0, 1.0, 1.0]),
            np.array([-2.0, 3.0, -0.5, 4.0]),
            *[rng.normal(size=4) for _ in range(10)],
        ]
        for x in vetores_x:
            forma_quad = float(x.T @ G @ x)
            norma_ax_sq = norma(A @ x) ** 2
            self.assertGreaterEqual(forma_quad, -1e-12)
            self.assertAlmostEqual(forma_quad, norma_ax_sq, places=11)

    def test_nucleo_posto_e_dependencia_linear(self):
        # 1) Documentos linearmente independentes (posto máximo = 3)
        A_li = np.array([[1.0, 0.0, 0.0], [0.0, 2.0, 0.0], [0.0, 0.0, 3.0]])
        G_li = matriz_gram_documentos(A_li)
        self.assertEqual(np.linalg.matrix_rank(A_li), 3)
        self.assertEqual(np.linalg.matrix_rank(G_li), 3)

        # 2) Documento duplicado: d2 = d1 => x = (1, -1, 0)^T pertence a ker(A) e ker(A^T A)
        A_dup = np.array([[2.0, 2.0, 0.0], [1.0, 1.0, 3.0], [0.0, 0.0, 1.0]])
        G_dup = matriz_gram_documentos(A_dup)
        x_dup = np.array([1.0, -1.0, 0.0])
        np.testing.assert_allclose(A_dup @ x_dup, np.zeros(3), atol=1e-12)
        np.testing.assert_allclose(G_dup @ x_dup, np.zeros(3), atol=1e-12)
        self.assertEqual(np.linalg.matrix_rank(A_dup), 2)
        self.assertEqual(np.linalg.matrix_rank(G_dup), 2)

        # 3) Vetor proporcional: d2 = 3 * d1 => x = (3, -1, 0)^T pertence a ker(A) e ker(A^T A)
        A_prop = np.array([[1.0, 3.0, 0.0], [2.0, 6.0, 1.0], [0.0, 0.0, 2.0]])
        G_prop = matriz_gram_documentos(A_prop)
        x_prop = np.array([3.0, -1.0, 0.0])
        np.testing.assert_allclose(A_prop @ x_prop, np.zeros(3), atol=1e-12)
        np.testing.assert_allclose(G_prop @ x_prop, np.zeros(3), atol=1e-12)
        # Vetor fora do núcleo: Ax != 0 implica Gx != 0
        x_fora = np.array([1.0, 0.0, 1.0])
        self.assertGreater(norma(A_prop @ x_fora), 0.0)
        self.assertGreater(norma(G_prop @ x_fora), 0.0)
        self.assertEqual(np.linalg.matrix_rank(A_prop), 2)
        self.assertEqual(np.linalg.matrix_rank(G_prop), 2)
        # Cosseno entre vetores proporcionais positivos é 1.0
        C_prop = matriz_similaridade_cosseno(A_prop)
        self.assertAlmostEqual(C_prop[0, 1], 1.0, places=12)

        # 4) Coluna nula: reduz posto e gera linha/coluna nulas na Gram e na similaridade
        A_nula = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 2.0]])
        G_nula = matriz_gram_documentos(A_nula)
        C_nula = matriz_similaridade_cosseno(A_nula)
        self.assertEqual(np.linalg.matrix_rank(A_nula), 2)
        self.assertEqual(np.linalg.matrix_rank(G_nula), 2)
        np.testing.assert_array_equal(G_nula[:, 1], [0.0, 0.0, 0.0])
        np.testing.assert_array_equal(G_nula[1, :], [0.0, 0.0, 0.0])
        np.testing.assert_allclose(np.diag(C_nula), [1.0, 0.0, 1.0], rtol=1e-12, atol=1e-12)

    def test_equivalencia_cosseno_individual_e_entradas_negativas(self):
        # Matriz real genérica com entradas positivas, negativas e coluna nula
        A_gen = np.array(
            [
                [1.0, -1.0, 0.0, 2.0],
                [2.0, -2.0, 0.0, -1.0],
                [-1.0, 1.0, 0.0, 3.0],
            ]
        )
        C = matriz_similaridade_cosseno(A_gen)
        n = A_gen.shape[1]
        for i in range(n):
            for j in range(n):
                self.assertAlmostEqual(
                    C[i, j], cosseno(A_gen[:, i], A_gen[:, j]), places=12
                )
        # d1 = -d0 => cosseno = -1.0
        self.assertAlmostEqual(C[0, 1], -1.0, places=12)
        # Coluna nula (índice 2) tem diagonal 0.0
        self.assertEqual(C[2, 2], 0.0)
        # C = A_hat^T A_hat permanece simétrica e semidefinida positiva
        np.testing.assert_allclose(C, C.T, rtol=1e-12, atol=1e-12)
        x = np.array([1.0, -2.0, 0.5, 3.0])
        self.assertGreaterEqual(float(x.T @ C @ x), -1e-12)

    def test_conexao_tfidf_BTB_igual_AT_D2_A(self):
        w = pesos_idf(self.A_p1)
        B = ponderar_matriz(self.A_p1, w)
        G_B = matriz_gram_documentos(B)
        D2 = np.diag(w**2)
        G_formula = self.A_p1.T @ D2 @ self.A_p1
        np.testing.assert_allclose(G_B, G_formula, rtol=1e-12, atol=1e-12)

    def test_colecoes_e_vocabulario_vazios(self):
        A_sem_docs = np.zeros((3, 0), dtype=float)
        self.assertEqual(matriz_gram_documentos(A_sem_docs).shape, (0, 0))
        self.assertEqual(matriz_gram_caracteristicas(A_sem_docs).shape, (3, 3))
        np.testing.assert_array_equal(matriz_gram_caracteristicas(A_sem_docs), np.zeros((3, 3)))
        self.assertEqual(matriz_similaridade_cosseno(A_sem_docs).shape, (0, 0))

        A_sem_termos = np.zeros((0, 3), dtype=float)
        G_st = matriz_gram_documentos(A_sem_termos)
        self.assertEqual(G_st.shape, (3, 3))
        np.testing.assert_array_equal(G_st, np.zeros((3, 3)))
        self.assertEqual(matriz_gram_caracteristicas(A_sem_termos).shape, (0, 0))
        np.testing.assert_array_equal(matriz_similaridade_cosseno(A_sem_termos), np.zeros((3, 3)))

        A_vazia = np.zeros((0, 0), dtype=float)
        self.assertEqual(matriz_gram_documentos(A_vazia).shape, (0, 0))
        self.assertEqual(matriz_similaridade_cosseno(A_vazia).shape, (0, 0))

    def test_rejeita_nan_inf_e_entradas_invalidas(self):
        for invalido in [np.nan, np.inf, -np.inf]:
            M_inv = np.array([[invalido, 1.0], [0.0, 1.0]])
            with self.assertRaises(ValueError):
                matriz_gram_documentos(M_inv)
            with self.assertRaises(ValueError):
                matriz_gram_caracteristicas(M_inv)
            with self.assertRaises(ValueError):
                matriz_similaridade_cosseno(M_inv)
            with self.assertRaises(ValueError):
                documentos_semelhantes(M_inv, indice=0)

        with self.assertRaises(ValueError):
            matriz_gram_documentos([1.0, 2.0])
        with self.assertRaises(ValueError):
            matriz_gram_caracteristicas([1.0, 2.0])
        with self.assertRaises(ValueError):
            matriz_similaridade_cosseno([1.0, 2.0])
        with self.assertRaises(ValueError):
            documentos_semelhantes(np.ones((2, 3)), indice=0)

    def test_documentos_semelhantes_exclui_proprio_e_valida_parametros(self):
        C = matriz_similaridade_cosseno(self.A_p1)
        # Para D1 (índice 0): D2 (índice 1) tem sim = 7/sqrt(65); D3 (índice 2) tem sim = 0 (filtrado)
        sem_d1 = documentos_semelhantes(C, indice=0, k=3)
        self.assertEqual(len(sem_d1), 1)
        self.assertEqual(sem_d1[0][0], 1)
        self.assertAlmostEqual(sem_d1[0][1], 7.0 / math.sqrt(65.0), places=12)
        # Próprio documento nunca aparece
        self.assertNotIn(0, [idx for idx, _ in sem_d1])

        # Para D3 (ortogonal a D1 e D2): nenhum semelhante positivo
        self.assertEqual(documentos_semelhantes(C, indice=2, k=3), [])
        # Com apenas_positivos=False, retorna D1 e D2 empatados em 0.0 na ordem original
        sem_d3_todos = documentos_semelhantes(C, indice=2, k=3, apenas_positivos=False)
        self.assertEqual([idx for idx, _ in sem_d3_todos], [0, 1])

        # k = 0 retorna vazio
        self.assertEqual(documentos_semelhantes(C, indice=0, k=0), [])

        # Empates preservam ordem original dos índices
        C_empate = np.array(
            [
                [1.0, 0.8, 0.8, 0.8],
                [0.8, 1.0, 0.5, 0.5],
                [0.8, 0.5, 1.0, 0.5],
                [0.8, 0.5, 0.5, 1.0],
            ]
        )
        self.assertEqual([i for i, _ in documentos_semelhantes(C_empate, 0, k=2)], [1, 2])

        # Validações de índice e k
        with self.assertRaises(IndexError):
            documentos_semelhantes(C, indice=-1)
        with self.assertRaises(IndexError):
            documentos_semelhantes(C, indice=3)
        with self.assertRaises(TypeError):
            documentos_semelhantes(C, indice=True)
        with self.assertRaises(TypeError):
            documentos_semelhantes(C, indice=0, k=1.5)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            documentos_semelhantes(C, indice=0, k=-1)

    @unittest.skipIf(cosine_similarity is None, "scikit-learn não instalado")
    def test_validacao_cruzada_cosine_similarity_scikit_learn(self):
        # Caso 1: matriz não negativa com coluna nula (documentos nas colunas -> A.T no sklearn)
        A_nao_neg = np.column_stack([self.A_p1, np.zeros(3)])
        C_nosso = matriz_similaridade_cosseno(A_nao_neg)
        C_sk = cosine_similarity(A_nao_neg.T)
        np.testing.assert_allclose(C_nosso, C_sk, rtol=1e-12, atol=1e-12)

        # Caso 2: matriz real genérica (entradas negativas + coluna nula)
        A_gen = np.array(
            [
                [1.0, -2.0, 0.0, 3.0],
                [-1.5, 0.5, 0.0, 2.0],
                [2.0, -1.0, 0.0, -1.0],
            ]
        )
        C_nosso_gen = matriz_similaridade_cosseno(A_gen)
        C_sk_gen = cosine_similarity(A_gen.T)
        np.testing.assert_allclose(C_nosso_gen, C_sk_gen, rtol=1e-12, atol=1e-12)


if __name__ == "__main__":
    unittest.main()
