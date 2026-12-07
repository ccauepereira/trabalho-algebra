"""Métricas padronizadas de avaliação em Recuperação da Informação (P9)."""

from collections.abc import Mapping, Sequence
import math

import numpy as np


def _validar_k(k: int) -> int:
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("k deve ser um inteiro estritamente positivo.")
    return k


def _validar_recuperados(recuperados: Sequence[str | int]) -> list[str | int]:
    vistos: set[str | int] = set()
    lista = list(recuperados)
    for item in lista:
        if item in vistos:
            raise ValueError(f"Lista de recuperados contém identificador duplicado: {item!r}.")
        vistos.add(item)
    return lista


def precision_at_k(
    recuperados: Sequence[str | int],
    relevantes: set[str | int] | Sequence[str | int],
    k: int,
) -> float:
    """Calcula Precision@K com denominador fixo K.

    Política explícita: quando o ranking contém menos de K documentos, mantém-se
    o denominador K fixo, penalizando posições não preenchidas.
    """
    k_val = _validar_k(k)
    lista = _validar_recuperados(recuperados)
    rel_set = set(relevantes)
    top = lista[:k_val]
    acertos = sum(1 for doc_id in top if doc_id in rel_set)
    return float(acertos / k_val)


def recall_at_k(
    recuperados: Sequence[str | int],
    relevantes: set[str | int] | Sequence[str | int],
    k: int,
) -> float | None:
    """Calcula Recall@K = |Recuperados_K ∩ Relevantes| / |Relevantes|.

    Política explícita: quando |Relevantes| == 0 (consulta sem documentos
    relevantes na coleção), retorna `None` para evitar divisão por zero e
    impedir distorção na média de consultas respondíveis.
    """
    k_val = _validar_k(k)
    lista = _validar_recuperados(recuperados)
    rel_set = set(relevantes)
    if not rel_set:
        return None
    top = lista[:k_val]
    acertos = sum(1 for doc_id in top if doc_id in rel_set)
    return float(acertos / len(rel_set))


def reciprocal_rank(
    recuperados: Sequence[str | int],
    relevantes: set[str | int] | Sequence[str | int],
    k: int | None = None,
) -> float:
    """Calcula 1 / rank do primeiro documento relevante (ou 0.0 se ausente).

    Quando `k` é informado, restringe a busca às `k` primeiras posições (RR@K).
    """
    lista = _validar_recuperados(recuperados)
    if k is not None:
        lista = lista[: _validar_k(k)]
    rel_set = set(relevantes)
    for pos, doc_id in enumerate(lista, start=1):
        if doc_id in rel_set:
            return float(1.0 / pos)
    return 0.0


def mrr(
    listas_recuperados: Sequence[Sequence[str | int]],
    listas_relevantes: Sequence[set[str | int] | Sequence[str | int]],
    k: int | None = None,
) -> float:
    """Calcula Mean Reciprocal Rank (ou MRR@K quando `k` é especificado).

    Consultas sem nenhum documento relevante recuperado contribuem com 0.0.
    """
    if len(listas_recuperados) != len(listas_relevantes):
        raise ValueError("listas_recuperados e listas_relevantes devem ter o mesmo tamanho.")
    if not listas_recuperados:
        raise ValueError("É necessário ao menos uma consulta para calcular MRR.")
    if k is not None:
        _validar_k(k)
    rrs = [reciprocal_rank(rec, rel, k=k) for rec, rel in zip(listas_recuperados, listas_relevantes)]
    return float(np.mean(rrs))


def dcg_at_k(
    recuperados: Sequence[str | int],
    relevancia_graduada: Mapping[str | int, int | float],
    k: int,
) -> float:
    """Calcula DCG@K = sum_{i=1..K} (2^{rel_i} - 1) / log2(i + 1)."""
    k_val = _validar_k(k)
    lista = _validar_recuperados(recuperados)
    total = 0.0
    for pos, doc_id in enumerate(lista[:k_val], start=1):
        rel = float(relevancia_graduada.get(doc_id, 0.0))
        if not math.isfinite(rel) or rel < 0.0:
            raise ValueError("Graus de relevância devem ser reais finitos não negativos.")
        if rel > 0.0:
            total += (2.0**rel - 1.0) / math.log2(pos + 1.0)
    return float(total)


def ndcg_at_k(
    recuperados: Sequence[str | int],
    relevancia_graduada: Mapping[str | int, int | float],
    k: int,
) -> float | None:
    """Calcula NDCG@K = DCG@K / IDCG@K para julgamentos graduados.

    Retorna `None` quando não há nenhum documento com relevância positiva
    (IDCG@K == 0), evitando divisão 0/0 em consultas sem resposta na coleção.
    """
    k_val = _validar_k(k)
    for rel in relevancia_graduada.values():
        rel_f = float(rel)
        if not math.isfinite(rel_f) or rel_f < 0.0:
            raise ValueError("Graus de relevância devem ser reais finitos não negativos.")

    positivos = sorted((float(v) for v in relevancia_graduada.values() if float(v) > 0.0), reverse=True)
    if not positivos:
        return None

    idcg = sum((2.0**rel - 1.0) / math.log2(pos + 1.0) for pos, rel in enumerate(positivos[:k_val], start=1))
    dcg = dcg_at_k(recuperados, relevancia_graduada, k=k_val)
    return float(dcg / idcg)


def resumo_estatistico(valores: Sequence[float]) -> dict[str, float]:
    """Calcula mediana, IQR (Q75 - Q25), média, desvio padrão, mínimo e máximo."""
    arr = np.asarray(valores, dtype=float)
    if arr.ndim != 1 or arr.size == 0:
        raise ValueError("valores deve ser uma sequência unidimensional não vazia.")
    if not np.all(np.isfinite(arr)):
        raise ValueError("valores deve conter apenas números finitos.")
    q25, mediana, q75 = np.percentile(arr, [25.0, 50.0, 75.0])
    return {
        "n": int(arr.size),
        "mediana": float(mediana),
        "iqr": float(q75 - q25),
        "media": float(np.mean(arr)),
        "desvio_padrao": float(np.std(arr, ddof=0)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }
