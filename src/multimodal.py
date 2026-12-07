"""Recuperação multimodal (texto -> imagem) em espaço vetorial compartilhado."""

from collections.abc import Callable, Sequence
from pathlib import Path

import numpy as np
from numpy.typing import ArrayLike

from src.embeddings import escores_embeddings, ranking_semantico

MODELO_CLIP_TEXTO = "Qdrant/clip-ViT-B-32-text"
MODELO_CLIP_IMAGEM = "Qdrant/clip-ViT-B-32-vision"

METADADOS_CLIP_PADRAO: dict[str, object] = {
    "modelo_texto": MODELO_CLIP_TEXTO,
    "modelo_imagem": MODELO_CLIP_IMAGEM,
    "licenca": "MIT",
    "dimensao": 512,
    "idioma_principal": "en",
    "observacao_idioma": (
        "CLIP ViT-B/32 original foi treinado majoritariamente em inglês; "
        "consultas em português podem exigir tradução para inglês."
    ),
}


def escores_multimodais(E_imagens: ArrayLike, q_texto: ArrayLike) -> np.ndarray:
    """Calcula s_i = (E_t(q)^T E_i(I_i)) / (||E_t(q)||_2 ||E_i(I_i)||_2).

    Requer que os codificadores de texto (E_t) e de imagem (E_i) projetem ambas
    as modalidades no mesmo espaço vetorial compartilhado R^d (colunas = imagens).
    """
    return escores_embeddings(E_imagens, q_texto)


def ranking_multimodal(
    E_imagens: ArrayLike,
    q_texto: ArrayLike,
    top_k: int = 3,
    limiar: float | None = None,
) -> list[tuple[int, float]]:
    """Ranqueia imagens a partir de uma consulta textual no espaço compartilhado."""
    return ranking_semantico(E_imagens, q_texto, top_k=top_k, limiar=limiar)


def criar_codificadores_clip_fastembed(
    cache_dir: Path | str | None = None,
    apenas_local: bool = False,
) -> tuple[
    Callable[[Sequence[str]], np.ndarray],
    Callable[[Sequence[Path | str]], np.ndarray],
    dict[str, object],
]:
    """Carrega codificadores CLIP ViT-B/32 (texto e imagem) via fastembed.

    Retorna `(codificar_texto, codificar_imagens, metadados)`, ambos retornando
    matrizes `(512, n)` com itens nas colunas.
    """
    try:
        import fastembed
        from fastembed import ImageEmbedding, TextEmbedding
    except ImportError as exc:
        raise ImportError(
            "fastembed não está instalado. Instale com: python -m pip install -r requirements-embeddings.txt"
        ) from exc

    kwargs_base: dict[str, object] = {}
    caminho_cache: Path | None = None
    if cache_dir is not None:
        caminho_cache = Path(cache_dir)
        caminho_cache.mkdir(parents=True, exist_ok=True)
        kwargs_base["cache_dir"] = str(caminho_cache)

    def _carregar(cls, nome: str):
        if apenas_local:
            return cls(model_name=nome, **kwargs_base, local_files_only=True)
        if caminho_cache is not None:
            try:
                return cls(model_name=nome, **kwargs_base, local_files_only=True)
            except Exception:
                return cls(model_name=nome, **kwargs_base)
        return cls(model_name=nome, **kwargs_base)

    enc_txt = _carregar(TextEmbedding, MODELO_CLIP_TEXTO)
    enc_img = _carregar(ImageEmbedding, MODELO_CLIP_IMAGEM)

    meta = dict(METADADOS_CLIP_PADRAO)
    meta["fastembed_version"] = getattr(fastembed, "__version__", "desconhecida")

    def codificar_texto(textos: Sequence[str]) -> np.ndarray:
        if not textos:
            return np.zeros((512, 0), dtype=float)
        return np.asarray(list(enc_txt.embed(list(textos))), dtype=float).T

    def codificar_imagens(caminhos: Sequence[Path | str]) -> np.ndarray:
        if not caminhos:
            return np.zeros((512, 0), dtype=float)
        str_caminhos = [str(Path(c)) for c in caminhos]
        return np.asarray(list(enc_img.embed(str_caminhos)), dtype=float).T

    return codificar_texto, codificar_imagens, meta
