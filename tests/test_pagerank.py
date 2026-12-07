import unittest

import numpy as np

from src.pagerank import (
    matriz_adjacencia_de_arestas,
    matriz_google,
    matriz_transicao,
    pagerank_espectral,
    pagerank_potencia,
    pagerank_sistema_linear,
)


class TestPageRank(unittest.TestCase):
    def setUp(self):
        # Grafo didático de 6 páginas (inclui página 5 como dangling node — sem links de saída)
        self.arestas = [
            (0, 1), (0, 2),
            (1, 2), (1, 3),
            (2, 0), (2, 3), (2, 4),
            (3, 2), (3, 4), (3, 5),
            (4, 2),
        ]
        self.W = matriz_adjacencia_de_arestas(6, self.arestas)
        self.P = matriz_transicao(self.W)
        self.M = matriz_google(self.P, alpha=0.85)

    def test_estocasticidade_e_dangling_node(self):
        # Todas as colunas de P e M somam 1 e são não negativas
        np.testing.assert_allclose(np.sum(self.P, axis=0), np.ones(6), rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(np.sum(self.M, axis=0), np.ones(6), rtol=1e-12, atol=1e-12)
        self.assertTrue(np.all(self.P >= 0.0))
        self.assertTrue(np.all(self.M > 0.0))

        # Coluna 5 (dangling node) recebe distribuição uniforme 1/6
        np.testing.assert_allclose(self.P[:, 5], np.full(6, 1.0 / 6.0), rtol=1e-12, atol=1e-12)

    def test_concordancia_metodos_normalizacao_e_residuo(self):
        r_pot, hist, convergiu = pagerank_potencia(self.M, tol=1e-12, max_iter=500)
        r_esp = pagerank_espectral(self.M)
        r_lin = pagerank_sistema_linear(self.P, alpha=0.85)

        self.assertTrue(convergiu)
        self.assertGreater(len(hist), 2)

        for r in (r_pot, r_esp, r_lin):
            self.assertAlmostEqual(float(np.sum(r)), 1.0, places=12)
            self.assertTrue(np.all(r >= 0.0))
            # Resíduo estacionário ||M r - r||_1 ~ 0
            self.assertLess(float(np.sum(np.abs(self.M @ r - r))), 1e-10)

        np.testing.assert_allclose(r_pot, r_esp, rtol=1e-9, atol=1e-9)
        np.testing.assert_allclose(r_pot, r_lin, rtol=1e-9, atol=1e-9)

        # Página 2 (mais citada por páginas importantes) deve liderar o ranking
        self.assertEqual(int(np.argmax(r_pot)), 2)

    def test_grafo_desconectado_com_teleporte(self):
        # Duas componentes desconectadas: {0 <-> 1} e {2 <-> 3}
        W_desc = matriz_adjacencia_de_arestas(4, [(0, 1), (1, 0), (2, 3), (3, 2)])
        P_desc = matriz_transicao(W_desc)
        M_desc = matriz_google(P_desc, alpha=0.85)

        r_pot, _, conv = pagerank_potencia(M_desc, tol=1e-12)
        r_esp = pagerank_espectral(M_desc)
        r_lin = pagerank_sistema_linear(P_desc, alpha=0.85)

        self.assertTrue(conv)
        # Por simetria entre as duas componentes idênticas, todas as 4 páginas recebem 0.25
        np.testing.assert_allclose(r_pot, np.full(4, 0.25), rtol=1e-10, atol=1e-10)
        np.testing.assert_allclose(r_esp, r_pot, rtol=1e-10, atol=1e-10)
        np.testing.assert_allclose(r_lin, r_pot, rtol=1e-10, atol=1e-10)

    def test_limite_max_iter_e_personalizacao(self):
        # max_iter=1 não converge com tolerância muito estrita
        _, hist, conv = pagerank_potencia(self.M, tol=1e-15, max_iter=1)
        self.assertFalse(conv)
        self.assertEqual(len(hist), 2)

        # Vetor de personalização concentrado na página 0 aumenta a importância de 0
        v_pers = np.array([0.5, 0.1, 0.1, 0.1, 0.1, 0.1])
        M_pers = matriz_google(matriz_transicao(self.W, v=v_pers), alpha=0.85, v=v_pers)
        r_unif, _, _ = pagerank_potencia(self.M, tol=1e-12)
        r_pers, _, conv_p = pagerank_potencia(M_pers, tol=1e-12)
        self.assertTrue(conv_p)
        self.assertGreater(r_pers[0], r_unif[0])

    def test_parametros_invalidos(self):
        with self.assertRaises(ValueError):
            matriz_adjacencia_de_arestas(0, [])
        with self.assertRaises(IndexError):
            matriz_adjacencia_de_arestas(3, [(0, 3)])
        with self.assertRaises(ValueError):
            matriz_transicao([[-1.0, 0.0], [1.0, 1.0]])
        with self.assertRaises(ValueError):
            matriz_google(self.P, alpha=-0.1)
        with self.assertRaises(ValueError):
            matriz_google(self.P, alpha=1.2)
        with self.assertRaises(ValueError):
            matriz_google(self.P, alpha=0.85, v=[0.5, 0.5, 0.0, 0.0, 0.0, 0.5])
        with self.assertRaises(ValueError):
            pagerank_potencia(self.M, tol=0.0)
        with self.assertRaises(ValueError):
            pagerank_potencia(self.M, max_iter=0)
        with self.assertRaises(ValueError):
            pagerank_sistema_linear(self.P, alpha=1.0)
        with self.assertRaises(ValueError):
            matriz_transicao([[np.nan, 0.0], [1.0, 1.0]])


if __name__ == "__main__":
    unittest.main()
