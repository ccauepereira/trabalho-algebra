"""Indexação Semântica Latente (LSI) baseada em TF-IDF e SVD truncada."""

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike

from src.svd import coordenadas_reduzidas, decompor_svd, energia_espectral_acumulada
from src.tfidf import pesos_idf, ponderar_consulta, ponderar_matriz
from src.vetores import escores_cosseno, matriz_termo_documento, norma, vetorizar, vocabulario


def construir_indice_lsi(documentos: Sequence[str], k: int) -> dict[str, object]:
    """Constrói índice LSI a partir da coleção, fixando vocabulário, IDF e U_k.

    Usa a convenção Z = U_k^T B = Sigma_k V_k^T (documentos nas colunas).
    """
    if not documentos:
        raise ValueError("A coleção de documentos não pode estar vazia para construir LSI.")
    termos = vocabulario(documentos)
    if not termos:
        raise ValueError("O vocabulário extraído está vazio; não é possível construir LSI.")

    A = matriz_termo_documento(documentos, termos)
    w = pesos_idf(A)
    B = ponderar_matriz(A, w)
    U, sigma, Vt = decompor_svd(B, completa=False)

    r = sigma.size
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k deve ser um inteiro.")
    if k < 1 or k > r:
        raise ValueError(f"k deve estar no intervalo [1, {r}].")

    U_k = U[:, :k]
    sigma_k = sigma[:k]
    Vt_k = Vt[:k, :]
    Z = coordenadas_reduzidas(U_k, B)  # equivalente a sigma_k[:, None] * Vt_k

    return {
        "termos": termos,
        "pesos_idf": w,
        "A": A,
        "B": B,
        "k": k,
        "U_k": U_k,
        "sigma": sigma,
        "sigma_k": sigma_k,
        "Vt_k": Vt_k,
        "Z": Z,
        "energia_preservada": float(energia_espectral_acumulada(sigma)[k - 1]),
    }


def projetar_consulta_lsi(consulta: str, indice: dict[str, object]) -> np.ndarray:
    """Projeta uma consulta no mesmo subespaço reduzido da coleção: z_q = U_k^T (D_IDF q)."""
    termos = indice["termos"]
    w = indice["pesos_idf"]
    U_k = indice["U_k"]
    q = vetorizar(consulta, termos)
    q_tfidf = ponderar_consulta(q, w)
    return coordenadas_reduzidas(U_k, q_tfidf)


def escores_lsi(consulta: str, indice: dict[str, object]) -> np.ndarray:
    """Calcula a similaridade do cosseno entre z_q e todas as colunas de Z."""
    z_q = projetar_consulta_lsi(consulta, indice)
    Z = indice["Z"]
    return escores_cosseno(Z, z_q)


def ranking_lsi(
    consulta: str,
    indice: dict[str, object],
    top_k: int = 3,
    apenas_positivos: bool = True,
) -> list[tuple[int, float]]:
    """Retorna até `top_k` pares (índice, escore) no espaço latente LSI.

    Consultas totalmente fora do vocabulário produzem z_q = 0 e lista vazia [].
    Empates exatos preservam a ordem original dos documentos (`kind="stable"`).
    """
    if isinstance(top_k, bool) or not isinstance(top_k, int):
        raise TypeError("top_k deve ser um inteiro.")
    if top_k < 0:
        raise ValueError("top_k deve ser não negativo.")

    z_q = projetar_consulta_lsi(consulta, indice)
    if norma(z_q) == 0.0 or top_k == 0:
        return []

    Z = indice["Z"]
    escores = escores_cosseno(Z, z_q)
    ordem = np.argsort(-escores, kind="stable")
    if apenas_positivos:
        # Limiar 1e-12 evita promover resíduos numéricos (~1e-16) de vetores ortogonais
        return [(int(i), float(escores[i])) for i in ordem if escores[i] > 1e-12][:top_k]
    return [(int(i), float(escores[i])) for i in ordem][:top_k]
