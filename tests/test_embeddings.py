"""Testes unitários (simulados) e de integração (modelo real) para P7 (embeddings)."""

from pathlib import Path
import tempfile
import unittest

import numpy as np

from src.embeddings import (
    MODELO_PADRAO,
    buscar_semantica,
    codificar_com_cache,
    criar_codificador_fastembed,
    escores_embeddings,
    hash_corpus,
    normalizar_embeddings,
    projetar_pca_2d,
    ranking_semantico,
)
from src.multimodal import escores_multimodais, ranking_multimodal

RAIZ_REPO = Path(__file__).resolve().parent.parent
CACHE_MODELOS = RAIZ_REPO / ".cache_embeddings" / "models"


def _modelo_real_disponivel() -> bool:
    slug = "models--Qdrant--paraphrase-multilingual-MiniLM-L12-v2-onnx-Q"
    return (CACHE_MODELOS / slug / "refs" / "main").is_file()


class TestEmbeddingsUnitarios(unittest.TestCase):
    """Testes unitários determinísticos (sem dependência de rede ou pesos neurais)."""

    def test_busca_vetorial_normalizacao_e_cosseno(self):
        # D em R^(3x4): colunas com escalas distintas e uma coluna nula
        D = np.array(
            [
                [3.0, -2.0, 0.0, 0.0],
                [4.0, 0.0, 0.0, 5.0],
                [0.0, 0.0, 0.0, 0.0],
            ],
            dtype=float,
        )
        D_hat = normalizar_embeddings(D)
        # Colunas não nulas têm norma 1; coluna nula (índice 2) permanece nula
        np.testing.assert_allclose(np.linalg.norm(D_hat[:, 0]), 1.0, atol=1e-12)
        np.testing.assert_allclose(np.linalg.norm(D_hat[:, 1]), 1.0, atol=1e-12)
        np.testing.assert_allclose(D_hat[:, 2], np.zeros(3), atol=1e-12)

        q = np.array([6.0, 8.0, 0.0], dtype=float)
        escores = escores_embeddings(D, q)
        # col 0 paralela (+1.0), col 1 ângulo > 90 (-0.6), col 2 nula (0.0), col 3 (0.8)
        np.testing.assert_allclose(escores, [1.0, -0.6, 0.0, 0.8], atol=1e-12)

    def test_politica_ranking_negativos_empates_e_limiar(self):
        D = np.array(
            [
                [1.0, 1.0, -1.0, -2.0],
                [0.0, 0.0, 0.0, 0.0],
            ],
            dtype=float,
        )
        q = np.array([1.0, 0.0], dtype=float)

        # Sem limiar: retorna inclusive escores negativos até top_k, preservando empates
        rank_todos = ranking_semantico(D, q, top_k=4, limiar=None)
        self.assertEqual([i for i, _ in rank_todos], [0, 1, 2, 3])
        np.testing.assert_allclose([s for _, s in rank_todos], [1.0, 1.0, -1.0, -1.0], atol=1e-12)

        # Com limiar=0.0: exclui escores <= 0
        rank_pos = ranking_semantico(D, q, top_k=4, limiar=0.0)
        self.assertEqual([i for i, _ in rank_pos], [0, 1])

        # Consulta nula ou top_k=0 -> lista vazia
        self.assertEqual(ranking_semantico(D, np.zeros(2), top_k=3), [])
        self.assertEqual(ranking_semantico(D, q, top_k=0), [])

    def test_buscar_semantica_consulta_vazia_e_valida(self):
        D = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=float)
        chamadas = []

        def cod_simulado(textos):
            chamadas.append(list(textos))
            return np.array([[0.2], [0.9]], dtype=float)

        self.assertEqual(buscar_semantica("", D, cod_simulado, top_k=2), [])
        self.assertEqual(buscar_semantica("   \t\n ", D, cod_simulado, top_k=2), [])
        self.assertEqual(len(chamadas), 0)

        res = buscar_semantica("consulta valida", D, cod_simulado, top_k=2)
        self.assertEqual([i for i, _ in res], [1, 0])
        self.assertEqual(len(chamadas), 1)

        with self.assertRaises(TypeError):
            buscar_semantica(123, D, cod_simulado)  # type: ignore[arg-type]

    def test_validacoes_erros_e_nao_finitos(self):
        D = np.eye(3)
        q = np.array([1.0, 0.0, 0.0])

        with self.assertRaises(ValueError):
            escores_embeddings(D, np.array([1.0, 0.0]))
        with self.assertRaises(ValueError):
            escores_embeddings(np.array([[np.nan], [1.0]]), np.array([1.0, 1.0]))
        with self.assertRaises(ValueError):
            escores_embeddings(D, np.array([np.inf, 0.0, 0.0]))
        with self.assertRaises(TypeError):
            ranking_semantico(D, q, top_k=True)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            ranking_semantico(D, q, top_k=-1)
        with self.assertRaises(ValueError):
            ranking_semantico(D, q, limiar=float("nan"))

        # Coleção vazia (0 documentos)
        self.assertEqual(escores_embeddings(np.zeros((3, 0)), q).size, 0)
        self.assertEqual(ranking_semantico(np.zeros((3, 0)), q, top_k=3), [])

    def test_cache_reprodutivel_hit_e_miss(self):
        textos = ["vetor ortogonal", "produto escalar"]
        meta = {"modelo": "simulado-v1", "revisao": "rev-1", "normalizacao_recomendada": "L2"}
        contagem = {"n": 0}

        def cod_simulado(txts):
            contagem["n"] += 1
            return np.array([[1.0, 0.0], [0.0, 1.0], [0.5, -0.5]], dtype=float)

        with tempfile.TemporaryDirectory() as tmp:
            D1, info1 = codificar_com_cache(textos, cod_simulado, meta, cache_dir=tmp)
            self.assertFalse(info1["cache_hit"])
            self.assertEqual(contagem["n"], 1)

            D2, info2 = codificar_com_cache(textos, cod_simulado, meta, cache_dir=tmp)
            self.assertTrue(info2["cache_hit"])
            self.assertEqual(contagem["n"], 1)
            np.testing.assert_allclose(D1, D2, atol=1e-12)
            self.assertEqual(info1["hash_corpus"], hash_corpus(textos, meta))

            # Alterar revisão invalida o hash (cache miss)
            meta_v2 = dict(meta, revisao="rev-2")
            self.assertNotEqual(hash_corpus(textos, meta), hash_corpus(textos, meta_v2))

    def test_pca_2d_apenas_visualizacao(self):
        # 4 vetores em R^5 variando apenas nas 2 primeiras coordenadas
        D = np.array(
            [
                [1.0, -1.0, 2.0, -2.0],
                [0.5, -0.5, -1.0, 1.0],
                [0.0, 0.0, 0.0, 0.0],
                [0.0, 0.0, 0.0, 0.0],
                [0.0, 0.0, 0.0, 0.0],
            ],
            dtype=float,
        )
        coords, var_exp = projetar_pca_2d(D)
        self.assertEqual(coords.shape, (2, 4))
        self.assertEqual(var_exp.shape, (2,))
        np.testing.assert_allclose(np.sum(var_exp), 1.0, atol=1e-12)

        with self.assertRaises(ValueError):
            projetar_pca_2d(np.ones((3, 1)))

    def test_multimodal_espaco_compartilhado_simulado(self):
        # 3 imagens em R^4 compartilhado com consulta textual
        E_img = np.array(
            [
                [0.9, 0.1, -0.5],
                [0.1, 0.9, 0.0],
                [0.0, 0.0, 0.8],
                [0.0, 0.0, 0.0],
            ],
            dtype=float,
        )
        q_txt = np.array([0.85, 0.15, 0.0, 0.0], dtype=float)
        escores = escores_multimodais(E_img, q_txt)
        rank = ranking_multimodal(E_img, q_txt, top_k=3)
        self.assertEqual(escores.shape, (3,))
        self.assertEqual(rank[0][0], 0)
        self.assertEqual(rank[1][0], 1)
        self.assertLess(rank[2][1], 0.0)


