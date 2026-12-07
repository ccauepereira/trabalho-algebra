"""Decomposição em Valores Singulares (SVD), aproximação de posto k e projeções."""

import numpy as np
from numpy.typing import ArrayLike

from src.vetores import _garantir_finito


def _validar_matriz_2d(A: ArrayLike, nome: str = "A") -> np.ndarray:
    """Valida matriz real bidimensional finita."""
    A_arr = np.asarray(A, dtype=float)
    if A_arr.ndim != 2:
        raise ValueError(f"A matriz {nome} deve ser bidimensional.")
    _garantir_finito(A_arr, nome)
    return A_arr


def _validar_k_inteiro(k: int, limite_superior: int, minimo: int = 0) -> int:
    """Valida parâmetro de posto/dimensão k."""
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k deve ser um inteiro.")
    if k < minimo or k > limite_superior:
        raise ValueError(f"k deve estar no intervalo [{minimo}, {limite_superior}].")
    return k


def decompor_svd(
    A: ArrayLike,
    completa: bool = False,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Calcula A = U Sigma V^T via np.linalg.svd (econômica por padrão).

    Retorna `(U, sigma, Vt)` com valores singulares ordenados em ordem
    decrescente (sigma_1 >= sigma_2 >= ... >= sigma_r >= 0), onde r = min(m, n).
    """
    A_arr = _validar_matriz_2d(A, "A")
    U, sigma, Vt = np.linalg.svd(A_arr, full_matrices=completa)
    return U, sigma, Vt


def aproximacao_posto_k(A: ArrayLike, k: int) -> np.ndarray:
    """Calcula a aproximação ótima de posto <= k: A_k = U_k Sigma_k V_k^T."""
    A_arr = _validar_matriz_2d(A, "A")
    r = min(A_arr.shape)
    _validar_k_inteiro(k, limite_superior=r, minimo=0)
    if k == 0:
        return np.zeros_like(A_arr)
    U, sigma, Vt = decompor_svd(A_arr, completa=False)
    return (U[:, :k] * sigma[:k]) @ Vt[:k, :]


def energia_espectral_acumulada(sigma: ArrayLike) -> np.ndarray:
    """Calcula R_k = (sum_{i<=k} sigma_i^2) / (sum_i sigma_i^2).

    Convenção computacional explícita para matriz nula (soma quadrática zero):
    retorna vetor de zeros de mesmo formato, evitando divisão 0/0.
    """
    s = np.asarray(sigma, dtype=float)
    if s.ndim != 1:
        raise ValueError("sigma deve ser um vetor unidimensional.")
    _garantir_finito(s, "sigma")
    if np.any(s < 0.0):
        raise ValueError("Valores singulares não podem ser negativos.")
    if s.size == 0:
        return np.array([], dtype=float)
    quadrados = s * s
    total = float(np.sum(quadrados))
    if total == 0.0:
        return np.zeros_like(s)
    return np.cumsum(quadrados) / total


def erro_frobenius_teorico(sigma: ArrayLike, k: int) -> float:
    """Calcula ||A - A_k||_F = sqrt(sum_{i>k} sigma_i^2) (Eckart-Young-Mirsky)."""
    s = np.asarray(sigma, dtype=float)
    if s.ndim != 1:
        raise ValueError("sigma deve ser um vetor unidimensional.")
    _garantir_finito(s, "sigma")
    if np.any(s < 0.0):
        raise ValueError("Valores singulares não podem ser negativos.")
    _validar_k_inteiro(k, limite_superior=s.size, minimo=0)
    cauda = s[k:]
    return float(np.sqrt(np.sum(cauda * cauda)))


def projetor_ortogonal(U_k: ArrayLike) -> np.ndarray:
    """Constrói a matriz de projeção ortogonal P_k = U_k U_k^T (m x m)."""
    U_arr = _validar_matriz_2d(U_k, "U_k")
    return U_arr @ U_arr.T


def coordenadas_reduzidas(U_k: ArrayLike, X: ArrayLike) -> np.ndarray:
    """Calcula as coordenadas no espaço reduzido: Z = U_k^T X."""
    U_arr = _validar_matriz_2d(U_k, "U_k")
    X_arr = np.asarray(X, dtype=float)
    if X_arr.ndim not in (1, 2):
        raise ValueError("X deve ser um vetor 1D ou matriz 2D.")
    _garantir_finito(X_arr, "X")
    if X_arr.shape[0] != U_arr.shape[0]:
        raise ValueError("Dimensão incompatível entre U_k e X.")
    return U_arr.T @ X_arr


def projetar_no_espaco_original(U_k: ArrayLike, X: ArrayLike) -> np.ndarray:
    """Calcula a projeção ortogonal no espaço original: P_k X = U_k (U_k^T X)."""
    U_arr = _validar_matriz_2d(U_k, "U_k")
    return U_arr @ coordenadas_reduzidas(U_arr, X)


def parametros_svd_truncada(h: int, w: int, k: int) -> int:
    """Retorna a quantidade teórica de parâmetros k(h + w + 1) dos fatores truncados."""
    for nome, val in [("h", h), ("w", w)]:
        if isinstance(val, bool) or not isinstance(val, int) or val <= 0:
            raise ValueError(f"{nome} deve ser um inteiro positivo.")
    _validar_k_inteiro(k, limite_superior=min(h, w), minimo=0)
    return k * (h + w + 1)
