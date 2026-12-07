"""Orquestração do pipeline RAG com separação explícita entre recuperação, contexto e geração."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np

from src.rag.contexto import ContextoRAG, montar_contexto
from src.rag.gerador import GeradorIndisponivelError, GeradorTexto
from src.rag.recuperacao import IndiceRAG, ResultadoRecuperacao, recuperar_trechos


@dataclass(frozen=True)
class ResultadoRAG:
    """Resultado completo e auditável de uma consulta no pipeline RAG."""

    pergunta: str
    recuperacao: ResultadoRecuperacao
    contexto: ContextoRAG
    resposta: str | None
    rag_completo: bool
    status: str
    motivo_status: str
    metadados_gerador: dict[str, object]


def executar_rag(
    pergunta: str,
    indice: IndiceRAG,
    codificador: Callable[[Sequence[str]], np.ndarray],
    gerador: GeradorTexto | None = None,
    metadados_gerador: dict[str, object] | None = None,
    top_k: int = 3,
    limiar_minimo: float = 0.25,
) -> ResultadoRAG:
    """Executa Recuperação -> Montagem de Contexto -> Geração (quando disponível).

    Nunca declara `rag_completo=True` sem que uma etapa real de geração tenha
    sido executada com sucesso.
    """
    rec = recuperar_trechos(
        pergunta=pergunta,
        indice=indice,
        codificador=codificador,
        top_k=top_k,
        limiar_minimo=limiar_minimo,
    )
    ctx = montar_contexto(
        pergunta=pergunta,
        resultados=rec.resultados,
        evidencia_suficiente=rec.evidencia_suficiente,
        limiar_minimo=limiar_minimo,
    )
    meta_ger = dict(metadados_gerador or {})

    if not pergunta.strip():
        return ResultadoRAG(
            pergunta=pergunta,
            recuperacao=rec,
            contexto=ctx,
            resposta=None,
            rag_completo=False,
            status="consulta_vazia",
            motivo_status="A consulta está vazia; nenhuma busca ou geração foi executada.",
            metadados_gerador=meta_ger,
        )

    if len(indice.trechos) == 0:
        return ResultadoRAG(
            pergunta=pergunta,
            recuperacao=rec,
            contexto=ctx,
            resposta=None,
            rag_completo=False,
            status="colecao_vazia",
            motivo_status="O índice documental está vazio; não há trechos para recuperar.",
            metadados_gerador=meta_ger,
        )

    if gerador is None:
        motivo = (
            "Recuperação vetorial e montagem de contexto concluídas, mas nenhum modelo "
            "gerador (LLM) está ativo neste ambiente; não constitui RAG completo funcional."
        )
        if not rec.evidencia_suficiente:
            motivo = (
                "Contexto insuficiente na coleção (melhor similaridade abaixo do limiar) e "
                "nenhum gerador LLM ativo neste ambiente."
            )
        return ResultadoRAG(
            pergunta=pergunta,
            recuperacao=rec,
            contexto=ctx,
            resposta=None,
            rag_completo=False,
            status="somente_recuperacao_e_contexto",
            motivo_status=motivo,
            metadados_gerador=meta_ger,
        )

    if not rec.evidencia_suficiente:
        aviso = (
            "Contexto insuficiente na base documental para responder com segurança à pergunta "
            f"(nenhum trecho atingiu o limiar de similaridade {limiar_minimo:.2f})."
        )
        return ResultadoRAG(
            pergunta=pergunta,
            recuperacao=rec,
            contexto=ctx,
            resposta=aviso,
            rag_completo=True,
            status="contexto_insuficiente_recusado",
            motivo_status="Recusa fundamentada por similaridade abaixo do limiar antes da geração.",
            metadados_gerador=meta_ger,
        )

    try:
        texto_resposta = gerador(ctx.prompt_sistema, ctx.prompt_usuario)
    except GeradorIndisponivelError as exc:
        return ResultadoRAG(
            pergunta=pergunta,
            recuperacao=rec,
            contexto=ctx,
            resposta=None,
            rag_completo=False,
            status="erro_geracao",
            motivo_status=str(exc),
            metadados_gerador=meta_ger,
        )
    except Exception as exc:
        return ResultadoRAG(
            pergunta=pergunta,
            recuperacao=rec,
            contexto=ctx,
            resposta=None,
            rag_completo=False,
            status="erro_geracao",
            motivo_status=f"Erro inesperado no gerador: {exc}",
            metadados_gerador=meta_ger,
        )

    return ResultadoRAG(
        pergunta=pergunta,
        recuperacao=rec,
        contexto=ctx,
        resposta=texto_resposta,
        rag_completo=True,
        status="ok",
        motivo_status="Recuperação, montagem de contexto e geração concluídas com sucesso.",
        metadados_gerador=meta_ger,
    )
