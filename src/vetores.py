"""Representação termo-documento e busca lexical, com documentos em colunas."""

from collections import Counter
from collections.abc import Sequence
import re
import unicodedata

import numpy as np
from numpy.typing import ArrayLike


def tokenizar(texto: str) -> list[str]:
    """Normaliza Unicode (NFC) e caixa; mantém acentos e separa palavras."""
    texto = unicodedata.normalize("NFC", unicodedata.normalize("NFC", texto).casefold())
    return re.findall(r"[^\W_]+", texto, flags=re.UNICODE)


def vocabulario(documentos: Sequence[str]) -> list[str]:
    """Ordem lexicográfica determinística (Unicode) para todas as coordenadas."""
    return sorted({termo for doc in documentos for termo in tokenizar(doc)})


def vetorizar(texto: str, termos: Sequence[str]) -> np.ndarray:
    """Frequências absolutas; termos fora do vocabulário são ignorados."""
    frequencias = Counter(tokenizar(texto))
    return np.array([frequencias[t] for t in termos], dtype=float)


def matriz_termo_documento(documentos: Sequence[str], termos: Sequence[str]) -> np.ndarray:
    """Matriz A com shape (n_termos, n_documentos)."""
    if not documentos:
        return np.zeros((len(termos), 0), dtype=float)
    return np.column_stack([vetorizar(doc, termos) for doc in documentos])


def _garantir_finito(arr: np.ndarray, nome: str) -> None:
    """Rejeita entradas com NaN ou Inf para manter entradas em R^m finito."""
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"{nome} deve conter apenas valores finitos (sem NaN ou Inf).")


def produto_escalar(u: ArrayLike, v: ArrayLike) -> float:
    """Calcula u^T v para vetores unidimensionais de mesma dimensão."""
    u_arr, v_arr = np.asarray(u, dtype=float), np.asarray(v, dtype=float)
    if u_arr.ndim != 1 or v_arr.ndim != 1:
        raise ValueError("Os argumentos devem ser vetores unidimensionais.")
    if u_arr.shape != v_arr.shape:
        raise ValueError("Os vetores devem ter a mesma dimensão.")
    _garantir_finito(u_arr, "u")
    _garantir_finito(v_arr, "v")
    return float(np.sum(u_arr * v_arr))


def norma(u: ArrayLike) -> float:
    """Calcula a norma euclidiana ||u||_2 = sqrt(u^T u)."""
    u_arr = np.asarray(u, dtype=float)
    return float(np.sqrt(produto_escalar(u_arr, u_arr)))


def cosseno(u: ArrayLike, v: ArrayLike) -> float:
    """Similaridade do cosseno.

    Matematicamente definida apenas para vetores não nulos; por convenção
    computacional explícita, retorna 0.0 quando alguma norma é zero.
    """
    numerador = produto_escalar(u, v)
    denominador = norma(u) * norma(v)
    if denominador == 0.0:
        return 0.0
    return float(np.clip(numerador / denominador, -1.0, 1.0))


def escores_cosseno(A: ArrayLike, q: ArrayLike) -> np.ndarray:
    """Calcula simultaneamente os cossenos entre q e as colunas de A."""
    A_arr, q_arr = np.asarray(A, dtype=float), np.asarray(q, dtype=float)
    if A_arr.ndim != 2 or q_arr.ndim != 1 or A_arr.shape[0] != q_arr.size:
        raise ValueError("Dimensões incompatíveis entre A e q.")
    _garantir_finito(A_arr, "A")
    _garantir_finito(q_arr, "q")
    produtos = A_arr.T @ q_arr
    denominadores = np.sqrt(np.sum(A_arr * A_arr, axis=0)) * norma(q_arr)
    escores = np.divide(
        produtos,
        denominadores,
        out=np.zeros_like(produtos),
        where=denominadores != 0.0,
    )
    return np.clip(escores, -1.0, 1.0)


def ranking_lexical(A: ArrayLike, q: ArrayLike, k: int = 3) -> list[tuple[int, float]]:
    """Retorna até k pares (índice, escore positivo), com empates estáveis."""
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k deve ser um inteiro.")
    if k < 0:
        raise ValueError("k deve ser não negativo.")
    escores = escores_cosseno(A, q)
    ordem = np.argsort(-escores, kind="stable")
    return [(int(i), float(escores[i])) for i in ordem if escores[i] > 0.0][:k]
