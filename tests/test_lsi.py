import unittest

import numpy as np

from src.lsi import construir_indice_lsi, escores_lsi, projetar_consulta_lsi, ranking_lsi
from src.vetores import ranking_lexical, vetorizar


class TestLSI(unittest.TestCase):
    def setUp(self):
        # Coleção com coocorrência / sinonímia controlada em português:
        # 'carro' e 'automóvel' coocorrem com 'motor' e 'estrada';
        # 'rede' e 'protocolo' coocorrem com 'pacote' e 'roteador'.
        self.docs = [
            "carro motor estrada combustível",
            "automóvel motor estrada viagem",
            "carro automóvel oficina motor",
            "rede protocolo pacote roteador",
            "protocolo internet pacote latência",
            "rede roteador latência conexão",
        ]
        self.indice = construir_indice_lsi(self.docs, k=2)

    def test_equivalencia_UkT_B_e_Sigma_k_VkT(self):
        Z = self.indice["Z"]
        sigma_k = self.indice["sigma_k"]
        Vt_k = self.indice["Vt_k"]
        Z_alt = sigma_k[:, None] * Vt_k
        self.assertEqual(Z.shape, (2, len(self.docs)))
        np.testing.assert_allclose(Z, Z_alt, rtol=1e-12, atol=1e-12)

    def test_recuperacao_relacao_latente_e_oov(self):
        # Consulta 'automóvel' não aparece literalmente em D0 ('carro motor estrada combustível'),
        # mas D0 compartilha contexto latente ('motor', 'estrada') com D1 e D2!
        bow_rk = ranking_lexical(
            self.indice["A"], vetorizar("automóvel", self.indice["termos"]), k=6
        )
        bow_ids = [i for i, _ in bow_rk]
        self.assertNotIn(0, bow_ids)  # BoW não encontra D0

        lsi_rk = ranking_lsi("automóvel", self.indice, top_k=3)
        lsi_ids = [i for i, _ in lsi_rk]
        # No espaço latente k=2, todos os 3 documentos automotivos (0, 1, 2) ficam no topo!
        self.assertEqual(set(lsi_ids), {0, 1, 2})

        # Consulta totalmente fora do vocabulário -> z_q nulo e lista vazia []
        z_oov = projetar_consulta_lsi("astronomia galáxia", self.indice)
        np.testing.assert_array_equal(z_oov, np.zeros(2))
        self.assertEqual(ranking_lsi("astronomia galáxia", self.indice, top_k=3), [])
        np.testing.assert_array_equal(escores_lsi("astronomia galáxia", self.indice), np.zeros(6))

    def test_k_maximo_equivale_a_tfidf_cosseno(self):
        # Quando k = posto máximo (min(m, n)), U_k preserva integralmente o espaço coluna de B
        # Logo apenas os 4 docs que contêm 'carro' ou 'rede' (0, 2, 3, 5) têm escore positivo
        r_max = min(self.indice["B"].shape)
        ind_full = construir_indice_lsi(self.docs, k=r_max)
        rk_full = ranking_lsi("carro rede", ind_full, top_k=6)
        self.assertEqual(len(rk_full), 4)
        self.assertEqual(set(i for i, _ in rk_full), {0, 2, 3, 5})
        self.assertEqual(ranking_lsi("carro", ind_full, top_k=0), [])

    def test_validacoes_erros(self):
        with self.assertRaises(ValueError):
            construir_indice_lsi([], k=1)
        with self.assertRaises(ValueError):
            construir_indice_lsi(["", "!!!"], k=1)
        with self.assertRaises(ValueError):
            construir_indice_lsi(self.docs, k=0)
        with self.assertRaises(ValueError):
            construir_indice_lsi(self.docs, k=100)
        with self.assertRaises(TypeError):
            construir_indice_lsi(self.docs, k=True)
        with self.assertRaises(ValueError):
            ranking_lsi("carro", self.indice, top_k=-1)
        with self.assertRaises(TypeError):
            ranking_lsi("carro", self.indice, top_k=1.5)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
