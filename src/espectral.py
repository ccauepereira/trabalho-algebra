"""Análise espectral e diagonalização ortogonal para matrizes reais simétricas."""

import numpy as np
from numpy.typing import ArrayLike

from src.gram import matriz_gram_documentos
from src.vetores import _garantir_finito


def _validar_matriz_quadrada(M: ArrayLike, nome: str = "M") -> np.ndarray:
    """Valida matriz real 2D, finita e quadrada (n x n)."""
    M_arr = np.asarray(M, dtype=float)
    if M_arr.ndim != 2 or M_arr.shape[0] != M_arr.shape[1]:
        raise ValueError(f"A matriz {nome} deve ser bidimensional e quadrada.")
    _garantir_finito(M_arr, nome)
    return M_arr


def eh_simetrica(M: ArrayLike, atol: float = 1e-10) -> bool:
    """Verifica numericamente se uma matriz quadrada real satisfaz M == M^T."""
    M_arr = _validar_matriz_quadrada(M, "M")
    return bool(np.allclose(M_arr, M_arr.T, rtol=0.0, atol=atol))


def decomposicao_espectral_simetrica(
    G: ArrayLike,
    atol_simetria: float = 1e-10,
) -> tuple[np.ndarray, np.ndarray]:
    """Calcula a diagonalização ortogonal G = Q Lambda Q^T via np.linalg.eigh.

    Retorna (autovalores, Q) com autovalores ordenados em ordem decrescente
    (lambda_1 >= lambda_2 >= ... >= lambda_n) e colunas ortonormais em Q.
    """
    G_arr = _validar_matriz_quadrada(G, "G")
    if not eh_simetrica(G_arr, atol=atol_simetria):
        raise ValueError("A matriz G deve ser simétrica para diagonalização ortogonal.")
    if G_arr.shape[0] == 0:
        return np.array([], dtype=float), np.zeros((0, 0), dtype=float)

    # eigh é especializado para matrizes reais simétricas: evita partes imaginárias
    # espúrias e garante autovetores ortonormais mesmo com autovalores repetidos.
    autovalores, Q = np.linalg.eigh(G_arr)
    ordem = np.argsort(autovalores)[::-1]
    return autovalores[ordem], Q[:, ordem]


def reconstruir_espectral(autovalores: ArrayLike, Q: ArrayLike) -> np.ndarray:
    """Reconstrói G = Q diag(autovalores) Q^T."""
    lam = np.asarray(autovalores, dtype=float)
    Q_arr = _validar_matriz_quadrada(Q, "Q")
    if lam.ndim != 1 or lam.size != Q_arr.shape[0]:
        raise ValueError("autovalores deve ter tamanho igual à dimensão de Q.")
    _garantir_finito(lam, "autovalores")
    return (Q_arr * lam) @ Q_arr.T


def residuos_autovetores(
    M: ArrayLike,
    autovalores: ArrayLike,
    Q: ArrayLike,
) -> np.ndarray:
    """Calcula ||M q_i - lambda_i q_i||_2 para cada autopar (lambda_i, q_i)."""
    M_arr = _validar_matriz_quadrada(M, "M")
    Q_arr = _validar_matriz_quadrada(Q, "Q")
    lam = np.asarray(autovalores, dtype=float)
    if M_arr.shape != Q_arr.shape or lam.ndim != 1 or lam.size != M_arr.shape[0]:
        raise ValueError("Dimensões incompatíveis entre M, autovalores e Q.")
    _garantir_finito(lam, "autovalores")
    if M_arr.shape[0] == 0:
        return np.array([], dtype=float)
    diferencas = M_arr @ Q_arr - Q_arr * lam
    return np.sqrt(np.sum(diferencas * diferencas, axis=0))


def analisar_espectro_gram(A: ArrayLike) -> dict[str, np.ndarray | float]:
    """Executa a análise espectral completa da matriz de Gram G = A^T A."""
    G = matriz_gram_documentos(A)
    autovalores, Q = decomposicao_espectral_simetrica(G)
    G_rec = reconstruir_espectral(autovalores, Q)
    n = G.shape[0]
    identidade = np.eye(n, dtype=float)
    return {
        "gram": G,
        "autovalores": autovalores,
        "autovetores": Q,
        "reconstrucao": G_rec,
        "erro_reconstrucao_frobenius": float(np.linalg.norm(G - G_rec, ord="fro")),
        "erro_ortogonalidade_frobenius": float(np.linalg.norm(Q.T @ Q - identidade, ord="fro")),
        "residuos": residuos_autovetores(G, autovalores, Q),
    }
