"""Ponderação TF-IDF como transformação linear diagonal, com documentos em colunas."""

import numpy as np
from numpy.typing import ArrayLike

from src.vetores import _garantir_finito, ranking_lexical


def _validar_matriz_frequencias(A: ArrayLike) -> np.ndarray:
    """Valida matriz termo-documento 2D, finita e com entradas não negativas."""
    A_arr = np.asarray(A, dtype=float)
    if A_arr.ndim != 2:
        raise ValueError("A matriz de frequências A deve ser bidimensional.")
    _garantir_finito(A_arr, "A")
    if np.any(A_arr < 0.0):
        raise ValueError("A matriz de frequências A não pode conter valores negativos.")
    return A_arr


def _validar_pesos_positivos(pesos: ArrayLike) -> np.ndarray:
    """Valida vetor 1D de pesos finitos e estritamente positivos."""
    pesos_arr = np.asarray(pesos, dtype=float)
    if pesos_arr.ndim != 1:
        raise ValueError("O vetor de pesos IDF deve ser unidimensional.")
    _garantir_finito(pesos_arr, "pesos")
    if np.any(pesos_arr <= 0.0):
        raise ValueError("Os pesos IDF devem ser estritamente positivos.")
    return pesos_arr


def frequencia_documental(A: ArrayLike) -> np.ndarray:
    """Calcula df_i = sum_j 1[A_ij > 0] para cada termo (linha) da matriz A."""
    A_arr = _validar_matriz_frequencias(A)
    return np.sum(A_arr > 0.0, axis=1, dtype=int)


def pesos_idf(A: ArrayLike) -> np.ndarray:
    """Calcula w_i = 1 + ln((n + 1) / (df_i + 1)) a partir da coleção A.

    Política explícita para coleções sem documentos (n = 0): df_i = 0 para
    todos os termos e a fórmula suavizada resulta em w_i = 1.0.
    """
    A_arr = _validar_matriz_frequencias(A)
    df = np.sum(A_arr > 0.0, axis=1, dtype=float)
    n = float(A_arr.shape[1])
    return 1.0 + np.log((n + 1.0) / (df + 1.0))


def ponderar_matriz(A: ArrayLike, pesos: ArrayLike) -> np.ndarray:
    """Aplica B = D_IDF A via broadcasting sem materializar a matriz m x m."""
    A_arr = np.asarray(A, dtype=float)
    if A_arr.ndim != 2:
        raise ValueError("A matriz A deve ser bidimensional.")
    _garantir_finito(A_arr, "A")
    pesos_arr = _validar_pesos_positivos(pesos)
    if A_arr.shape[0] != pesos_arr.size:
        raise ValueError("O número de linhas de A deve coincidir com o tamanho de pesos.")
    return pesos_arr[:, None] * A_arr


def ponderar_consulta(q: ArrayLike, pesos: ArrayLike) -> np.ndarray:
    """Aplica a transformação linear genérica T(q) = D_IDF q em R^m.

    Aceita vetores reais finitos genéricos (inclusive com coordenadas negativas).
    """
    q_arr = np.asarray(q, dtype=float)
    if q_arr.ndim != 1:
        raise ValueError("O vetor de consulta q deve ser unidimensional.")
    _garantir_finito(q_arr, "q")
    pesos_arr = _validar_pesos_positivos(pesos)
    if q_arr.shape != pesos_arr.shape:
        raise ValueError("q e pesos devem ter a mesma dimensão.")
    return pesos_arr * q_arr


def normalizar_colunas(M: ArrayLike) -> np.ndarray:
    """Normaliza cada coluna de M pela norma L2 (euclidiana).

    Convenção computacional explícita: colunas nulas (norma zero) são
    preservadas como colunas nulas, evitando divisão por zero.
    """
    M_arr = np.asarray(M, dtype=float)
    if M_arr.ndim != 2:
        raise ValueError("A matriz M deve ser bidimensional.")
    _garantir_finito(M_arr, "M")
    normas = np.sqrt(np.sum(M_arr * M_arr, axis=0))
    return np.divide(
        M_arr,
        normas[None, :],
        out=np.zeros_like(M_arr),
        where=normas[None, :] != 0.0,
    )


def ranking_tfidf(
    A: ArrayLike,
    q: ArrayLike,
    k: int = 3,
    pesos: ArrayLike | None = None,
) -> list[tuple[int, float]]:
    """Ranqueia documentos por cosseno após ponderação TF-IDF.

    Requer consulta baseada em frequências não negativas (q >= 0) e matriz A >= 0.
    Quando `pesos` não é fornecido, os pesos IDF são calculados exclusivamente
    a partir da coleção A (nunca incluindo a consulta q).
    """
    A_arr = _validar_matriz_frequencias(A)
    q_arr = np.asarray(q, dtype=float)
    if q_arr.ndim != 1:
        raise ValueError("O vetor de consulta q deve ser unidimensional.")
    _garantir_finito(q_arr, "q")
    if np.any(q_arr < 0.0):
        raise ValueError("O vetor de consulta q não pode conter frequências negativas.")
    pesos_arr = pesos_idf(A_arr) if pesos is None else _validar_pesos_positivos(pesos)
    B = ponderar_matriz(A_arr, pesos_arr)
    q_ponderado = ponderar_consulta(q_arr, pesos_arr)
    return ranking_lexical(B, q_ponderado, k=k)
