"""Embeddings neurais e busca semântica com vetores-coluna e cache reproduzível."""

from collections.abc import Callable, Sequence
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.typing import ArrayLike

from src.svd import decompor_svd
from src.tfidf import normalizar_colunas
from src.vetores import _garantir_finito, norma

MODELO_PADRAO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

METADADOS_MODELO_PADRAO: dict[str, object] = {
    "modelo": MODELO_PADRAO,
    "fonte_onnx": "Qdrant/paraphrase-multilingual-MiniLM-L12-v2-onnx-Q",
    "revisao": "faf4aa4225822f3bc6376869cb1164e8e3feedd0",
    "licenca": "Apache-2.0",
    "dimensao": 384,
    "max_tokens": 128,
    "requer_prefixo": False,
    "normalizacao_recomendada": "L2",
}


def _descobrir_revisao_cache(cache_dir: Path, fonte_onnx: str | None) -> str | None:
    """Lê o commit SHA salvo em refs/main no cache local do Hugging Face Hub."""
    if not fonte_onnx:
        return None
    slug = "models--" + fonte_onnx.replace("/", "--")
    ref_main = cache_dir / slug / "refs" / "main"
    if ref_main.is_file():
        return ref_main.read_text(encoding="utf-8").strip()
    return None


def criar_codificador_fastembed(
    modelo: str = MODELO_PADRAO,
    cache_dir: Path | str | None = None,
    apenas_local: bool = False,
) -> tuple[Callable[[Sequence[str]], np.ndarray], dict[str, object]]:
    """Carrega modelo ONNX via fastembed e retorna `(codificador, metadados)`.

    O codificador retornado recebe uma sequência de `n` textos e devolve uma
    matriz `D` de shape `(d, n)` com documentos organizados nas colunas.
    Quando `cache_dir` já contém o modelo em disco, tenta carregar em modo
    offline (`local_files_only=True`) antes de recorrer à rede.
    """
    try:
        import fastembed
        from fastembed import TextEmbedding
    except ImportError as exc:
        raise ImportError(
            "fastembed não está instalado. Instale com: python -m pip install -r requirements-embeddings.txt"
        ) from exc

    kwargs: dict[str, object] = {"model_name": modelo}
    caminho_cache: Path | None = None
    if cache_dir is not None:
        caminho_cache = Path(cache_dir)
        caminho_cache.mkdir(parents=True, exist_ok=True)
        kwargs["cache_dir"] = str(caminho_cache)

    if apenas_local:
        instancia = TextEmbedding(**kwargs, local_files_only=True)
    elif caminho_cache is not None:
        try:
            instancia = TextEmbedding(**kwargs, local_files_only=True)
        except Exception:
            instancia = TextEmbedding(**kwargs)
    else:
        instancia = TextEmbedding(**kwargs)

    # Descobre metadados oficiais do modelo carregado
    meta = dict(METADADOS_MODELO_PADRAO) if modelo == MODELO_PADRAO else {"modelo": modelo}
    meta["fastembed_version"] = getattr(fastembed, "__version__", "desconhecida")
    for info in TextEmbedding.list_supported_models():
        if info["model"] == modelo:
            meta["dimensao"] = int(info["dim"])
            meta["licenca"] = info.get("license", meta.get("licenca", "desconhecida"))
            meta["size_in_GB"] = info.get("size_in_GB")
            meta["sources"] = info.get("sources")
            sources = info.get("sources")
            if isinstance(sources, dict) and "hf" in sources:
                meta["fonte_onnx"] = sources["hf"]
            break

    if caminho_cache is not None:
        rev = _descobrir_revisao_cache(caminho_cache, str(meta.get("fonte_onnx") or ""))
        if rev:
            meta["revisao"] = rev

    def codificar(textos: Sequence[str]) -> np.ndarray:
        if not textos:
            return np.zeros((int(meta["dimensao"]), 0), dtype=float)
        vetores = list(instancia.embed(list(textos)))
        matriz_linhas = np.asarray(vetores, dtype=float)
        return matriz_linhas.T

    return codificar, meta


