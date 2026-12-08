"""Entradas e cálculos das cenas ligados às implementações P0–P8."""
from pathlib import Path
import json

import numpy as np

from src.pagerank import matriz_adjacencia_de_arestas, matriz_google, matriz_transicao, pagerank_potencia
from src.tfidf import pesos_idf, ponderar_consulta, ponderar_matriz
from src.vetores import escores_cosseno, matriz_termo_documento, vetorizar, vocabulario

DOCUMENTOS_P3 = ("dados dados dados", "rede protocolo", "dados tabela", "dados arquivo")
ARESTAS_P5 = ((0, 1), (0, 2), (1, 2), (1, 3), (2, 0), (2, 3),
             (2, 4), (3, 2), (3, 4), (3, 5), (4, 2))


def ranking_p3():
    termos = vocabulario(DOCUMENTOS_P3)
    a = matriz_termo_documento(DOCUMENTOS_P3, termos)
    q = vetorizar("dados rede", termos)
    w = pesos_idf(a)
    return escores_cosseno(a, q), escores_cosseno(ponderar_matriz(a, w), ponderar_consulta(q, w))


def pagerank_p5():
    p = matriz_transicao(matriz_adjacencia_de_arestas(6, ARESTAS_P5))
    m = matriz_google(p, alpha=0.85)
    r, historico, convergiu = pagerank_potencia(m, tol=1e-12, max_iter=500)
    if not convergiu:
        raise RuntimeError("O PageRank de referência não convergiu.")
    return p, m, r, historico


def svd_didatica():
    # Esta escolha produz dois fatores ortogonais com determinante positivo.
    a = np.array([[3.0, 1.0], [0.0, 2.0]])
    u, s, vt = np.linalg.svd(a)
    if np.linalg.det(vt) < 0:
        vt[0] *= -1
        u[:, 0] *= -1
    return a, u, s, vt


def recorte_p8():
    caminho = Path(__file__).parent / "validacao" / "recorte_p8.json"
    return json.loads(caminho.read_text(encoding="utf-8"))
