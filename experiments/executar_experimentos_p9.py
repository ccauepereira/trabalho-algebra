"""Executor reproduzível dos experimentos científicos da P9 (M1-M4).

Protocolo sem vazamento de dados:
1. Carrega `datasets/avaliacao_p9/colecao_p9.json` (congelado antes da execução).
2. Ajusta o posto `k*` do LSI (M3) exclusivamente sobre `consultas_dev` (maximizando NDCG@5).
3. Avalia M1 (BoW), M2 (TF-IDF), M3 (TF-IDF + LSI k*) e M4 (Embeddings neurais) em
   `consultas_test` com P@1, P@3, P@5, R@3, R@5, MRR@5 e NDCG@5.
4. Avalia separadamente `consultas_sem_resposta` quanto ao comportamento de falsos positivos.
5. Mede separadamente: carga do modelo, aquecimento, indexação, codificação da consulta e
   busca vetorial (15 repetições, reportando mediana e IQR).
6. Exporta resultados estruturados (JSON e CSV) em `resultados/p9/`.
"""

from __future__ import annotations

import csv
import json
import platform
from pathlib import Path
import sys
import time

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.embeddings import (
    MODELO_PADRAO,
    criar_codificador_fastembed,
    escores_embeddings,
    normalizar_embeddings,
    ranking_semantico,
)
from src.lsi import construir_indice_lsi, projetar_consulta_lsi, ranking_lsi
from src.metricas import (
    mrr,
    ndcg_at_k,
    precision_at_k,
    recall_at_k,
    reciprocal_rank,
    resumo_estatistico,
)
from src.svd import decompor_svd, erro_frobenius_teorico
from src.tfidf import pesos_idf, ponderar_consulta, ponderar_matriz, ranking_tfidf
from src.vetores import (
    escores_cosseno,
    matriz_termo_documento,
    norma,
    ranking_lexical,
    vetorizar,
    vocabulario,
)

CAMINHO_COLECAO = RAIZ / "datasets" / "avaliacao_p9" / "colecao_p9.json"
DIR_RESULTADOS = RAIZ / "resultados" / "p9"
DIR_CACHE_MODELOS = RAIZ / ".cache_embeddings" / "models"


def _ids_relevantes(rel_map: dict[str, int]) -> set[str]:
    return {doc_id for doc_id, grau in rel_map.items() if grau > 0}


def _avaliar_rankings(
    consultas: list[dict],
    rankings_por_consulta: dict[str, list[tuple[str, float]]],
) -> dict[str, object]:
    """Calcula P@1, P@3, P@5, R@3, R@5, MRR@5 e NDCG@5 por consulta e agregados."""
    p1s, p3s, p5s, r3s, r5s, ndcg5s = [], [], [], [], [], []
    listas_rec, listas_rel = [], []
    detalhes = []

    for q in consultas:
        qid = q["id"]
        rel_map = q["relevancia"]
        rel_set = _ids_relevantes(rel_map)
        rec_pares = rankings_por_consulta[qid]
        rec_ids = [doc_id for doc_id, _ in rec_pares]

        p1 = precision_at_k(rec_ids, rel_set, k=1)
        p3 = precision_at_k(rec_ids, rel_set, k=3)
        p5 = precision_at_k(rec_ids, rel_set, k=5)
        r3 = recall_at_k(rec_ids, rel_set, k=3)
        r5 = recall_at_k(rec_ids, rel_set, k=5)
        rr5 = reciprocal_rank(rec_ids, rel_set, k=5)
        n5 = ndcg_at_k(rec_ids, rel_map, k=5)

        p1s.append(p1)
        p3s.append(p3)
        p5s.append(p5)
        if r3 is not None:
            r3s.append(r3)
        if r5 is not None:
            r5s.append(r5)
        if n5 is not None:
            ndcg5s.append(n5)
        listas_rec.append(rec_ids)
        listas_rel.append(rel_set)

        detalhes.append(
            {
                "id": qid,
                "categoria": q["categoria"],
                "texto": q["texto"],
                "relevancia": rel_map,
                "top5": [(doc_id, round(score, 4)) for doc_id, score in rec_pares[:5]],
                "P@1": round(p1, 4),
                "P@3": round(p3, 4),
                "P@5": round(p5, 4),
                "R@3": round(r3, 4) if r3 is not None else None,
                "R@5": round(r5, 4) if r5 is not None else None,
                "RR@5": round(rr5, 4),
                "NDCG@5": round(n5, 4) if n5 is not None else None,
            }
        )

    return {
        "agregado": {
            "n_consultas": len(consultas),
            "P@1": round(float(np.mean(p1s)), 4),
            "P@3": round(float(np.mean(p3s)), 4),
            "P@5": round(float(np.mean(p5s)), 4),
            "R@3": round(float(np.mean(r3s)), 4) if r3s else None,
            "R@5": round(float(np.mean(r5s)), 4) if r5s else None,
            "MRR@5": round(mrr(listas_rec, listas_rel, k=5), 4),
            "NDCG@5": round(float(np.mean(ndcg5s)), 4) if ndcg5s else None,
        },
        "por_consulta": detalhes,
    }


