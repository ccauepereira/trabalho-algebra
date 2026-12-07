import math
import unittest

import numpy as np

from src.vetores import (
    cosseno,
    escores_cosseno,
    matriz_termo_documento,
    norma,
    produto_escalar,
    ranking_lexical,
    tokenizar,
    vetorizar,
    vocabulario,
)


class TestVetores(unittest.TestCase):
    def setUp(self):
        self.docs = [
            "matemática matemática matemática computação computação",
            "matemática computação computação",
            "futebol futebol futebol futebol",
        ]
        self.termos = vocabulario(self.docs)
        self.A = matriz_termo_documento(self.docs, self.termos)
        self.q = vetorizar("matemática computação", self.termos)

    def test_tokenizacao_e_unicode(self):
        self.assertEqual(tokenizar("MATEMÁTICA, computação!"), ["matemática", "computação"])
        # Equivalência entre Unicode NFD (e + acento combinante) e NFC (é)
        self.assertEqual(tokenizar("matema\u0301tica"), ["matemática"])
        self.assertEqual(tokenizar("termo-documento_2026"), ["termo", "documento", "2026"])
        self.assertEqual(tokenizar("   !!! --- "), [])

    def test_matriz_e_vocabulario(self):
        self.assertEqual(self.termos, ["computação", "futebol", "matemática"])
        self.assertEqual(self.A.shape, (3, 3))
        np.testing.assert_array_equal(self.A, [[2, 2, 0], [0, 0, 4], [3, 1, 0]])

    def test_termos_desconhecidos(self):
        q_oov = vetorizar("automóvel foguete", self.termos)
        np.testing.assert_array_equal(q_oov, [0.0, 0.0, 0.0])
        self.assertEqual(ranking_lexical(self.A, q_oov), [])

        # Consulta mista ignora apenas termos fora do vocabulário
        q_mista = vetorizar("matemática automóvel", self.termos)
        np.testing.assert_array_equal(q_mista, [0.0, 0.0, 1.0])

    def test_produto_norma(self):
        self.assertAlmostEqual(produto_escalar([3, 4], [1, 2]), 11.0, places=12)
        self.assertAlmostEqual(norma([3, 4]), 5.0, places=12)
        self.assertAlmostEqual(norma([-3, 4]), 5.0, places=12)

    def test_cosseno_geometrico_e_normalizacao(self):
        self.assertAlmostEqual(cosseno([1, 0], [2, 0]), 1.0, places=12)
        self.assertAlmostEqual(cosseno([1, 0], [0, 1]), 0.0, places=12)
        self.assertAlmostEqual(cosseno([1, 0], [-1, 0]), -1.0, places=12)

        # Relação com vetores unitários (normalização): sim(u, v) = (u/||u||)^T (v/||v||)
        u = np.array([2.0, -3.0, 6.0])
        v = np.array([-1.0, 4.0, 2.0])
        u_hat = u / norma(u)
        v_hat = v / norma(v)
        self.assertAlmostEqual(norma(u_hat), 1.0, places=12)
        self.assertAlmostEqual(norma(v_hat), 1.0, places=12)
        self.assertAlmostEqual(cosseno(u, v), produto_escalar(u_hat, v_hat), places=12)

        # Clipping contra imprecisão de ponto flutuante acima de 1 ou abaixo de -1
        self.assertLessEqual(cosseno([1, 1, 1], [1, 1, 1]), 1.0)
        self.assertGreaterEqual(cosseno([1, 1, 1], [-1, -1, -1]), -1.0)

    def test_invariancia_escala_e_simetria_cosseno(self):
        u = np.array([1.5, -2.5, 4.0])
        v = np.array([-3.0, 1.0, 2.0])
        base = cosseno(u, v)

        # Simetria: sim(u, v) == sim(v, u) e u^T v == v^T u
        self.assertTrue(math.isclose(cosseno(u, v), cosseno(v, u), rel_tol=1e-12, abs_tol=1e-12))
        self.assertTrue(
            math.isclose(produto_escalar(u, v), produto_escalar(v, u), rel_tol=1e-12, abs_tol=1e-12)
        )

        # Invariância sob multiplicação por escalares positivos
        for alpha, beta in [(2.0, 1.0), (0.25, 7.5), (100.0, 0.01)]:
            self.assertTrue(
                math.isclose(cosseno(alpha * u, beta * v), base, rel_tol=1e-12, abs_tol=1e-12)
            )

        # Inversão de sinal sob escalar negativo
        self.assertTrue(
            math.isclose(cosseno(-3.0 * u, v), -base, rel_tol=1e-12, abs_tol=1e-12)
        )

    def test_ortogonalidade(self):
        pares_ortogonais = [
            ([1, 0], [0, 1]),
            ([1, 1], [1, -1]),
            ([1, 2, -1], [2, -1, 0]),
            ([1, -2, 3, -4], [4, 2, 0, 0]),
        ]
        for u, v in pares_ortogonais:
            self.assertAlmostEqual(produto_escalar(u, v), 0.0, places=12)
            self.assertAlmostEqual(cosseno(u, v), 0.0, places=12)

    def test_valores_negativos_genericos(self):
        u = np.array([-2.0, 3.0, -1.0])
        v = np.array([4.0, -1.0, 2.0])
        self.assertAlmostEqual(produto_escalar(u, v), -13.0, places=12)
        esperado_cos = -13.0 / (math.sqrt(14.0) * math.sqrt(21.0))
        self.assertAlmostEqual(cosseno(u, v), esperado_cos, places=12)

        # Matriz com colunas que geram escores positivo, nulo e negativo
        A_gen = np.array([[1.0, 0.0, -1.0], [0.0, 1.0, 0.0]])
        q_gen = np.array([1.0, 0.0])
        np.testing.assert_allclose(
            escores_cosseno(A_gen, q_gen), [1.0, 0.0, -1.0], rtol=1e-12, atol=1e-12
        )
        # ranking_lexical retorna apenas escores estritamente positivos
        self.assertEqual(ranking_lexical(A_gen, q_gen, k=3), [(0, 1.0)])

    def test_vetores_nulos(self):
        self.assertEqual(norma([0, 0, 0]), 0.0)
        self.assertEqual(cosseno([0, 0], [1, 0]), 0.0)
        self.assertEqual(cosseno([1, 0], [0, 0]), 0.0)
        self.assertEqual(cosseno([0, 0], [0, 0]), 0.0)

        # Coluna nula em A não causa divisão por zero
        A_com_nula = np.array([[1.0, 0.0, 2.0], [0.0, 0.0, 0.0]])
        np.testing.assert_allclose(
            escores_cosseno(A_com_nula, [1.0, 0.0]), [1.0, 0.0, 1.0], rtol=1e-12, atol=1e-12
        )
        # Consulta nula retorna vetor de zeros e ranking vazio
        np.testing.assert_array_equal(escores_cosseno(self.A, np.zeros(3)), [0.0, 0.0, 0.0])
        self.assertEqual(ranking_lexical(self.A, vetorizar("desconhecido", self.termos)), [])

    def test_escores(self):
        esperado = [5 / np.sqrt(26), 3 / np.sqrt(10), 0.0]
        np.testing.assert_allclose(escores_cosseno(self.A, self.q), esperado, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(
            escores_cosseno(self.A, self.q),
            [cosseno(self.q, d) for d in self.A.T],
            rtol=1e-12,
            atol=1e-12,
        )

    def test_ranking_e_parametro_k(self):
        self.assertEqual([i for i, _ in ranking_lexical(self.A, self.q)], [0, 1])
        self.assertEqual([i for i, _ in ranking_lexical(self.A, self.q, k=1)], [0])
        self.assertEqual([i for i, _ in ranking_lexical(self.A, self.q, k=10)], [0, 1])
        self.assertEqual(ranking_lexical(self.A, self.q, k=0), [])
        with self.assertRaises(ValueError):
            ranking_lexical(self.A, self.q, k=-1)
        with self.assertRaises(TypeError):
            ranking_lexical(self.A, self.q, k=1.5)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            ranking_lexical(self.A, self.q, k=True)

    def test_empates(self):
        # Empate total preserva ordem original
        self.assertEqual([i for i, _ in ranking_lexical(np.ones((2, 3)), np.ones(2))], [0, 1, 2])
        # Corte k em empate preserva os primeiros índices
        self.assertEqual([i for i, _ in ranking_lexical(np.ones((2, 4)), np.ones(2), k=2)], [0, 1])
        # Empate parcial entre índices 0 e 2, com índice 1 vencendo
        A_parcial = np.array([[1.0, 2.0, 1.0], [1.0, 0.0, 1.0]])
        q_parcial = np.array([1.0, 0.0])
        self.assertEqual([i for i, _ in ranking_lexical(A_parcial, q_parcial, k=3)], [1, 0, 2])

    def test_dimensoes_incompativeis(self):
        with self.assertRaises(ValueError):
            produto_escalar([1], [1, 2])
        with self.assertRaises(ValueError):
            produto_escalar([[1, 2]], [[1, 2]])
        with self.assertRaises(ValueError):
            produto_escalar(1, 2)
        with self.assertRaises(ValueError):
            norma([[1, 2]])
        with self.assertRaises(ValueError):
            cosseno([0, 0], [1, 2, 3])
        with self.assertRaises(ValueError):
            escores_cosseno(self.A, np.ones(2))
        with self.assertRaises(ValueError):
            escores_cosseno(np.ones(3), np.ones(3))
        with self.assertRaises(ValueError):
            escores_cosseno(self.A, np.ones((3, 1)))
        with self.assertRaises(ValueError):
            ranking_lexical(self.A, np.ones(2), k=0)

    def test_rejeita_nan_e_inf(self):
        for invalido in [np.nan, np.inf, -np.inf]:
            with self.assertRaises(ValueError):
                produto_escalar([invalido, 1.0], [1.0, 2.0])
            with self.assertRaises(ValueError):
                produto_escalar([1.0, 2.0], [1.0, invalido])
            with self.assertRaises(ValueError):
                norma([invalido, 1.0])
            with self.assertRaises(ValueError):
                cosseno([invalido, 1.0], [1.0, 0.0])
            with self.assertRaises(ValueError):
                escores_cosseno(np.array([[invalido, 1.0], [0.0, 1.0]]), [1.0, 0.0])
            with self.assertRaises(ValueError):
                escores_cosseno(self.A, [invalido, 0.0, 1.0])
            with self.assertRaises(ValueError):
                ranking_lexical(self.A, [invalido, 0.0, 1.0])

    def test_escalamento_positivo_produto_escalar(self):
        # q^T(alpha d) = alpha (q^T d): efeito depende de alpha e do sinal de q^T d
        q = np.array([1.0, 0.0, 1.0])
        d_pos = np.array([2.0, 0.0, 3.0])
        d_neg = np.array([-2.0, 0.0, -3.0])
        d_ort = np.array([0.0, 4.0, 0.0])
        for alpha in [0.5, 2.0]:
            self.assertAlmostEqual(
                produto_escalar(q, alpha * d_pos), alpha * produto_escalar(q, d_pos), places=12
            )
            self.assertAlmostEqual(
                produto_escalar(q, alpha * d_neg), alpha * produto_escalar(q, d_neg), places=12
            )
            self.assertAlmostEqual(produto_escalar(q, alpha * d_ort), 0.0, places=12)
        self.assertLess(produto_escalar(q, 0.5 * d_pos), produto_escalar(q, d_pos))
        self.assertLess(produto_escalar(q, 2.0 * d_neg), produto_escalar(q, d_neg))

    def test_colecoes_e_vocabulario_vazios(self):
        self.assertEqual(vocabulario([]), [])
        self.assertEqual(vocabulario(["", "!!!"]), [])

        A_sem_docs = matriz_termo_documento([], ["a"])
        self.assertEqual(A_sem_docs.shape, (1, 0))
        self.assertEqual(escores_cosseno(A_sem_docs, np.ones(1)).shape, (0,))
        self.assertEqual(ranking_lexical(A_sem_docs, np.ones(1)), [])

        A_tudo_vazio = matriz_termo_documento([], [])
        self.assertEqual(A_tudo_vazio.shape, (0, 0))
        self.assertEqual(ranking_lexical(A_tudo_vazio, np.array([])), [])

        A_sem_termos = matriz_termo_documento(["", ""], [])
        self.assertEqual(A_sem_termos.shape, (0, 2))
        np.testing.assert_array_equal(escores_cosseno(A_sem_termos, np.array([])), [0.0, 0.0])
        self.assertEqual(ranking_lexical(A_sem_termos, np.array([])), [])

    def test_validacao_contra_numpy(self):
        rng = np.random.default_rng(42)
        A_rand = rng.normal(size=(8, 5))
        q_rand = rng.normal(size=8)

        # Produto escalar e norma contra np.dot e np.linalg.norm
        for j in range(A_rand.shape[1]):
            d_j = A_rand[:, j]
            self.assertTrue(
                math.isclose(
                    produto_escalar(q_rand, d_j),
                    float(np.dot(q_rand, d_j)),
                    rel_tol=1e-12,
                    abs_tol=1e-12,
                )
            )
            self.assertTrue(
                math.isclose(
                    norma(d_j),
                    float(np.linalg.norm(d_j)),
                    rel_tol=1e-12,
                    abs_tol=1e-12,
                )
            )

        # Escores de cosseno contra expressão direta com np.linalg.norm
        normas_colunas = np.linalg.norm(A_rand, axis=0)
        esperado_np = (A_rand.T @ q_rand) / (normas_colunas * np.linalg.norm(q_rand))
        np.testing.assert_allclose(
            escores_cosseno(A_rand, q_rand), esperado_np, rtol=1e-12, atol=1e-12
        )


if __name__ == "__main__":
    unittest.main()
