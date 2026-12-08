"""Recalcula o recorte P8 com o modelo do cache local."""
import json
from pathlib import Path
import sys

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from src.embeddings import MODELO_PADRAO, criar_codificador_fastembed
from src.rag.chunking import carregar_colecao_manifesto, segmentar_documentos
from src.rag.recuperacao import indexar_trechos, recuperar_trechos

PERGUNTAS = {
    "Q1": "Como o PageRank trata páginas sem links de saída e qual o papel do fator alfa?",
    "Q4": "Qual o calendário oficial de férias letivas do IFCE em 2027 e o valor da bolsa de pesquisa?",
}


def main():
    docs, _ = carregar_colecao_manifesto(RAIZ / "datasets/rag_computacao/manifesto.json")
    trechos = segmentar_documentos(docs, tamanho_palavras=55, sobreposicao=12)
    codificar, modelo = criar_codificador_fastembed(
        modelo=MODELO_PADRAO, cache_dir=RAIZ / ".cache_embeddings/models", apenas_local=True
    )
    # Recalcula as colunas sem gravar no cache de vetores do projeto.
    indice = indexar_trechos(trechos, codificar, modelo)
    dados = {"modelo": MODELO_PADRAO, "revisao": modelo.get("revisao"),
             "dimensoes": list(indice.D.shape), "top_k": 3, "limiar": 0.45, "consultas": {}}
    assert indice.D.shape == (384, 48)
    for chave, pergunta in PERGUNTAS.items():
        resultado = recuperar_trechos(pergunta, indice, codificar, top_k=3, limiar_minimo=0.45)
        q_unit = resultado.q / np.linalg.norm(resultado.q)
        np.testing.assert_allclose(indice.D_hat.T @ q_unit, resultado.escores_todos, atol=1e-12)
        dados["consultas"][chave] = {
            "pergunta": pergunta,
            "escores": resultado.escores_todos.tolist(),
            "top": [{"trecho": t.id_trecho, "escore": s, "secao": t.secao} for t, s in resultado.resultados],
            "evidencia": resultado.evidencia_suficiente,
        }
    assert dados["consultas"]["Q1"]["top"][0]["trecho"] == "DOC-03#C04"
    assert round(dados["consultas"]["Q1"]["top"][0]["escore"], 4) == 0.6567
    assert round(dados["consultas"]["Q4"]["top"][0]["escore"], 4) == 0.4019
    print(json.dumps(dados, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