def executar_experimentos(n_repeticoes: int = 15) -> dict[str, object]:
    """Executa todos os experimentos da P9 e grava CSVs e JSON em `resultados/p9/`."""
    DIR_RESULTADOS.mkdir(parents=True, exist_ok=True)
    dados = json.loads(CAMINHO_COLECAO.read_text(encoding="utf-8"))
    docs = dados["documentos"]
    doc_ids = [d["id"] for d in docs]
    textos_docs = [d["texto"] for d in docs]
    q_dev = dados["consultas_dev"]
    q_test = dados["consultas_test"]
    q_unans = dados["consultas_sem_resposta"]
    todas_q = q_dev + q_test + q_unans

    # 1. Carregamento e aquecimento separados do modelo neural
    t0 = time.perf_counter()
    codificador, meta_modelo = criar_codificador_fastembed(
        modelo=MODELO_PADRAO,
        cache_dir=DIR_CACHE_MODELOS,
        apenas_local=True,
    )
    tempo_carga_modelo_s = time.perf_counter() - t0

    t0 = time.perf_counter()
    _ = codificador(["aquecimento do runtime ONNX em CPU"])
    tempo_aquecimento_s = time.perf_counter() - t0

    # 2. Indexação (medida separadamente)
    t0 = time.perf_counter()
    termos = vocabulario(textos_docs)
    A = matriz_termo_documento(textos_docs, termos)
    t_idx_bow_ms = (time.perf_counter() - t0) * 1000.0

    t0 = time.perf_counter()
    w_idf = pesos_idf(A)
    B = ponderar_matriz(A, w_idf)
    t_idx_tfidf_ms = t_idx_bow_ms + (time.perf_counter() - t0) * 1000.0

    # 3. Seleção de k para LSI ESTRITAMENTE no conjunto dev (zero vazamento)
    U_full, sigma_full, _ = decompor_svd(B, completa=False)
    r_max = int(sigma_full.size)
    candidatos_k = [2, 4, 6, 8, 12, 16, 20, 25, r_max]

    varredura_lsi = []
    melhor_k = candidatos_k[0]
    melhor_ndcg_dev = -1.0

    for k_cand in candidatos_k:
        idx_k = construir_indice_lsi(textos_docs, k=k_cand)
        rank_dev = {
            q["id"]: [(doc_ids[i], s) for i, s in ranking_lsi(q["texto"], idx_k, top_k=5)]
            for q in q_dev
        }
        rank_test_ref = {
            q["id"]: [(doc_ids[i], s) for i, s in ranking_lsi(q["texto"], idx_k, top_k=5)]
            for q in q_test
        }
        av_dev = _avaliar_rankings(q_dev, rank_dev)["agregado"]
        av_test = _avaliar_rankings(q_test, rank_test_ref)["agregado"]
        erro_f = erro_frobenius_teorico(sigma_full, k_cand)

        varredura_lsi.append(
            {
                "k": k_cand,
                "energia_preservada": round(float(idx_k["energia_preservada"]), 4),
                "erro_frobenius": round(erro_f, 4),
                "dev_MRR@5": av_dev["MRR@5"],
                "dev_NDCG@5": av_dev["NDCG@5"],
                "test_MRR@5_referencia": av_test["MRR@5"],
                "test_NDCG@5_referencia": av_test["NDCG@5"],
            }
        )
        # Regra de seleção usa EXCLUSIVAMENTE dev_NDCG@5 (com desempate por dev_MRR@5 e menor k)
        if av_dev["NDCG@5"] > melhor_ndcg_dev:
            melhor_ndcg_dev = av_dev["NDCG@5"]
            melhor_k = k_cand

    t0 = time.perf_counter()
    indice_lsi_opt = construir_indice_lsi(textos_docs, k=melhor_k)
    t_idx_lsi_ms = (time.perf_counter() - t0) * 1000.0

    t0 = time.perf_counter()
    D_emb = codificador(textos_docs)
    D_emb_hat = normalizar_embeddings(D_emb)
    t_idx_emb_ms = (time.perf_counter() - t0) * 1000.0

    # 4. Rankings finais para todas as consultas (M1, M2, M3[k*], M4)
    def rodar_metodos(lista_q: list[dict]) -> dict[str, dict[str, list[tuple[str, float]]]]:
        out: dict[str, dict[str, list[tuple[str, float]]]] = {
            "M1_BoW": {},
            "M2_TFIDF": {},
            f"M3_LSI_k{melhor_k}": {},
            "M4_Embeddings": {},
        }
        q_vecs_emb = codificador([q["texto"] for q in lista_q])
        for qi, q in enumerate(lista_q):
            qid = q["id"]
            qv = vetorizar(q["texto"], termos)
            out["M1_BoW"][qid] = [(doc_ids[i], s) for i, s in ranking_lexical(A, qv, k=5)]
            out["M2_TFIDF"][qid] = [(doc_ids[i], s) for i, s in ranking_tfidf(A, qv, k=5, pesos=w_idf)]
            out[f"M3_LSI_k{melhor_k}"][qid] = [
                (doc_ids[i], s) for i, s in ranking_lsi(q["texto"], indice_lsi_opt, top_k=5)
            ]
            out["M4_Embeddings"][qid] = [
                (doc_ids[i], s) for i, s in ranking_semantico(D_emb, q_vecs_emb[:, qi], top_k=5, limiar=None)
            ]
        return out

    nome_m3 = f"M3_LSI_k{melhor_k}"
    rankings_test = rodar_metodos(q_test)
    rankings_unans = rodar_metodos(q_unans)

    avaliacoes_test = {
        metodo: _avaliar_rankings(q_test, rank_map) for metodo, rank_map in rankings_test.items()
    }

    # Avaliação por categoria em consultas_test
    categorias = sorted({q["categoria"] for q in q_test})
    por_categoria: list[dict[str, object]] = []
    for cat in categorias:
        qs_cat = [q for q in q_test if q["categoria"] == cat]
        linha: dict[str, object] = {"categoria": cat, "n_consultas": len(qs_cat)}
        for metodo in rankings_test:
            av_c = _avaliar_rankings(qs_cat, rankings_test[metodo])["agregado"]
            linha[f"{metodo}_NDCG@5"] = av_c["NDCG@5"]
            linha[f"{metodo}_MRR@5"] = av_c["MRR@5"]
            linha[f"{metodo}_P@1"] = av_c["P@1"]
        por_categoria.append(linha)

    # Comportamento em consultas sem resposta
    analise_sem_resposta = {}
    for metodo, rank_map in rankings_unans.items():
        analise_sem_resposta[metodo] = [
            {
                "id": q["id"],
                "texto": q["texto"],
                "n_retornados": len(rank_map[q["id"]]),
                "max_escore": round(rank_map[q["id"]][0][1], 4) if rank_map[q["id"]] else 0.0,
                "top3": [(d, round(s, 4)) for d, s in rank_map[q["id"]][:3]],
            }
            for q in q_unans
        ]

    # 5. Medição separada de tempos computacionais (n_repeticoes sobre consultas_test)
    textos_q_test = [q["texto"] for q in q_test]

    tempos_cod_bow_ms, tempos_busca_bow_ms = [], []
    tempos_cod_tfidf_ms, tempos_busca_tfidf_ms = [], []
    tempos_cod_lsi_ms, tempos_busca_lsi_ms = [], []
    tempos_cod_emb_ms, tempos_busca_emb_ms = [], []

    for _ in range(n_repeticoes):
        # M1 BoW
        t0 = time.perf_counter()
        qs_bow = [vetorizar(txt, termos) for txt in textos_q_test]
        tempos_cod_bow_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))
        t0 = time.perf_counter()
        for qv in qs_bow:
            _ = escores_cosseno(A, qv)
        tempos_busca_bow_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))

        # M2 TF-IDF
        t0 = time.perf_counter()
        qs_tf = [ponderar_consulta(vetorizar(txt, termos), w_idf) for txt in textos_q_test]
        tempos_cod_tfidf_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))
        t0 = time.perf_counter()
        for qv in qs_tf:
            _ = escores_cosseno(B, qv)
        tempos_busca_tfidf_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))

        # M3 LSI
        t0 = time.perf_counter()
        qs_lsi = [projetar_consulta_lsi(txt, indice_lsi_opt) for txt in textos_q_test]
        tempos_cod_lsi_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))
        Z_lsi = indice_lsi_opt["Z"]
        t0 = time.perf_counter()
        for zq in qs_lsi:
            _ = escores_cosseno(Z_lsi, zq)
        tempos_busca_lsi_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))

        # M4 Embeddings (codificação consulta a consulta para simular latência online real)
        t0 = time.perf_counter()
        qs_emb = [codificador([txt])[:, 0] for txt in textos_q_test]
        tempos_cod_emb_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))
        t0 = time.perf_counter()
        for qe in qs_emb:
            q_hat = qe / norma(qe)
            _ = D_emb_hat.T @ q_hat
        tempos_busca_emb_ms.append((time.perf_counter() - t0) * 1000.0 / len(textos_q_test))

    tempos_tabela = [
        {
            "metodo": "M1_BoW",
            "dimensao": int(A.shape[0]),
            "parametros_indice": int(A.size),
            "bytes_indice": int(A.nbytes),
            "indexacao_ms": round(t_idx_bow_ms, 4),
            "cod_consulta_mediana_ms": round(resumo_estatistico(tempos_cod_bow_ms)["mediana"], 4),
            "cod_consulta_iqr_ms": round(resumo_estatistico(tempos_cod_bow_ms)["iqr"], 4),
            "busca_vetorial_mediana_ms": round(resumo_estatistico(tempos_busca_bow_ms)["mediana"], 4),
            "busca_vetorial_iqr_ms": round(resumo_estatistico(tempos_busca_bow_ms)["iqr"], 4),
        },
        {
            "metodo": "M2_TFIDF",
            "dimensao": int(B.shape[0]),
            "parametros_indice": int(B.size + w_idf.size),
            "bytes_indice": int(B.nbytes + w_idf.nbytes),
            "indexacao_ms": round(t_idx_tfidf_ms, 4),
            "cod_consulta_mediana_ms": round(resumo_estatistico(tempos_cod_tfidf_ms)["mediana"], 4),
            "cod_consulta_iqr_ms": round(resumo_estatistico(tempos_cod_tfidf_ms)["iqr"], 4),
            "busca_vetorial_mediana_ms": round(resumo_estatistico(tempos_busca_tfidf_ms)["mediana"], 4),
            "busca_vetorial_iqr_ms": round(resumo_estatistico(tempos_busca_tfidf_ms)["iqr"], 4),
        },
        {
            "metodo": nome_m3,
            "dimensao": int(melhor_k),
            "parametros_indice": int(indice_lsi_opt["Z"].size + indice_lsi_opt["U_k"].size + w_idf.size),
            "bytes_indice": int(indice_lsi_opt["Z"].nbytes + indice_lsi_opt["U_k"].nbytes + w_idf.nbytes),
            "indexacao_ms": round(t_idx_lsi_ms, 4),
            "cod_consulta_mediana_ms": round(resumo_estatistico(tempos_cod_lsi_ms)["mediana"], 4),
            "cod_consulta_iqr_ms": round(resumo_estatistico(tempos_cod_lsi_ms)["iqr"], 4),
            "busca_vetorial_mediana_ms": round(resumo_estatistico(tempos_busca_lsi_ms)["mediana"], 4),
            "busca_vetorial_iqr_ms": round(resumo_estatistico(tempos_busca_lsi_ms)["iqr"], 4),
        },
        {
            "metodo": "M4_Embeddings",
            "dimensao": int(D_emb.shape[0]),
            "parametros_indice": int(D_emb_hat.size),
            "bytes_indice": int(D_emb_hat.nbytes),
            "indexacao_ms": round(t_idx_emb_ms, 4),
            "cod_consulta_mediana_ms": round(resumo_estatistico(tempos_cod_emb_ms)["mediana"], 4),
            "cod_consulta_iqr_ms": round(resumo_estatistico(tempos_cod_emb_ms)["iqr"], 4),
            "busca_vetorial_mediana_ms": round(resumo_estatistico(tempos_busca_emb_ms)["mediana"], 4),
            "busca_vetorial_iqr_ms": round(resumo_estatistico(tempos_busca_emb_ms)["iqr"], 4),
        },
    ]

    # 6. Exportação estruturada (JSON + CSVs)
    resumo = {
        "protocolo": {
            "colecao": dados["colecao"],
            "versao": dados["versao"],
            "semente_fixa": dados["semente_fixa"],
            "n_documentos": len(docs),
            "vocabulario_m": len(termos),
            "n_consultas_dev": len(q_dev),
            "n_consultas_test": len(q_test),
            "n_consultas_sem_resposta": len(q_unans),
            "k_lsi_escolhido_em_dev": melhor_k,
            "politica_ranking": {
                "M1_BoW": "cosseno > 0.0, top_k=5, empates estáveis",
                "M2_TFIDF": "cosseno > 0.0, top_k=5, IDF fixo na coleção",
                "M3_LSI": "cosseno > 1e-12, top_k=5, U_k e IDF fixos na coleção",
                "M4_Embeddings": "cosseno sem corte lexical (limiar=None), top_k=5, L2 normalizado",
            },
            "modelo_embeddings": {
                "modelo": meta_modelo.get("modelo"),
                "fonte_onnx": meta_modelo.get("fonte_onnx"),
                "revisao": meta_modelo.get("revisao"),
                "dimensao": meta_modelo.get("dimensao"),
                "licenca": meta_modelo.get("licenca"),
                "fastembed_version": meta_modelo.get("fastembed_version"),
            },
            "ambiente": {
                "python": platform.python_version(),
                "numpy": np.__version__,
                "sistema": platform.platform(),
                "n_repeticoes_tempo": n_repeticoes,
                "carga_modelo_s": round(tempo_carga_modelo_s, 4),
                "aquecimento_modelo_s": round(tempo_aquecimento_s, 4),
            },
        },
        "metricas_test": {m: v["agregado"] for m, v in avaliacoes_test.items()},
        "metricas_por_categoria": por_categoria,
        "varredura_lsi": varredura_lsi,
        "tempos_computacionais": tempos_tabela,
        "consultas_sem_resposta": analise_sem_resposta,
    }

    (DIR_RESULTADOS / "resumo_experimento.json").write_text(
        json.dumps(resumo, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (DIR_RESULTADOS / "analise_erros.json").write_text(
        json.dumps({m: v["por_consulta"] for m, v in avaliacoes_test.items()}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    def _salvar_csv(nome: str, linhas: list[dict[str, object]]) -> None:
        if not linhas:
            return
        with (DIR_RESULTADOS / nome).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
            writer.writeheader()
            writer.writerows(linhas)

    _salvar_csv(
        "metricas_por_metodo.csv",
        [{"metodo": m, **v["agregado"]} for m, v in avaliacoes_test.items()],
    )
    _salvar_csv("metricas_por_categoria.csv", por_categoria)
    _salvar_csv("varredura_lsi_k.csv", varredura_lsi)
    _salvar_csv("tempos_computacionais.csv", tempos_tabela)

    return resumo


if __name__ == "__main__":
    res = executar_experimentos(n_repeticoes=15)
    print(f"LSI k* selecionado em dev: {res['protocolo']['k_lsi_escolhido_em_dev']}")
    print("Métricas em test (n=18):")
    for m, vals in res["metricas_test"].items():
        print(f"  {m:16s}: P@1={vals['P@1']:.4f} | P@3={vals['P@3']:.4f} | R@5={vals['R@5']:.4f} | MRR@5={vals['MRR@5']:.4f} | NDCG@5={vals['NDCG@5']:.4f}")
    print("Resultados salvos em:", DIR_RESULTADOS)
