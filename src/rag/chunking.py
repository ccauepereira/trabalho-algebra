"""Carregamento documental e segmentação (chunking) reproduzível com rastreabilidade."""

from collections.abc import Sequence
from dataclasses import dataclass, field
import json
from pathlib import Path
import re


@dataclass(frozen=True)
class Documento:
    """Representa um documento ou seção documental com metadados de procedência."""

    doc_id: str
    titulo: str
    texto: str
    fonte: str = ""
    secao: str = "Geral"
    metadados: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class Trecho:
    """Trecho (chunk) derivado de um documento com rastreabilidade completa."""

    id_trecho: str
    doc_id: str
    titulo: str
    secao: str
    indice_trecho: int
    inicio_palavra: int
    fim_palavra: int
    texto: str
    fonte: str = ""
    metadados: dict[str, object] = field(default_factory=dict)


def dividir_secoes_markdown(texto: str) -> list[tuple[str, str]]:
    """Extrai pares `(secao, conteudo)` de um texto Markdown com títulos `## `."""
    if not texto or not texto.strip():
        return []
    padrao = re.compile(r"^##\s+(.+)$", flags=re.MULTILINE)
    correspondencias = list(padrao.finditer(texto))
    if not correspondencias:
        return [("Geral", texto.strip())]

    secoes: list[tuple[str, str]] = []
    prefixo = texto[: correspondencias[0].start()].strip()
    if prefixo:
        secoes.append(("Introdução", prefixo))
    for i, m in enumerate(correspondencias):
        nome = m.group(1).strip()
        inicio = m.end()
        fim = correspondencias[i + 1].start() if i + 1 < len(correspondencias) else len(texto)
        conteudo = texto[inicio:fim].strip()
        if conteudo:
            secoes.append((nome, conteudo))
    return secoes


def segmentar_texto(
    texto: str,
    tamanho_palavras: int = 60,
    sobreposicao: int = 15,
) -> list[tuple[int, int, str]]:
    """Segmenta texto em janelas deslizantes de palavras com sobreposição.

    Unidade de tamanho: palavras (separadas por espaços), escolhida para
    permanecer com folga dentro do limite de 128 tokens do modelo MiniLM.
    Retorna lista de `(inicio_palavra, fim_palavra, trecho_texto)`.
    """
    if isinstance(tamanho_palavras, bool) or not isinstance(tamanho_palavras, int) or tamanho_palavras <= 0:
        raise ValueError("tamanho_palavras deve ser um inteiro positivo.")
    if isinstance(sobreposicao, bool) or not isinstance(sobreposicao, int) or sobreposicao < 0:
        raise ValueError("sobreposicao deve ser um inteiro não negativo.")
    if sobreposicao >= tamanho_palavras:
        raise ValueError("sobreposicao deve ser estritamente menor que tamanho_palavras.")
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string.")

    palavras = texto.split()
    if not palavras:
        return []

    passo = tamanho_palavras - sobreposicao
    trechos: list[tuple[int, int, str]] = []
    inicio = 0
    while inicio < len(palavras):
        fim = min(inicio + tamanho_palavras, len(palavras))
        trechos.append((inicio, fim, " ".join(palavras[inicio:fim])))
        if fim == len(palavras):
            break
        inicio += passo
    return trechos


def segmentar_documentos(
    documentos: Sequence[Documento],
    tamanho_palavras: int = 60,
    sobreposicao: int = 15,
) -> list[Trecho]:
    """Segmenta uma coleção de documentos preservando metadados e seções."""
    resultado: list[Trecho] = []
    for doc in documentos:
        if not doc.texto or not doc.texto.strip():
            continue
        secoes = dividir_secoes_markdown(doc.texto)
        if not secoes:
            secoes = [(doc.secao, doc.texto.strip())]
        contador_doc = 0
        for nome_secao, corpo in secoes:
            for ini, fim, texto_chunk in segmentar_texto(
                corpo,
                tamanho_palavras=tamanho_palavras,
                sobreposicao=sobreposicao,
            ):
                contador_doc += 1
                id_trecho = f"{doc.doc_id}#C{contador_doc:02d}"
                resultado.append(
                    Trecho(
                        id_trecho=id_trecho,
                        doc_id=doc.doc_id,
                        titulo=doc.titulo,
                        secao=nome_secao,
                        indice_trecho=contador_doc,
                        inicio_palavra=ini,
                        fim_palavra=fim,
                        texto=texto_chunk,
                        fonte=doc.fonte,
                        metadados=dict(doc.metadados),
                    )
                )
    return resultado


def carregar_colecao_manifesto(caminho_manifesto: Path | str) -> tuple[list[Documento], dict[str, object]]:
    """Carrega documentos e metadados a partir de um arquivo `manifesto.json`."""
    arq = Path(caminho_manifesto)
    manifesto = json.loads(arq.read_text(encoding="utf-8"))
    base_dir = arq.parent
    docs: list[Documento] = []
    for item in manifesto.get("documentos", []):
        caminho_doc = base_dir / item["arquivo"]
        texto = caminho_doc.read_text(encoding="utf-8")
        docs.append(
            Documento(
                doc_id=str(item["id"]),
                titulo=str(item["titulo"]),
                texto=texto,
                fonte=str(item.get("fonte", "")),
                secao="Geral",
                metadados={
                    "url": item.get("url", ""),
                    "versao_data": item.get("versao_data", ""),
                    "licenca": item.get("licenca", ""),
                    "procedencia": item.get("procedencia", ""),
                    "arquivo": item["arquivo"],
                },
            )
        )
    return docs, manifesto
