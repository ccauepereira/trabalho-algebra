"""Implementação didática do PageRank clássico via Álgebra Linear."""

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike

from src.vetores import _garantir_finito


def _validar_distribuicao(v: ArrayLike, n: int, nome: str = "v") -> np.ndarray:
    """Valida vetor de probabilidades 1D finito, não negativo e de soma 1."""
    v_arr = np.asarray(v, dtype=float)
    if v_arr.ndim != 1 or v_arr.size != n:
        raise ValueError(f"{nome} deve ser um vetor unidimensional de tamanho {n}.")
    _garantir_finito(v_arr, nome)
    if np.any(v_arr < 0.0):
        raise ValueError(f"{nome} não pode conter probabilidades negativas.")
    soma = float(np.sum(v_arr))
    if not np.isclose(soma, 1.0, rtol=0.0, atol=1e-9):
        raise ValueError(f"{nome} deve somar 1.0 (soma atual: {soma:.6f}).")
    return v_arr / soma


def _validar_estocastica_colunas(M: ArrayLike, nome: str = "M") -> np.ndarray:
    """Valida matriz quadrada não negativa cujas colunas somam 1."""
    M_arr = np.asarray(M, dtype=float)
    if M_arr.ndim != 2 or M_arr.shape[0] != M_arr.shape[1] or M_arr.shape[0] == 0:
        raise ValueError(f"{nome} deve ser uma matriz quadrada não vazia (n x n).")
    _garantir_finito(M_arr, nome)
    if np.any(M_arr < -1e-12):
        raise ValueError(f"{nome} não pode conter entradas negativas.")
    somas = np.sum(M_arr, axis=0)
    if not np.allclose(somas, np.ones(M_arr.shape[0]), rtol=0.0, atol=1e-8):
        raise ValueError(f"Todas as colunas de {nome} devem somar 1.0.")
    return M_arr


def matriz_adjacencia_de_arestas(
    n_paginas: int,
    arestas: Sequence[tuple[int, int]],
) -> np.ndarray:
    """Constrói matriz W (n x n) onde W[i, j] = 1 indica link da página j para i.

    Cada tupla em `arestas` segue o formato `(origem, destino)`.
    """
    if isinstance(n_paginas, bool) or not isinstance(n_paginas, int) or n_paginas <= 0:
        raise ValueError("n_paginas deve ser um inteiro positivo.")
    W = np.zeros((n_paginas, n_paginas), dtype=float)
    for origem, destino in arestas:
        if not (0 <= origem < n_paginas and 0 <= destino < n_paginas):
            raise IndexError(f"Aresta ({origem}, {destino}) fora do intervalo [0, {n_paginas - 1}].")
        W[destino, origem] = 1.0
    return W


def matriz_transicao(W: ArrayLike, v: ArrayLike | None = None) -> np.ndarray:
    """Constrói matriz de transição P estocástica por colunas a partir de W.

    Convenção: P[i, j] é a probabilidade de transição da página j para i.
    Dangling nodes (colunas de soma zero) são substituídos por `v` (uniforme por padrão).
    """
    W_arr = np.asarray(W, dtype=float)
    if W_arr.ndim != 2 or W_arr.shape[0] != W_arr.shape[1] or W_arr.shape[0] == 0:
        raise ValueError("A matriz de adjacência W deve ser quadrada e não vazia.")
    _garantir_finito(W_arr, "W")
    if np.any(W_arr < 0.0):
        raise ValueError("A matriz de adjacência W não pode conter entradas negativas.")

    n = W_arr.shape[0]
    v_arr = np.full(n, 1.0 / n, dtype=float) if v is None else _validar_distribuicao(v, n, "v")
    graus_saida = np.sum(W_arr, axis=0)

    P = np.zeros_like(W_arr)
    for j in range(n):
        if graus_saida[j] > 0.0:
            P[:, j] = W_arr[:, j] / graus_saida[j]
        else:
            P[:, j] = v_arr
    return P


