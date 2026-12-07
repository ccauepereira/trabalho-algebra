"""Pacote RAG modular: segmentação, recuperação vetorial, contexto seguro e geração opcional."""

from src.rag.chunking import (
    Documento,
    Trecho,
    carregar_colecao_manifesto,
    dividir_secoes_markdown,
    segmentar_documentos,
    segmentar_texto,
)
from src.rag.contexto import PROMPT_SISTEMA_RAG, ContextoRAG, montar_contexto
from src.rag.gerador import (
    GeradorIndisponivelError,
    criar_gerador_api_compativel,
    criar_gerador_ollama,
    detectar_gerador_configurado,
)
from src.rag.pipeline import ResultadoRAG, executar_rag
from src.rag.recuperacao import IndiceRAG, ResultadoRecuperacao, indexar_trechos, recuperar_trechos

__all__ = [
    "ContextoRAG",
    "Documento",
    "GeradorIndisponivelError",
    "IndiceRAG",
    "PROMPT_SISTEMA_RAG",
    "ResultadoRAG",
    "ResultadoRecuperacao",
    "Trecho",
    "carregar_colecao_manifesto",
    "criar_gerador_api_compativel",
    "criar_gerador_ollama",
    "detectar_gerador_configurado",
    "dividir_secoes_markdown",
    "executar_rag",
    "indexar_trechos",
    "montar_contexto",
    "recuperar_trechos",
    "segmentar_documentos",
    "segmentar_texto",
]
