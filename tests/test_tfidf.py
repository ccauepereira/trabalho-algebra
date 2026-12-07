import math
import unittest

import numpy as np

from src.tfidf import (
    frequencia_documental,
    normalizar_colunas,
    pesos_idf,
    ponderar_consulta,
    ponderar_matriz,
    ranking_tfidf,
)
from src.vetores import (
    cosseno,
    escores_cosseno,
    matriz_termo_documento,
    norma,
    ranking_lexical,
    vetorizar,
    vocabulario,
)

try:
    from sklearn.feature_extraction.text import TfidfTransformer
except ImportError:  # pragma: no cover - dependência opcional de validação
    TfidfTransformer = None


class TestTfIdf(unittest.TestCase):
    def setUp(self):
        self.docs = [
            "dados dados dados",
            "rede protocolo",
            "dados tabela",
            "dados arquivo",
        ]
        self.termos = vocabulario(self.docs)
        self.A = matriz_termo_documento(self.docs, self.termos)
        self.q = vetorizar("dados rede", self.termos)
        self.pesos = pesos_idf(self.A)

    def test_frequencia_documental_vs_frequencia_total(self):
        # Vocabulário: ['arquivo', 'dados', 'protocolo', 'rede', 'tabela']
        self.assertEqual(self.termos, ["arquivo", "dados", "protocolo", "rede", "tabela"])
        df = frequencia_documental(self.A)
        freq_total = np.sum(self.A, axis=1)
        # 'dados' aparece 5 vezes no total (3 + 0 + 1 + 1), mas em apenas 3 documentos
        np.testing.assert_array_equal(df, [1, 3, 1, 1, 1])
        np.testing.assert_array_equal(freq_total, [1, 5, 1, 1, 1])
        self.assertTrue(np.all((df >= 0) & (df <= self.A.shape[1])))

    def test_pesos_idf_suavizacao_e_fronteiras(self):
        # n = 4: w_i = 1 + ln((4 + 1) / (df_i + 1))
        esperado_df1 = 1.0 + math.log(5.0 / 2.0)
        esperado_df3 = 1.0 + math.log(5.0 / 4.0)
        esperado = [esperado_df1, esperado_df3, esperado_df1, esperado_df1, esperado_df1]
        np.testing.assert_allclose(self.pesos, esperado, rtol=1e-12, atol=1e-12)
        self.assertTrue(np.all(self.pesos >= 1.0))
        # Termo mais raro ('rede', df=1) recebe peso estritamente maior que 'dados' (df=3)
        self.assertGreater(self.pesos[3], self.pesos[1])

        # Termo presente em todos os documentos (df = n) => w = 1.0
        # Termo ausente de todos os documentos (df = 0, vocabulário externo) => w = 1 + ln(n + 1)
        A_ext = np.array(
            [
                [1.0, 2.0, 3.0],  # df = 3 = n -> w = 1.0
                [0.0, 0.0, 0.0],  # df = 0     -> w = 1 + ln(4)
                [0.0, 5.0, 0.0],  # df = 1     -> w = 1 + ln(4 / 2)
            ]
        )
        np.testing.assert_array_equal(frequencia_documental(A_ext), [3, 0, 1])
        w_ext = pesos_idf(A_ext)
        np.testing.assert_allclose(
            w_ext,
            [1.0, 1.0 + math.log(4.0), 1.0 + math.log(2.0)],
            rtol=1e-12,
            atol=1e-12,
        )
        self.assertTrue(np.all(np.isfinite(w_ext)))

    def test_colecoes_e_vocabulario_vazios(self):
        # Coleção sem documentos (n = 0), com vocabulário externo de m = 2 termos
        A_sem_docs = matriz_termo_documento([], ["dados", "rede"])
        self.assertEqual(A_sem_docs.shape, (2, 0))
        np.testing.assert_array_equal(frequencia_documental(A_sem_docs), [0, 0])
        np.testing.assert_allclose(pesos_idf(A_sem_docs), [1.0, 1.0], rtol=1e-12, atol=1e-12)
        B_sem_docs = ponderar_matriz(A_sem_docs, pesos_idf(A_sem_docs))
        self.assertEqual(B_sem_docs.shape, (2, 0))
        self.assertEqual(normalizar_colunas(B_sem_docs).shape, (2, 0))
        self.assertEqual(ranking_tfidf(A_sem_docs, [1.0, 1.0]), [])

        # Vocabulário vazio (m = 0), n = 2 documentos vazios
        A_sem_termos = matriz_termo_documento(["", ""], [])
        self.assertEqual(A_sem_termos.shape, (0, 2))
        self.assertEqual(frequencia_documental(A_sem_termos).shape, (0,))
        self.assertEqual(pesos_idf(A_sem_termos).shape, (0,))
        self.assertEqual(ponderar_matriz(A_sem_termos, np.array([])).shape, (0, 2))
        self.assertEqual(normalizar_colunas(A_sem_termos).shape, (0, 2))
        self.assertEqual(ranking_tfidf(A_sem_termos, np.array([])), [])

        # Tudo vazio (0, 0)
        A_vazia = matriz_termo_documento([], [])
        self.assertEqual(A_vazia.shape, (0, 0))
        self.assertEqual(pesos_idf(A_vazia).shape, (0,))
        self.assertEqual(ranking_tfidf(A_vazia, np.array([])), [])

    def test_rejeita_frequencias_negativas_nan_inf_e_dimensoes(self):
        A_neg = np.array([[1.0, -1.0], [0.0, 2.0]])
        with self.assertRaises(ValueError):
            frequencia_documental(A_neg)
        with self.assertRaises(ValueError):
            pesos_idf(A_neg)
        with self.assertRaises(ValueError):
            ranking_tfidf(A_neg, [1.0, 0.0])

        # ranking_tfidf rejeita consultas com frequências negativas,
        # enquanto ponderar_consulta continua aceitando vetores reais genéricos em R^m
        q_neg = np.array([0.0, -1.0, 0.0, 1.0, 0.0])
        with self.assertRaises(ValueError):
            ranking_tfidf(self.A, q_neg)
        with self.assertRaises(ValueError):
            ranking_tfidf(self.A, q_neg, pesos=self.pesos)
        np.testing.assert_allclose(
            ponderar_consulta(q_neg, self.pesos), self.pesos * q_neg, rtol=1e-12, atol=1e-12
        )

        for invalido in [np.nan, np.inf, -np.inf]:
            A_inv = np.array([[invalido, 1.0], [0.0, 1.0]])
            with self.assertRaises(ValueError):
                frequencia_documental(A_inv)
            with self.assertRaises(ValueError):
                pesos_idf(A_inv)
            with self.assertRaises(ValueError):
                ponderar_matriz(A_inv, [1.0, 1.0])
            with self.assertRaises(ValueError):
                ponderar_matriz(np.ones((2, 2)), [invalido, 1.0])
            with self.assertRaises(ValueError):
                ponderar_consulta([invalido, 1.0], [1.0, 1.0])
            with self.assertRaises(ValueError):
                ponderar_consulta([1.0, 1.0], [1.0, invalido])
            with self.assertRaises(ValueError):
                normalizar_colunas(A_inv)
            with self.assertRaises(ValueError):
                ranking_tfidf(self.A, [invalido, 0.0, 0.0, 0.0, 0.0])

        # Pesos não positivos
        for pesos_invalidos in [[0.0, 1.0], [-1.0, 2.0]]:
            with self.assertRaises(ValueError):
                ponderar_matriz(np.ones((2, 2)), pesos_invalidos)
            with self.assertRaises(ValueError):
                ponderar_consulta([1.0, 1.0], pesos_invalidos)

        # Dimensões e ranks incompatíveis
        with self.assertRaises(ValueError):
            frequencia_documental([1.0, 2.0])
        with self.assertRaises(ValueError):
            ponderar_matriz([1.0, 2.0], [1.0, 1.0])
        with self.assertRaises(ValueError):
            ponderar_matriz(self.A, [1.0, 2.0])
        with self.assertRaises(ValueError):
            ponderar_matriz(self.A, np.ones((5, 1)))
        with self.assertRaises(ValueError):
            ponderar_consulta(np.ones((5, 1)), self.pesos)
        with self.assertRaises(ValueError):
            ponderar_consulta([1.0, 2.0], self.pesos)
        with self.assertRaises(ValueError):
            normalizar_colunas([1.0, 2.0])

    def test_broadcasting_equivalente_matriz_diagonal(self):
        D = np.diag(self.pesos)
        B_broadcast = ponderar_matriz(self.A, self.pesos)
        B_diagonal = D @ self.A
        np.testing.assert_allclose(B_broadcast, B_diagonal, rtol=1e-12, atol=1e-12)

        q_broadcast = ponderar_consulta(self.q, self.pesos)
        q_diagonal = D @ self.q
        np.testing.assert_allclose(q_broadcast, q_diagonal, rtol=1e-12, atol=1e-12)

    def test_linearidade_e_nao_linearidade_da_normalizacao(self):
        # Com pesos fixados, T(x) = D x é linear em R^m (inclusive vetores negativos)
        u = np.array([1.0, -2.0, 3.0, 0.5, -1.5])
        v = np.array([-0.5, 4.0, -1.0, 2.0, 3.0])
        np.testing.assert_allclose(
            ponderar_consulta(u + v, self.pesos),
            ponderar_consulta(u, self.pesos) + ponderar_consulta(v, self.pesos),
            rtol=1e-12,
            atol=1e-12,
        )
        for alpha in [-2.5, 0.0, 0.5, 3.0]:
            np.testing.assert_allclose(
                ponderar_consulta(alpha * u, self.pesos),
                alpha * ponderar_consulta(u, self.pesos),
                rtol=1e-12,
                atol=1e-12,
            )

        # Em contraste, a normalização L2 não é linear: N(2u) != 2 N(u)
        M_u = np.array([[3.0], [4.0]])
        self.assertFalse(
            np.allclose(normalizar_colunas(2.0 * M_u), 2.0 * normalizar_colunas(M_u))
        )

    def test_propriedades_matriz_diagonal_e_inversa(self):
        m = len(self.pesos)
        D = np.diag(self.pesos)
        D_inv = np.diag(1.0 / self.pesos)

        # Posto completo m e determinante estritamente positivo (núcleo trivial)
        self.assertEqual(np.linalg.matrix_rank(D), m)
        self.assertGreater(float(np.linalg.det(D)), 0.0)

        # Inversa exata: D^{-1} D = I e D^{-1} B = A
        np.testing.assert_allclose(D_inv @ D, np.eye(m), rtol=1e-12, atol=1e-12)
        B = ponderar_matriz(self.A, self.pesos)
        np.testing.assert_allclose(D_inv @ B, self.A, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(
            ponderar_matriz(B, 1.0 / self.pesos), self.A, rtol=1e-12, atol=1e-12
        )

        # Autovetores canônicos e autovalores = pesos IDF: D e_i = w_i e_i
        I_m = np.eye(m)
        for i in range(m):
            e_i = I_m[:, i]
            np.testing.assert_allclose(D @ e_i, self.pesos[i] * e_i, rtol=1e-12, atol=1e-12)

    def test_normalizar_colunas_e_preservacao_de_colunas_nulas(self):
        M = np.array(
            [
                [3.0, 0.0, -1.0, 0.0],
                [4.0, 0.0, 1.0, 5.0],
            ]
        )
        M_norm = normalizar_colunas(M)
        np.testing.assert_allclose(M_norm[:, 0], [0.6, 0.8], rtol=1e-12, atol=1e-12)
        np.testing.assert_array_equal(M_norm[:, 1], [0.0, 0.0])  # coluna nula preservada
        np.testing.assert_allclose(
            M_norm[:, 2], [-1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0)], rtol=1e-12, atol=1e-12
        )
        np.testing.assert_allclose(M_norm[:, 3], [0.0, 1.0], rtol=1e-12, atol=1e-12)

        for j in [0, 2, 3]:
            self.assertAlmostEqual(norma(M_norm[:, j]), 1.0, places=12)
        self.assertEqual(norma(M_norm[:, 1]), 0.0)

    def test_consultas_desconhecida_parcial_e_reutilizacao_pesos(self):
        # Consulta completamente desconhecida -> vetor nulo e ranking vazio
        q_oov = vetorizar("satélite quântico", self.termos)
        np.testing.assert_array_equal(ponderar_consulta(q_oov, self.pesos), np.zeros(len(self.termos)))
        self.assertEqual(ranking_tfidf(self.A, q_oov), [])

        # Consulta parcialmente conhecida ignora termos OOV e pondera apenas termos do vocabulário
        q_parcial = vetorizar("rede inexistente", self.termos)
        q_conhecida = vetorizar("rede", self.termos)
        self.assertEqual(ranking_tfidf(self.A, q_parcial, k=4), ranking_tfidf(self.A, q_conhecida, k=4))

        # Reutilização estrita dos pesos da coleção (nunca recalcular IDF incluindo q)
        r_implicito = ranking_tfidf(self.A, self.q, k=4)
        r_explicito = ranking_tfidf(self.A, self.q, k=4, pesos=self.pesos)
        self.assertEqual(r_implicito, r_explicito)

        # Se erradamente incluíssemos a consulta na coleção, o IDF mudaria
        A_com_q = np.column_stack([self.A, self.q])
        self.assertFalse(np.allclose(pesos_idf(A_com_q), self.pesos))

    def test_formula_cosseno_ponderado_via_D2(self):
        D2 = np.diag(self.pesos**2)
        B = ponderar_matriz(self.A, self.pesos)
        q_tfidf = ponderar_consulta(self.q, self.pesos)
        escores_diretos = escores_cosseno(B, q_tfidf)

        for j in range(self.A.shape[1]):
            d = self.A[:, j]
            num = float(self.q.T @ D2 @ d)
            den = math.sqrt(float(self.q.T @ D2 @ self.q)) * math.sqrt(float(d.T @ D2 @ d))
            esperado = num / den
            self.assertAlmostEqual(escores_diretos[j], esperado, places=12)
            self.assertAlmostEqual(cosseno(q_tfidf, B[:, j]), esperado, places=12)

    def test_experimento_didatico_bow_vs_tfidf_e_empates(self):
        # M1 (BoW): D1=[0,3,0,0,0] empata com D2=[0,0,1,1,0]?
        # Vamos conferir os valores exatos:
        # q = [0, 1, 0, 1, 0] (||q|| = sqrt(2))
        # D1 (dados dados dados): cos = 3 / (sqrt(2)*3) = 1/sqrt(2) ≈ 0.7071
        # D2 (rede protocolo):    cos = 1 / (sqrt(2)*sqrt(2)) = 0.5000
        # D3 (dados tabela):      cos = 1 / (sqrt(2)*sqrt(2)) = 0.5000
        # D4 (dados arquivo):     cos = 1 / (sqrt(2)*sqrt(2)) = 0.5000
        bow = ranking_lexical(self.A, self.q, k=4)
        self.assertEqual([i for i, _ in bow], [0, 1, 2, 3])

        # M2 (TF-IDF): 'rede' tem peso maior que 'dados', promovendo D2 (índice 1) ao 1º lugar!
        tfidf = ranking_tfidf(self.A, self.q, k=4)
        self.assertEqual([i for i, _ in tfidf], [1, 0, 2, 3])
        # Empate exato entre D3 (índice 2) e D4 (índice 3) preserva ordem original
        self.assertAlmostEqual(tfidf[2][1], tfidf[3][1], places=12)
        self.assertEqual([tfidf[2][0], tfidf[3][0]], [2, 3])

        # Empate total em matriz uniforme preserva ordem original
        A_empate = np.ones((2, 3))
        self.assertEqual([i for i, _ in ranking_tfidf(A_empate, [1.0, 1.0], k=3)], [0, 1, 2])

    @unittest.skipIf(TfidfTransformer is None, "scikit-learn não instalado")
    def test_validacao_cruzada_scikit_learn_sem_e_com_l2(self):
        # Scikit-learn usa documentos nas LINHAS (A.T)
        # 1) Sem normalização (norm=None)
        tf_none = TfidfTransformer(use_idf=True, smooth_idf=True, sublinear_tf=False, norm=None)
        B_sk_none = tf_none.fit_transform(self.A.T).toarray().T
        q_sk_none = tf_none.transform(self.q.reshape(1, -1)).toarray().ravel()

        np.testing.assert_allclose(self.pesos, tf_none.idf_, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(ponderar_matriz(self.A, self.pesos), B_sk_none, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(ponderar_consulta(self.q, self.pesos), q_sk_none, rtol=1e-12, atol=1e-12)

        # 2) Com normalização L2 (norm="l2"), incluindo documento nulo na matriz
        A_com_nula = np.column_stack([self.A, np.zeros(len(self.termos))])
        tf_l2 = TfidfTransformer(use_idf=True, smooth_idf=True, sublinear_tf=False, norm="l2")
        B_sk_l2 = tf_l2.fit_transform(A_com_nula.T).toarray().T
        q_sk_l2 = tf_l2.transform(self.q.reshape(1, -1)).toarray().ravel()

        w_nula = pesos_idf(A_com_nula)
        B_nosso_l2 = normalizar_colunas(ponderar_matriz(A_com_nula, w_nula))
        q_nosso_l2 = normalizar_colunas(ponderar_consulta(self.q, w_nula)[:, None]).ravel()

        np.testing.assert_allclose(w_nula, tf_l2.idf_, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(B_nosso_l2, B_sk_l2, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(q_nosso_l2, q_sk_l2, rtol=1e-12, atol=1e-12)


if __name__ == "__main__":
    unittest.main()