@unittest.skipUnless(
    _modelo_real_disponivel(),
    "Modelo ONNX local paraphrase-multilingual-MiniLM-L12-v2 não encontrado no cache.",
)
class TestEmbeddingsIntegracaoReal(unittest.TestCase):
    """Testes de integração executados com o modelo neural real em CPU."""

    @classmethod
    def setUpClass(cls):
        codificador, meta = criar_codificador_fastembed(
            modelo=MODELO_PADRAO,
            cache_dir=CACHE_MODELOS,
            apenas_local=True,
        )
        cls.codificador = staticmethod(codificador)
        cls.meta = meta

    def test_modelo_real_dimensao_e_parafrase_portugues(self):
        docs = [
            "O carro econômico consome pouca gasolina na estrada.",
            "Matrizes simétricas possuem autovalores reais e autovetores ortogonais.",
            "Receita de bolo de cenoura com cobertura de chocolate.",
        ]
        D = self.codificador(docs)
        self.assertEqual(D.shape, (384, 3))
        self.assertEqual(self.meta["dimensao"], 384)
        self.assertTrue(bool(self.meta.get("revisao")))

        # Consulta por paráfrase sem sobreposição lexical direta com doc 0
        rank = buscar_semantica("veículo com baixo gasto de combustível na rodovia", D, self.codificador, top_k=3)
        self.assertEqual(rank[0][0], 0)
        self.assertGreater(rank[0][1], rank[1][1])


if __name__ == "__main__":
    unittest.main()
