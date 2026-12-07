"""Testes unitários para métricas de Recuperação da Informação (src/metricas.py)."""

import math
import unittest

from src.metricas import (
    dcg_at_k,
    mrr,
    ndcg_at_k,
    precision_at_k,
    recall_at_k,
    reciprocal_rank,
    resumo_estatistico,
)


class TestMetricas(unittest.TestCase):
    """Conferência manual e casos de fronteira de P@K, R@K, MRR@K e NDCG@K."""

    def test_precision_at_k_manual_e_ranking_curto(self):
        relevantes = {"D1", "D3"}
        self.assertAlmostEqual(precision_at_k(["D1", "D2", "D3"], relevantes, k=3), 2 / 3, places=12)
        self.assertAlmostEqual(precision_at_k(["D1", "D2", "D3"], relevantes, k=1), 1.0, places=12)
        # Ranking com menos de K itens usa denominador K fixo (penalização explícita)
        self.assertAlmostEqual(precision_at_k(["D1"], relevantes, k=5), 1 / 5, places=12)
        self.assertAlmostEqual(precision_at_k([], relevantes, k=3), 0.0, places=12)

    def test_recall_at_k_manual_e_sem_relevantes(self):
        relevantes = {"D1", "D3", "D5"}
        self.assertAlmostEqual(recall_at_k(["D1", "D2", "D3"], relevantes, k=3), 2 / 3, places=12)
        self.assertAlmostEqual(recall_at_k(["D1", "D2", "D3"], relevantes, k=1), 1 / 3, places=12)
        # Consulta sem documentos relevantes -> None (evita 0/0)
        self.assertIsNone(recall_at_k(["D1", "D2"], set(), k=3))

    def test_reciprocal_rank_e_mrr(self):
        self.assertAlmostEqual(reciprocal_rank(["D2", "D1", "D3"], {"D1"}, k=3), 0.5, places=12)
        self.assertAlmostEqual(reciprocal_rank(["D2", "D1", "D3"], {"D1"}, k=1), 0.0, places=12)
        self.assertAlmostEqual(reciprocal_rank(["D2", "D3"], {"D1"}), 0.0, places=12)

        valor_mrr = mrr(
            [["D1", "D2"], ["D2", "D3", "D1"], ["D4", "D5"]],
            [{"D1"}, {"D1"}, {"D1"}],
            k=3,
        )
        self.assertAlmostEqual(valor_mrr, (1.0 + 1 / 3 + 0.0) / 3.0, places=12)

    def test_dcg_e_ndcg_graduados(self):
        rel = {"D1": 2, "D2": 1, "D3": 0}
        # Ranking ideal: [D1, D2] -> NDCG@2 == 1.0
        self.assertAlmostEqual(ndcg_at_k(["D1", "D2"], rel, k=2), 1.0, places=12)

        # Ranking invertido: [D2, D1]
        dcg_inv = (2**1 - 1) / math.log2(2) + (2**2 - 1) / math.log2(3)
        idcg = (2**2 - 1) / math.log2(2) + (2**1 - 1) / math.log2(3)
        self.assertAlmostEqual(dcg_at_k(["D2", "D1"], rel, k=2), dcg_inv, places=12)
        self.assertAlmostEqual(ndcg_at_k(["D2", "D1"], rel, k=2), dcg_inv / idcg, places=12)

        # Sem relevantes positivos -> None
        self.assertIsNone(ndcg_at_k(["D1", "D2"], {"D1": 0, "D2": 0}, k=2))

    def test_validacoes_erros_e_resumo_estatistico(self):
        with self.assertRaises(ValueError):
            precision_at_k(["D1"], {"D1"}, k=0)
        with self.assertRaises(ValueError):
            precision_at_k(["D1"], {"D1"}, k=-2)
        with self.assertRaises(ValueError):
            precision_at_k(["D1", "D1"], {"D1"}, k=2)
        with self.assertRaises(ValueError):
            mrr([], [])
        with self.assertRaises(ValueError):
            mrr([["D1"]], [{"D1"}, {"D2"}])
        with self.assertRaises(ValueError):
            ndcg_at_k(["D1"], {"D1": -1}, k=1)

        est = resumo_estatistico([1.0, 2.0, 3.0, 4.0, 5.0])
        self.assertEqual(est["n"], 5)
        self.assertAlmostEqual(est["mediana"], 3.0, places=12)
        self.assertAlmostEqual(est["iqr"], 2.0, places=12)
        self.assertAlmostEqual(est["media"], 3.0, places=12)

        with self.assertRaises(ValueError):
            resumo_estatistico([])
        with self.assertRaises(ValueError):
            resumo_estatistico([1.0, float("nan")])


if __name__ == "__main__":
    unittest.main()
