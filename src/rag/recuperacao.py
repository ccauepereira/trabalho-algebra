"""Indexação vetorial e recuperação de trechos para o sistema RAG."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from src.embeddings import codificar_com_cache, escores_embeddings, normalizar_embeddings, ranking_semantico
from src.rag.chunking import Trecho
from src.vetores import norma


@dataclass(frozen=True)
class IndiceRAG:
    """Índice vetorial imutável contendo trechos, embeddings e metadados."""

    trechos: tuple[Trecho, ...]
    D: np.ndarray
    D_hat: np.ndarray
    dimensao: int
    metadados_modelo: dict[str, object]
    info_cache: dict[str, object]


@dataclass(frozen=True)
class ResultadoRecuperacao:
    """Diagnóstico completo da etapa de recuperação vetorial no RAG."""

    pergunta: str
    dimensao: int
    q: np.ndarray
    escores_todos: np.ndarray
    resultados: tuple[tuple[Trecho, float], ...]
    evidencia_suficiente: bool
    limiar_minimo: float


def indexar_trechos(
    trechos: Sequence[Trecho],
    codificador: Callable[[Sequence[str]], np.ndarray],
    metadados_modelo: dict[str, object],
    cache_dir: Path | str | None = None,
) -> IndiceRAG:
    """Constrói índice vetorial denso D = [d_1 ... d_n] e D_hat para os trechos."""
    lista_trechos = tuple(trechos)
    if not lista_trechos:
        dim = int(metadados_modelo.get("dimensao", 0))
        vazia = np.zeros((dim, 0), dtype=float)
        return IndiceRAG(
            trechos=(),
            D=vazia,
            D_hat=vazia.copy(),
            dimensao=dim,
            metadados_modelo=dict(metadados_modelo),
            info_cache={"n_textos": 0, "cache_hit": False, "hash_corpus": "vazio"},
        )

    textos = [f"{t.titulo} — {t.secao}: {t.texto}" for t in lista_trechos]
    D, info_cache = codificar_com_cache(
        textos,
        codificador=codificador,
        metadados_modelo=metadados_modelo,
        cache_dir=cache_dir,
    )
    D_hat = normalizar_embeddings(D)
    return IndiceRAG(
        trechos=lista_trechos,
        D=D,
        D_hat=D_hat,
        dimensao=int(D.shape[0]),
        metadados_modelo=dict(metadados_modelo),
        info_cache=info_cache,
    )


def recuperar_trechos(
    pergunta: str,
    indice: IndiceRAG,
    codificador: Callable[[Sequence[str]], np.ndarray],
    top_k: int = 3,
    limiar_minimo: float = 0.25,
) -> ResultadoRecuperacao:
    """Executa q = E(p), s = D_hat^T q_hat e seleção não linear Top-K.

    Nota matemática: a multiplicação matricial s = D_hat^T q_hat é linear em
    q_hat, mas a normalização L2, a seleção Top-K e o corte por `limiar_minimo`
    não são transformações lineares.
    """
    if not isinstance(pergunta, str):
        raise TypeError("A pergunta deve ser uma string.")
    if isinstance(top_k, bool) or not isinstance(top_k, int) or top_k < 0:
        raise ValueError("top_k deve ser um inteiro não negativo.")
    if isinstance(limiar_minimo, bool) or not isinstance(limiar_minimo, (int, float)) or not np.isfinite(limiar_minimo):
        raise ValueError("limiar_minimo deve ser um número real finito.")

    n = len(indice.trechos)
    if not pergunta.strip() or n == 0 or top_k == 0:
        return ResultadoRecuperacao(
            pergunta=pergunta,
            dimensao=indice.dimensao,
            q=np.zeros(indice.dimensao, dtype=float),
            escores_todos=np.zeros(n, dtype=float),
            resultados=(),
            evidencia_suficiente=False,
            limiar_minimo=float(limiar_minimo),
        )

    Q = np.asarray(codificador([pergunta]), dtype=float)
    if Q.ndim != 2 or Q.shape[1] != 1 or Q.shape[0] != indice.dimensao:
        raise ValueError("O codificador retornou vetor de consulta com dimensão incompatível.")
    q = Q[:, 0]
    if norma(q) == 0.0:
        return ResultadoRecuperacao(
            pergunta=pergunta,
            dimensao=indice.dimensao,
            q=q,
            escores_todos=np.zeros(n, dtype=float),
            resultados=(),
            evidencia_suficiente=False,
            limiar_minimo=float(limiar_minimo),
        )

    escores = escores_embeddings(indice.D, q)
    ranking = ranking_semantico(indice.D, q, top_k=top_k, limiar=None)
    pares = tuple((indice.trechos[i], float(score)) for i, score in ranking)
    melhor = pares[0][1] if pares else -1.0
    evidencia = melhor >= float(limiar_minimo)

    return ResultadoRecuperacao(
        pergunta=pergunta,
        dimensao=indice.dimensao,
        q=q,
        escores_todos=escores,
        resultados=pares,
        evidencia_suficiente=evidencia,
        limiar_minimo=float(limiar_minimo),
    )
