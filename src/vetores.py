"""Representação termo-documento e busca lexical, com documentos em colunas."""

import re
import unicodedata
from collections import Counter

import numpy as np


def tokenizar(texto: str) -> list[str]:
    """Normaliza Unicode e caixa; mantém acentos e separa palavras."""
    texto = unicodedata.normalize("NFC", texto).casefold()
    return re.findall(r"[^\W_]+", texto, flags=re.UNICODE)


def vocabulario(documentos: list[str]) -> list[str]:
    """Ordem alfabética fixa para todas as coordenadas."""
    return sorted({termo for doc in documentos for termo in tokenizar(doc)})


def vetorizar(texto: str, termos: list[str]) -> np.ndarray:
    """Frequências absolutas; termos fora do vocabulário são ignorados."""
    frequencias = Counter(tokenizar(texto))
    return np.array([frequencias[t] for t in termos], dtype=float)


def matriz_termo_documento(documentos: list[str], termos: list[str]) -> np.ndarray:
    """Matriz A com shape (n_termos, n_documentos)."""
    if not documentos:
        return np.zeros((len(termos), 0), dtype=float)
    return np.column_stack([vetorizar(doc, termos) for doc in documentos])


def produto_escalar(u: np.ndarray, v: np.ndarray) -> float:
    u, v = np.asarray(u, dtype=float), np.asarray(v, dtype=float)
    if u.ndim != 1 or v.ndim != 1 or u.shape != v.shape:
        raise ValueError("Os vetores devem ter a mesma dimensão.")
    return float(np.sum(u * v))


def norma(u: np.ndarray) -> float:
    u = np.asarray(u, dtype=float)
    return float(np.sqrt(produto_escalar(u, u)))


def cosseno(u: np.ndarray, v: np.ndarray) -> float:
    """Convenção computacional: escore zero se alguma norma for zero."""
    numerador = produto_escalar(u, v)
    denominador = norma(u) * norma(v)
    if denominador == 0:
        return 0.0
    return float(np.clip(numerador / denominador, -1, 1))


def escores_cosseno(A: np.ndarray, q: np.ndarray) -> np.ndarray:
    """Calcula simultaneamente os cossenos entre q e as colunas de A."""
    A, q = np.asarray(A, dtype=float), np.asarray(q, dtype=float)
    if A.ndim != 2 or q.ndim != 1 or A.shape[0] != q.size:
        raise ValueError("Dimensões incompatíveis entre A e q.")
    produtos = A.T @ q
    denominadores = np.sqrt(np.sum(A * A, axis=0)) * norma(q)
    escores = np.divide(produtos, denominadores, out=np.zeros_like(produtos),
                       where=denominadores != 0)
    return np.clip(escores, -1, 1)


def ranking_lexical(A: np.ndarray, q: np.ndarray, k: int = 3) -> list[tuple[int, float]]:
    """Retorna até k pares (índice, escore positivo), com empates estáveis."""
    if k < 0:
        raise ValueError("k deve ser não negativo.")
    escores = escores_cosseno(A, q)
    ordem = np.argsort(-escores, kind="stable")
    return [(int(i), float(escores[i])) for i in ordem if escores[i] > 0][:k]