def matriz_google(
    P: ArrayLike,
    alpha: float = 0.85,
    v: ArrayLike | None = None,
) -> np.ndarray:
    """Constrói a matriz Google M = alpha * P + (1 - alpha) * v @ 1^T."""
    P_arr = _validar_estocastica_colunas(P, "P")
    if isinstance(alpha, bool) or not isinstance(alpha, (int, float)) or not np.isfinite(alpha):
        raise ValueError("alpha deve ser um número real finito.")
    if not (0.0 <= float(alpha) <= 1.0):
        raise ValueError("alpha deve estar no intervalo [0, 1].")

    n = P_arr.shape[0]
    v_arr = np.full(n, 1.0 / n, dtype=float) if v is None else _validar_distribuicao(v, n, "v")
    teleporte = np.outer(v_arr, np.ones(n, dtype=float))
    return float(alpha) * P_arr + (1.0 - float(alpha)) * teleporte


def pagerank_potencia(
    M: ArrayLike,
    tol: float = 1e-10,
    max_iter: int = 1000,
    r0: ArrayLike | None = None,
) -> tuple[np.ndarray, list[np.ndarray], bool]:
    """Calcula o vetor estacionário Mr = r pelo método da iteração de potência.

    Retorna `(r, historico, convergiu)`, onde `historico` contém r^(0), ..., r^(k).
    """
    M_arr = _validar_estocastica_colunas(M, "M")
    if isinstance(tol, bool) or not isinstance(tol, (int, float)) or not np.isfinite(tol) or tol <= 0.0:
        raise ValueError("tol deve ser um número real positivo finito.")
    if isinstance(max_iter, bool) or not isinstance(max_iter, int) or max_iter <= 0:
        raise ValueError("max_iter deve ser um inteiro positivo.")

    n = M_arr.shape[0]
    r = np.full(n, 1.0 / n, dtype=float) if r0 is None else _validar_distribuicao(r0, n, "r0")
    historico = [r.copy()]
    convergiu = False

    for _ in range(max_iter):
        r_prox = M_arr @ r
        soma = float(np.sum(r_prox))
        if soma > 0.0:
            r_prox = r_prox / soma
        historico.append(r_prox.copy())
        if float(np.sum(np.abs(r_prox - r))) < tol:
            r = r_prox
            convergiu = True
            break
        r = r_prox

    return r, historico, convergiu


def pagerank_espectral(M: ArrayLike) -> np.ndarray:
    """Calcula o vetor PageRank identificando o autovetor associado a lambda = 1."""
    M_arr = _validar_estocastica_colunas(M, "M")
    autovalores, autovetores = np.linalg.eig(M_arr)
    idx = int(np.argmin(np.abs(autovalores - 1.0)))
    vec = autovetores[:, idx]
    if float(np.max(np.abs(vec.imag))) > 1e-8:
        raise ValueError("Autovetor associado a lambda = 1 não é real.")
    r = vec.real.copy()
    if float(np.sum(r)) < 0.0:
        r = -r
    # Zera eventuais resíduos negativos da ordem de 1e-16 por arredondamento
    if float(np.min(r)) < -1e-10:
        raise ValueError("Autovetor dominante não preservou sinal uniforme (verifique alpha < 1).")
    r = np.maximum(r, 0.0)
    return r / float(np.sum(r))


def pagerank_sistema_linear(
    P: ArrayLike,
    alpha: float = 0.85,
    v: ArrayLike | None = None,
) -> np.ndarray:
    """Resolve (I - alpha P) r = (1 - alpha) v para 0 <= alpha < 1."""
    P_arr = _validar_estocastica_colunas(P, "P")
    if isinstance(alpha, bool) or not isinstance(alpha, (int, float)) or not np.isfinite(alpha):
        raise ValueError("alpha deve ser um número real finito.")
    if not (0.0 <= float(alpha) < 1.0):
        raise ValueError("Para solução por sistema linear, alpha deve estar em [0, 1).")

    n = P_arr.shape[0]
    v_arr = np.full(n, 1.0 / n, dtype=float) if v is None else _validar_distribuicao(v, n, "v")
    sistema = np.eye(n, dtype=float) - float(alpha) * P_arr
    lado_direito = (1.0 - float(alpha)) * v_arr
    r = np.linalg.solve(sistema, lado_direito)
    return r / float(np.sum(r))
