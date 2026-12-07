"""Adaptadores opcionais de geração (Ollama local ou API compatível via variáveis de ambiente)."""

from collections.abc import Callable
import json
import os
import urllib.error
import urllib.request

GeradorTexto = Callable[[str, str], str]


class GeradorIndisponivelError(RuntimeError):
    """Erro explícito quando nenhum backend LLM está configurado ou acessível."""


def criar_gerador_ollama(
    modelo: str,
    base_url: str | None = None,
    timeout: float = 60.0,
) -> tuple[GeradorTexto, dict[str, object]]:
    """Cria gerador conectado a um servidor Ollama local (`/api/chat`)."""
    if not modelo or not modelo.strip():
        raise ValueError("Informe o nome do modelo Ollama (ex.: 'qwen2.5:1.5b' ou 'llama3.2:1b').")
    host = (base_url or os.environ.get("OLLAMA_HOST") or "http://127.0.0.1:11434").rstrip("/")
    endpoint = f"{host}/api/chat"
    meta: dict[str, object] = {"tipo": "ollama_local", "modelo": modelo, "endpoint": endpoint}

    def gerar(prompt_sistema: str, prompt_usuario: str) -> str:
        payload = json.dumps(
            {
                "model": modelo,
                "stream": False,
                "options": {"temperature": 0.0},
                "messages": [
                    {"role": "system", "content": prompt_sistema},
                    {"role": "user", "content": prompt_usuario},
                ],
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            endpoint,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                dados = json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise GeradorIndisponivelError(
                f"Falha ao conectar ao Ollama em {endpoint}: {exc}"
            ) from exc
        conteudo = (dados.get("message") or {}).get("content")
        if not isinstance(conteudo, str) or not conteudo.strip():
            raise GeradorIndisponivelError("Resposta vazia ou inválida retornada pelo Ollama.")
        return conteudo.strip()

    return gerar, meta


def criar_gerador_api_compativel(
    modelo: str | None = None,
    base_url: str | None = None,
    api_key: str | None = None,
    timeout: float = 60.0,
) -> tuple[GeradorTexto, dict[str, object]]:
    """Cria gerador opcional via endpoint OpenAI-compatível configurado por ambiente.

    Não possui credenciais fixas e nunca executa chamadas automaticamente sem
    configuração explícita das variáveis `RAG_API_BASE_URL`, `RAG_API_KEY` e `RAG_API_MODEL`.
    """
    url = (base_url or os.environ.get("RAG_API_BASE_URL") or "").rstrip("/")
    chave = api_key if api_key is not None else os.environ.get("RAG_API_KEY", "")
    nome_modelo = modelo or os.environ.get("RAG_API_MODEL", "")

    if not url or not chave or not nome_modelo:
        raise GeradorIndisponivelError(
            "Configuração ausente para API externa: defina RAG_API_BASE_URL, RAG_API_KEY e RAG_API_MODEL."
        )

    endpoint = f"{url}/chat/completions"
    meta: dict[str, object] = {"tipo": "api_externa_compativel", "modelo": nome_modelo, "endpoint": endpoint}

    def gerar(prompt_sistema: str, prompt_usuario: str) -> str:
        payload = json.dumps(
            {
                "model": nome_modelo,
                "temperature": 0.0,
                "messages": [
                    {"role": "system", "content": prompt_sistema},
                    {"role": "user", "content": prompt_usuario},
                ],
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            endpoint,
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {chave}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                dados = json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise GeradorIndisponivelError(
                f"Falha na chamada à API configurada ({endpoint}): {exc}"
            ) from exc
        escolhas = dados.get("choices") or []
        conteudo = ((escolhas[0].get("message") or {}).get("content")) if escolhas else None
        if not isinstance(conteudo, str) or not conteudo.strip():
            raise GeradorIndisponivelError("Resposta vazia ou inválida retornada pela API.")
        return conteudo.strip()

    return gerar, meta


def detectar_gerador_configurado() -> tuple[GeradorTexto | None, dict[str, object], str]:
    """Detecta gerador explicitamente configurado no ambiente sem fazer chamadas pagas.

    Prioriza modelo local via `OLLAMA_MODEL`. Caso nenhuma variável de ambiente
    esteja definida, retorna `(None, {}, motivo)` de forma explícita.
    """
    ollama_model = os.environ.get("OLLAMA_MODEL", "").strip()
    if ollama_model:
        ger, meta = criar_gerador_ollama(modelo=ollama_model)
        return ger, meta, "Gerador local Ollama configurado via OLLAMA_MODEL."

    if (
        os.environ.get("RAG_API_BASE_URL", "").strip()
        and os.environ.get("RAG_API_KEY", "").strip()
        and os.environ.get("RAG_API_MODEL", "").strip()
    ):
        ger, meta = criar_gerador_api_compativel()
        return ger, meta, "Gerador externo configurado explicitamente via variáveis RAG_API_*."

    return (
        None,
        {},
        "Nenhum gerador LLM local (OLLAMA_MODEL) ou API autorizada (RAG_API_*) configurado neste ambiente.",
    )
