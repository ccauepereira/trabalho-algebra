"""Conferência independente dos exemplos exibidos, executável sem o modelo P8."""
import ast
from collections import Counter
import json
from pathlib import Path
import sys

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from animacoes.cenas.man01_bag_of_words import PALAVRAS, VOCABULARIO
from animacoes.dados_cientificos import ARESTAS_P5, pagerank_p5, ranking_p3, recorte_p8, svd_didatica
from src.vetores import cosseno, vetorizar


def conferir_vetores():
    q, d = np.array([1, 0, 1]), np.asarray([Counter(PALAVRAS)[t] for t in VOCABULARIO])
    np.testing.assert_array_equal(d, [2, 0, 3])
    np.testing.assert_array_equal(d, vetorizar(" ".join(PALAVRAS), VOCABULARIO))
    assert len(PALAVRAS) == 5 and q @ d == 5 and q @ (2*d) == 10
    np.testing.assert_allclose(d / np.linalg.norm(d), (2*d) / np.linalg.norm(2*d))
    np.testing.assert_allclose(cosseno(q, d), 5 / np.sqrt(26))
    np.testing.assert_allclose([np.cos(t) for t in (0, np.pi/2, np.pi)], [1, 0, -1], atol=1e-12)
    print(f"MAN-01–03: d={d}, escores 5/10, cosseno {cosseno(q, d):.10f}")


def conferir_tfidf():
    bow, tfidf = ranking_p3()
    w_dados = 1 + np.log(5/4)
    w_rede = 1 + np.log(5/2)
    norma = np.hypot(w_dados, w_rede)
    np.testing.assert_allclose(bow, [1/np.sqrt(2), .5, .5, .5], atol=1e-12)
    np.testing.assert_allclose(tfidf, [w_dados/norma, w_rede/(np.sqrt(2)*norma),
                                      (w_dados/norma)**2, (w_dados/norma)**2], atol=1e-12)
    vetores = np.array([[1, 1], [3, 1], [1, 4]])
    antes = [cosseno(vetores[0], v) for v in vetores[1:]]
    depois = vetores * [1, 2.5]
    depois = [cosseno(depois[0], v) for v in depois[1:]]
    assert antes[0] > antes[1] and depois[0] < depois[1]
    print("MAN-04: cossenos P3", bow, tfidf, "e ângulos ilustrativos",
          np.rad2deg(np.arccos(antes)), np.rad2deg(np.arccos(depois)))


def conferir_pagerank():
    notebook = json.loads((RAIZ / "notebooks/04_autovetores_pagerank.ipynb").read_text(encoding="utf-8"))
    celula = next("".join(c["source"]) for c in notebook["cells"] if "arestas = [" in "".join(c["source"]))
    atribuicao = next(no for no in ast.parse(celula).body
                      if isinstance(no, ast.Assign) and any(isinstance(alvo, ast.Name) and alvo.id == "arestas"
                                                           for alvo in no.targets))
    assert tuple(ast.literal_eval(atribuicao.value)) == ARESTAS_P5
    p_ref = np.zeros((6, 6))
    for j in range(6):
        saidas = [i for fonte, i in ARESTAS_P5 if fonte == j]
        p_ref[saidas, j] = 1/len(saidas) if saidas else 0
        if not saidas:
            p_ref[:, j] = 1/6
    m_ref = .85*p_ref + .15/6
    p, m, r, hist = pagerank_p5()
    np.testing.assert_allclose(p, p_ref)
    np.testing.assert_allclose(m, m_ref)
    np.testing.assert_allclose(m.sum(axis=0), np.ones(6))
    np.testing.assert_allclose(hist[0], np.full(6, 1/6))
    np.testing.assert_allclose(np.asarray(hist[:-1]) @ m.T, hist[1:], atol=1e-12)
    np.testing.assert_allclose(m @ r, r, atol=1e-12)
    np.testing.assert_allclose(r, np.linalg.solve(np.eye(6)-.85*p_ref, np.full(6, .15/6)))
    print(f"MAN-05: {len(hist)-1} passos, r={r}, resíduo L1={np.abs(m @ r-r).sum():.3g}")


def conferir_svd():
    a, u, s, vt = svd_didatica()
    assert np.linalg.det(u) > 0 and np.linalg.det(vt) > 0
    np.testing.assert_allclose(u.T @ u, np.eye(2), atol=1e-12)
    np.testing.assert_allclose(vt @ vt.T, np.eye(2), atol=1e-12)
    np.testing.assert_allclose(s, np.sqrt([7+np.sqrt(13), 7-np.sqrt(13)]), atol=1e-12)
    np.testing.assert_allclose((u*s) @ vt, a, atol=1e-12)
    a1 = s[0]*np.outer(u[:, 0], vt[0])
    assert np.linalg.matrix_rank(a1) == 1
    np.testing.assert_allclose(np.linalg.norm(a-a1, ord="fro"), s[1], atol=1e-12)
    uk = np.eye(3)[:, :2]
    projetor = uk @ uk.T
    np.testing.assert_allclose(projetor, np.diag([1, 1, 0]))
    np.testing.assert_allclose(projetor.T, projetor)
    np.testing.assert_allclose(projetor @ projetor, projetor)
    np.testing.assert_allclose(uk.T @ (np.eye(3) - projetor), np.zeros((2, 3)))
    print(f"MAN-06: valores singulares {s}, erro de posto 1 {s[1]:.8f}")


def conferir_rag():
    p8 = recorte_p8()
    assert p8["dimensoes"] == [384, 48] and p8["top_k"] == 3 and p8["limiar"] == .45
    for chave, consulta in p8["consultas"].items():
        assert len(consulta["escores"]) == 48
        assert all(-1 <= s <= 1 for s in consulta["escores"])
        top = [item["escore"] for item in consulta["top"]]
        np.testing.assert_allclose(top, sorted(consulta["escores"], reverse=True)[:3], atol=1e-12)
        assert consulta["evidencia"] == (max(top) >= p8["limiar"])
        print(f"MAN-07 {chave}: top={top}, evidência={consulta['evidencia']}")
    assert p8["consultas"]["Q1"]["top"][2]["escore"] < .45
    assert p8["consultas"]["Q1"]["evidencia"] and not p8["consultas"]["Q4"]["evidencia"]


if __name__ == "__main__":
    conferir_vetores()
    conferir_tfidf()
    conferir_pagerank()
    conferir_svd()
    conferir_rag()