def hash_corpus(textos: Sequence[str], metadados_modelo: dict[str, object]) -> str:
    """Calcula hash SHA-256 determinístico do corpus + configuração do modelo."""
    payload = json.dumps(
        {
            "modelo": metadados_modelo.get("modelo"),
            "fonte_onnx": metadados_modelo.get("fonte_onnx"),
            "revisao": metadados_modelo.get("revisao"),
            "normalizacao": metadados_modelo.get("normalizacao_recomendada", "L2"),
            "textos": list(textos),
        },
        ensure_ascii=False,
        sort_keys=True,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def codificar_com_cache(
    textos: Sequence[str],
    codificador: Callable[[Sequence[str]], np.ndarray],
    metadados_modelo: dict[str, object],
    cache_dir: Path | str | None = None,
) -> tuple[np.ndarray, dict[str, object]]:
    """Codifica textos em matriz `(d, n)` com cache local opcional em `.npz` + `.json`."""
    chave = hash_corpus(textos, metadados_modelo)
    info = {
        "modelo": metadados_modelo.get("modelo"),
        "dimensao": metadados_modelo.get("dimensao"),
        "normalizacao": metadados_modelo.get("normalizacao_recomendada", "L2"),
        "hash_corpus": chave,
        "n_textos": len(textos),
        "cache_hit": False,
    }

    if cache_dir is not None:
        pasta = Path(cache_dir)
        pasta.mkdir(parents=True, exist_ok=True)
        arq_npz = pasta / f"emb_{chave}.npz"
        arq_meta = pasta / f"emb_{chave}.json"
        if arq_npz.is_file() and arq_meta.is_file():
            D_cached = np.asarray(np.load(arq_npz)["D"], dtype=float)
            _garantir_finito(D_cached, "D_cached")
            info["cache_hit"] = True
            info["dimensao"] = int(D_cached.shape[0])
            return D_cached, info

    D = np.asarray(codificador(textos), dtype=float)
    if D.ndim != 2:
        raise ValueError("O codificador deve retornar uma matriz bidimensional (d, n).")
    _garantir_finito(D, "D")
    if D.shape[1] != len(textos):
        raise ValueError("O número de colunas de D deve coincidir com o número de textos.")
    info["dimensao"] = int(D.shape[0])

    if cache_dir is not None:
        pasta = Path(cache_dir)
        np.savez_compressed(pasta / f"emb_{chave}.npz", D=D)
        (pasta / f"emb_{chave}.json").write_text(
            json.dumps({**metadados_modelo, **info}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    return D, info


def normalizar_embeddings(D: ArrayLike) -> np.ndarray:
    """Normaliza colunas de D pela norma L2 (preserva colunas nulas como nulas)."""
    return normalizar_colunas(D)


def escores_embeddings(D: ArrayLike, q: ArrayLike) -> np.ndarray:
    """Calcula s = D_hat^T q_hat (cossenos entre consulta densa e documentos).

    Se q for o vetor nulo ou uma coluna de D for nula, o escore correspondente
    é 0.0 por convenção computacional explícita.
    """
    D_arr = np.asarray(D, dtype=float)
    q_arr = np.asarray(q, dtype=float)
    if D_arr.ndim != 2 or q_arr.ndim != 1 or D_arr.shape[0] != q_arr.size:
        raise ValueError("Dimensões incompatíveis entre D (d, n) e q (d,).")
    _garantir_finito(D_arr, "D")
    _garantir_finito(q_arr, "q")

    if D_arr.shape[1] == 0:
        return np.array([], dtype=float)
    norma_q = norma(q_arr)
    if norma_q == 0.0:
        return np.zeros(D_arr.shape[1], dtype=float)

    D_hat = normalizar_embeddings(D_arr)
    q_hat = q_arr / norma_q
    escores = D_hat.T @ q_hat
    return np.clip(escores, -1.0, 1.0)


def ranking_semantico(
    D: ArrayLike,
    q: ArrayLike,
    top_k: int = 3,
    limiar: float | None = None,
) -> list[tuple[int, float]]:
    """Retorna até `top_k` pares `(índice, escore)` por similaridade densa.

    Política explícita de ranking semântico:
    - Por padrão (`limiar=None`), retorna os `top_k` maiores escores mesmo que
      alguns sejam negativos (diferente do corte lexical `escore > 0`);
    - Se `limiar` for informado (ex.: `0.0`), retorna apenas escores `> limiar`;
    - Consulta nula (`||q||_2 == 0`) ou `top_k == 0` retorna lista vazia `[]`;
    - Empates exatos preservam a ordem original dos índices (`kind="stable"`).
    """
    if isinstance(top_k, bool) or not isinstance(top_k, int):
        raise TypeError("top_k deve ser um inteiro.")
    if top_k < 0:
        raise ValueError("top_k deve ser não negativo.")
    if limiar is not None and (isinstance(limiar, bool) or not isinstance(limiar, (int, float)) or not np.isfinite(limiar)):
        raise ValueError("limiar deve ser None ou um número real finito.")

    escores = escores_embeddings(D, q)
    q_arr = np.asarray(q, dtype=float)
    if top_k == 0 or escores.size == 0 or norma(q_arr) == 0.0:
        return []

    ordem = np.argsort(-escores, kind="stable")
    if limiar is not None:
        return [(int(i), float(escores[i])) for i in ordem if escores[i] > float(limiar)][:top_k]
    return [(int(i), float(escores[i])) for i in ordem][:top_k]


def buscar_semantica(
    consulta: str,
    D: ArrayLike,
    codificador: Callable[[Sequence[str]], np.ndarray],
    top_k: int = 3,
    limiar: float | None = None,
) -> list[tuple[int, float]]:
    """Codifica consulta textual e executa busca vetorial densa sobre `D`.

    Política explícita para consulta vazia ou contendo apenas espaços em branco:
    retorna lista vazia `[]` sem invocar o codificador neural, evitando ranquear
    com base no vetor residual de tokens especiais (`[CLS]`/`[SEP]`).
    """
    if not isinstance(consulta, str):
        raise TypeError("A consulta deve ser uma string.")
    if not consulta.strip():
        return []
    Q = np.asarray(codificador([consulta]), dtype=float)
    if Q.ndim != 2 or Q.shape[1] != 1:
        raise ValueError("O codificador deve retornar matriz (d, 1) para uma consulta.")
    return ranking_semantico(D, Q[:, 0], top_k=top_k, limiar=limiar)


def projetar_pca_2d(D: ArrayLike) -> tuple[np.ndarray, np.ndarray]:
    """Projeta colunas de D em 2D via PCA (centralização + SVD) apenas para visualização.

    Retorna `(coords_2d, variancia_explicada)`, com `coords_2d` de shape `(2, n)`.
    """
    D_arr = np.asarray(D, dtype=float)
    if D_arr.ndim != 2 or D_arr.shape[1] < 2 or D_arr.shape[0] < 2:
        raise ValueError("D deve ter ao menos 2 dimensões e 2 colunas para projeção PCA 2D.")
    _garantir_finito(D_arr, "D")

    media = np.mean(D_arr, axis=1, keepdims=True)
    D_centrada = D_arr - media
    U, sigma, _ = decompor_svd(D_centrada, completa=False)
    coords = U[:, :2].T @ D_centrada
    quadrados = sigma * sigma
    total = float(np.sum(quadrados))
    if total == 0.0:
        var_exp = np.zeros(2, dtype=float)
    else:
        var_exp = (quadrados[:2] / total)
    return coords, var_exp
