"""Matrizes de Gram e similaridade entre documentos, com documentos em colunas."""

import numpy as np
from numpy.typing import ArrayLike

from src.tfidf import normalizar_colunas
from src.vetores import _garantir_finito


def _validar_matriz_real(A: ArrayLike, nome: str = "A") -> np.ndarray:
    """Valida matriz real bidimensional finita (aceita coordenadas negativas)."""
    A_arr = np.asarray(A, dtype=float)
    if A_arr.ndim != 2:
        raise ValueError(f"A matriz {nome} deve ser bidimensional.")
    _garantir_finito(A_arr, nome)
    return A_arr


def matriz_gram_documentos(A: ArrayLike) -> np.ndarray:
    """Calcula a matriz de Gram dos documentos G = A^T A (shape n x n).

    Para A de dimensão (m, n) com documentos nas colunas, G_ij = d_i^T d_j.
    """
    A_arr = _validar_matriz_real(A, "A")
    return A_arr.T @ A_arr


def matriz_gram_caracteristicas(A: ArrayLike) -> np.ndarray:
    """Calcula a matriz de Gram das características/termos A A^T (shape m x m).

    Para A de dimensão (m, n) com termos nas linhas, (A A^T)_ij mede o produto
    interno entre os perfis das características i e j ao longo dos n documentos.
    """
    A_arr = _validar_matriz_real(A, "A")
    return A_arr @ A_arr.T


def matriz_similaridade_cosseno(A: ArrayLike) -> np.ndarray:
    """Calcula C = A_hat^T A_hat (shape n x n) via normalização L2 das colunas.

    Para colunas não nulas, C_ij = sim(d_i, d_j). Por convenção computacional
    herdada de `normalizar_colunas`, colunas nulas são preservadas como nulas
    (logo produzem linha, coluna e diagonal iguais a 0.0). Não aplica clipping
    para preservar integralmente as propriedades algébricas da matriz de Gram.
    """
    A_arr = _validar_matriz_real(A, "A")
    A_hat = normalizar_colunas(A_arr)
    return matriz_gram_documentos(A_hat)


def documentos_semelhantes(
    C: ArrayLike,
    indice: int,
    k: int = 3,
    apenas_positivos: bool = True,
) -> list[tuple[int, float]]:
    """Retorna até k pares (índice, escore) mais semelhantes a `indice`.

    Exclui sempre o próprio item (`j != indice`) e preserva a ordem original
    dos índices em empates exatos (`kind="stable"`).
    """
    C_arr = _validar_matriz_real(C, "C")
    if C_arr.shape[0] != C_arr.shape[1]:
        raise ValueError("A matriz de similaridade C deve ser quadrada (n x n).")
    if isinstance(indice, bool) or not isinstance(indice, int):
        raise TypeError("indice deve ser um inteiro.")
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k deve ser um inteiro.")
    if k < 0:
        raise ValueError("k deve ser não negativo.")

    n = C_arr.shape[0]
    if indice < 0 or indice >= n:
        raise IndexError(f"indice {indice} fora do intervalo válido [0, {n - 1}].")
    if k == 0:
        return []

    escores = C_arr[indice]
    ordem = np.argsort(-escores, kind="stable")
    resultado: list[tuple[int, float]] = []
    for j in ordem:
        j_int = int(j)
        if j_int == indice:
            continue
        valor = float(escores[j_int])
        if apenas_positivos and valor <= 0.0:
            continue
        resultado.append((j_int, valor))
        if len(resultado) == k:
            break
    return resultado
