"""Gera figuras científicas limpas para a apresentação definitiva (fundo #FAF8F4, ZERO identificadores internos)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from PIL import Image
from sklearn.datasets import load_sample_image

RAIZ = Path("/home/vvankxs/Área de trabalho/algebra/trabalho-algebra")
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.vetores import escores_cosseno, matriz_termo_documento, vetorizar, vocabulario
from src.tfidf import normalizar_colunas, pesos_idf, ponderar_consulta, ponderar_matriz
from src.gram import matriz_gram_documentos, matriz_similaridade_cosseno
from src.pagerank import matriz_adjacencia_de_arestas, matriz_google, matriz_transicao, pagerank_potencia
from src.embeddings import MODELO_PADRAO, codificar_com_cache, criar_codificador_fastembed, projetar_pca_2d

OUT = Path("/tmp/bundle_media/slide_figs")
OUT.mkdir(parents=True, exist_ok=True)

PAL = {
    "bg": "#FAF8F4",
    "branco": "#FFFFFF",
    "tinta": "#1E242B",
    "azul": "#1B3A5C",
    "ocre": "#C2591A",
    "verde": "#2D6A4F",
    "ardosia": "#5E6B78",
    "grade": "#DDD8CE",
    "roxo": "#5E4B8B",
}

CMAP_AZUL = LinearSegmentedColormap.from_list("azul_ed", ["#FAF8F4", "#C8D6E5", "#5B82AA", "#1B3A5C"])
CMAP_VERDE = LinearSegmentedColormap.from_list("verde_ed", ["#FAF8F4", "#B7D7C8", "#2D6A4F"])

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Liberation Serif"],
    "mathtext.fontset": "cm",
    "figure.facecolor": PAL["bg"],
    "axes.facecolor": PAL["bg"],
    "axes.edgecolor": PAL["ardosia"],
    "axes.labelcolor": PAL["tinta"],
    "xtick.color": PAL["tinta"],
    "ytick.color": PAL["tinta"],
    "text.color": PAL["tinta"],
    "axes.titlesize": 13,
    "axes.labelsize": 11.5,
    "xtick.labelsize": 10.5,
    "ytick.labelsize": 10.5,
})


def salvar_webp(fig: plt.Figure, nome: str) -> None:
    png_tmp = OUT / f"{nome}.png"
    fig.savefig(png_tmp, dpi=220, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    im = Image.open(png_tmp).convert("RGB")
    im.save(OUT / f"{nome}.webp", "WEBP", quality=92)
    png_tmp.unlink()
    print(f"  [OK] {nome}.webp")


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def fig_matriz_A() -> None:
    docs = [
        "matemática matemática matemática computação computação",
        "matemática computação computação",
        "futebol futebol futebol futebol",
    ]
    termos = vocabulario(docs)
    A = matriz_termo_documento(docs, termos)
    q = vetorizar("matemática computação", termos)

    fig, (axA, axQ) = plt.subplots(1, 2, figsize=(7.8, 3.8), gridspec_kw={"width_ratios": [3.2, 1.15], "wspace": 0.25})
    axA.imshow(A, cmap=CMAP_AZUL, vmin=0, vmax=4.2, aspect="auto")
    axA.set_xticks(range(3), [r"$\mathbf{d}_1$", r"$\mathbf{d}_2$", r"$\mathbf{d}_3$"], fontsize=13)
    axA.set_yticks(range(3), termos, fontsize=12)
    axA.set_title(r"Matriz termo-documento $A \in \mathbb{R}^{3\times 3}$", fontweight="bold", pad=10, color=PAL["azul"])
    for i in range(3):
        for j in range(3):
            v = int(A[i, j])
            axA.text(j, i, str(v), ha="center", va="center", fontsize=16, fontweight="bold",
                     color="white" if v >= 3 else PAL["tinta"])

    cmap_q = LinearSegmentedColormap.from_list("ocre_q", ["#FAF8F4", "#E6B38E", "#C2591A"])
    axQ.imshow(q[:, None], cmap=cmap_q, vmin=0, vmax=1.4, aspect="auto")
    axQ.set_xticks([0], [r"$\mathbf{q}$"], fontsize=13)
    axQ.set_yticks(range(3), ["", "", ""])
    axQ.set_title("Consulta", fontweight="bold", color=PAL["ocre"], pad=10)
    for i in range(3):
        v = int(q[i])
        axQ.text(0, i, str(v), ha="center", va="center", fontsize=16, fontweight="bold",
                 color="white" if v >= 1 else PAL["ardosia"])

    for ax in (axA, axQ):
        ax.set_xticks(np.arange(-0.5, ax.get_xlim()[1], 1), minor=True)
        ax.set_yticks(np.arange(-0.5, 3, 1), minor=True)
        ax.grid(which="minor", color=PAL["bg"], linewidth=2.6)
        ax.tick_params(which="minor", bottom=False, left=False)
    salvar_webp(fig, "fig_matriz_A")


def fig_ranking_tfidf() -> None:
    documentos = ["dados dados dados", "rede protocolo", "dados tabela", "dados arquivo"]
    rotulos = ["Doc 1\n“dados dados\ndados”", "Doc 2\n“rede\nprotocolo”", "Doc 3\n“dados\ntabela”", "Doc 4\n“dados\narquivo”"]
    termos = vocabulario(documentos)
    A = matriz_termo_documento(documentos, termos)
    w = pesos_idf(A)
    B = ponderar_matriz(A, w)
    q = vetorizar("dados rede", termos)
    s_bow = escores_cosseno(A, q)
    s_tfidf = escores_cosseno(B, ponderar_consulta(q, w))

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    x = np.arange(4)
    larg = 0.36
    b1 = ax.bar(x - larg/2, s_bow, larg, label="Bag of Words + cosseno", color=PAL["azul"], edgecolor=PAL["bg"])
    b2 = ax.bar(x + larg/2, s_tfidf, larg, label="TF-IDF + cosseno", color=PAL["ocre"], edgecolor=PAL["bg"])
    for bs, col in [(b1, PAL["azul"]), (b2, PAL["ocre"])]:
        for b in bs:
            h = b.get_height()
            ax.text(b.get_x() + b.get_width()/2, h + 0.016, f"{h:.3f}".replace(".", ","),
                    ha="center", fontsize=10.0, fontweight="bold", color=col)
    ax.annotate(
        "Inversão do ranking:\nDoc 2 sobe para 1º lugar\n(termo raro “rede”)",
        xy=(1 + larg/2 + 0.06, s_tfidf[1] + 0.015),
        xytext=(2.05, 0.65),
        fontsize=9.6, fontweight="bold", color=PAL["ocre"],
        arrowprops=dict(arrowstyle="->", color=PAL["ocre"], lw=1.6, connectionstyle="arc3,rad=-0.12"),
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FBF1EA", edgecolor=PAL["ocre"], lw=1.0),
    )
    ax.set_xticks(x, rotulos, fontsize=10.0)
    ax.set_ylim(0, 0.88)
    ax.set_ylabel("Similaridade do cosseno")
    ax.set_title("Consulta: “dados rede” — alteração do ranking após ponderação TF-IDF", fontweight="bold", pad=26, color=PAL["azul"])
    ax.grid(axis="y", color=PAL["grade"], linestyle="--")
    ax.set_axisbelow(True)
    despine(ax)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=2, fontsize=10.5)
    salvar_webp(fig, "fig_ranking_tfidf")


def fig_gram() -> None:
    docs = [
        "matemática matemática matemática computação computação",
        "matemática computação computação",
        "futebol futebol futebol futebol",
    ]
    A = matriz_termo_documento(docs, vocabulario(docs))
    G = matriz_gram_documentos(A)
    C = matriz_similaridade_cosseno(A)

    fig = plt.figure(figsize=(13.6, 3.85))
    gs = fig.add_gridspec(1, 7, width_ratios=[1, 0.34, 1, 0.34, 1, 0.56, 1.05], wspace=0.25)
    axes = [fig.add_subplot(gs[i]) for i in range(7)]

    def pmat(ax, M, tit, xl, yl, fmt="{:.0f}", vmax=None, hl=None, cmap=CMAP_AZUL):
        vm = vmax if vmax is not None else float(np.max(M))
        ax.imshow(M, cmap=cmap, vmin=0, vmax=vm, aspect="equal")
        ax.set_xticks(range(M.shape[1]), xl, fontsize=10.2)
        ax.set_yticks(range(M.shape[0]), yl, fontsize=10.0)
        ax.set_title(tit, fontweight="bold", pad=8, fontsize=12.0, color=PAL["azul"])
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                val = M[i, j]
                cor = "white" if val > 0.62 * vm else PAL["tinta"]
                ax.text(j, i, fmt.format(val).replace(".", ","), ha="center", va="center",
                        fontsize=12.5, fontweight="bold", color=cor)
        if hl:
            for (r, c) in hl:
                ax.add_patch(mpatches.Rectangle((c - 0.48, r - 0.48), 0.96, 0.96, fill=False, edgecolor=PAL["ocre"], lw=2.5))

    pmat(axes[0], A.T, r"$A^T$", ["comp.", "fut.", "mat."], ["Doc 1", "Doc 2", "Doc 3"], vmax=4, hl=[(0, 0), (0, 1), (0, 2)])
    axes[1].axis("off"); axes[1].text(0.32, 0.5, r"$\times$", ha="center", va="center", fontsize=24)
    pmat(axes[2], A, r"$A$", ["Doc 1", "Doc 2", "Doc 3"], ["comp.", "fut.", "mat."], vmax=4, hl=[(0, 1), (1, 1), (2, 1)])
    axes[3].axis("off"); axes[3].text(0.32, 0.5, r"$=$", ha="center", va="center", fontsize=24)
    pmat(axes[4], G, r"$G = A^T A$", ["Doc 1", "Doc 2", "Doc 3"], ["Doc 1", "Doc 2", "Doc 3"], vmax=16, hl=[(0, 1), (1, 0)])
    axes[5].axis("off")
    axes[5].annotate("", xy=(0.64, 0.5), xytext=(0.04, 0.5), arrowprops=dict(arrowstyle="-|>", lw=2.0, color=PAL["verde"]))
    axes[5].text(0.34, 0.62, "norm.\nL2", ha="center", va="bottom", fontsize=8.8, color=PAL["verde"], fontweight="bold")
    pmat(axes[6], C, r"$C = \hat{A}^T \hat{A}$", ["Doc 1", "Doc 2", "Doc 3"], ["Doc 1", "Doc 2", "Doc 3"], fmt="{:.2f}", vmax=1.0, cmap=CMAP_VERDE)
    salvar_webp(fig, "fig_gram")


def fig_imagens_reais() -> None:
    flower = load_sample_image("flower.jpg")[::2, ::2, :]
    china = load_sample_image("china.jpg")[::2, ::2, :]
    hf, wf, _ = flower.shape
    imgs = [
        ("Imagem consulta:\nFlor original", flower),
        ("Flor (luz clara)\nSimilaridade: 0,97", np.clip(flower.astype(float) * 1.15, 0, 255).astype(np.uint8)),
        ("Flor (recorte)\nSimilaridade: 0,96", flower[hf//6:5*hf//6, wf//6:5*wf//6, :]),
        ("Templo histórico\nSimilaridade: 0,39", china),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(11.6, 3.2))
    for i, (ax, (tit, im)) in enumerate(zip(axes, imgs)):
        ax.imshow(im)
        cor = PAL["ocre"] if i == 0 else (PAL["verde"] if i in (1, 2) else PAL["ardosia"])
        ax.set_title(tit, fontsize=10.5, fontweight="bold", color=cor, pad=8)
        for sp in ax.spines.values():
            sp.set_edgecolor(cor)
            sp.set_linewidth(2.4 if i == 0 else 1.5)
        ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    salvar_webp(fig, "fig_imagens_reais")


def fig_recomendacao() -> None:
    itens = ["Álgebra", "Cálc. Num.", "Redes", "Segurança", "História"]
    usuarios = [f"Estudante {i}" for i in range(1, 7)]
    R = np.array([
        [5, 5, 1, 1, 0],
        [4, 5, 0, 1, 1],
        [5, 4, 1, 0, 0],
        [1, 0, 5, 5, 1],
        [0, 1, 4, 5, 0],
        [1, 1, 5, 4, 2],
    ], dtype=float)
    C = matriz_similaridade_cosseno(R)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.3), gridspec_kw={"width_ratios": [1.05, 1.0], "wspace": 0.34})
    ax1.imshow(R, cmap=CMAP_AZUL, vmin=0, vmax=5, aspect="auto")
    ax1.set_xticks(range(5), itens, rotation=18, fontsize=10.0)
    ax1.set_yticks(range(6), usuarios, fontsize=9.8)
    ax1.set_title(r"Avaliações dos estudantes ($R \in \mathbb{R}^{6\times 5}$)", fontweight="bold", color=PAL["azul"], pad=10)
    for i in range(6):
        for j in range(5):
            v = int(R[i, j])
            ax1.text(j, i, str(v), ha="center", va="center", fontsize=11.5, fontweight="bold",
                     color="white" if v >= 4 else PAL["tinta"])

    ax2.imshow(C, cmap=CMAP_VERDE, vmin=0, vmax=1.0, aspect="equal")
    ax2.set_xticks(range(5), itens, rotation=18, fontsize=10.0)
    ax2.set_yticks(range(5), itens, fontsize=10.0)
    ax2.set_title(r"Similaridade item–item ($C_R = \hat{R}^T\hat{R}$)", fontweight="bold", color=PAL["verde"], pad=10)
    for i in range(5):
        for j in range(5):
            v = C[i, j]
            ax2.text(j, i, f"{v:.2f}".replace(".", ","), ha="center", va="center", fontsize=11.0, fontweight="bold",
                     color="white" if v > 0.65 else PAL["tinta"])
    ax2.add_patch(mpatches.Rectangle((-0.48, -0.48), 1.96, 1.96, fill=False, edgecolor=PAL["ocre"], lw=2.2))
    ax2.add_patch(mpatches.Rectangle((1.52, 1.52), 1.96, 1.96, fill=False, edgecolor=PAL["ocre"], lw=2.2))
    salvar_webp(fig, "fig_recomendacao")


def fig_grafo_web() -> None:
    nomes = ["Portal", "Artigos", "Biblioteca", "Laboratório", "Tutoriais", "PDF\n(sem saída)"]
    arestas = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 0), (2, 3), (2, 4), (3, 2), (3, 4), (3, 5), (4, 2)]
    W = matriz_adjacencia_de_arestas(6, arestas)
    M = matriz_google(matriz_transicao(W), alpha=0.85)
    r, _, _ = pagerank_potencia(M, tol=1e-12)

    pos = {0: (-1.55, 0.55), 1: (-0.58, 1.38), 2: (0.05, 0.02), 3: (1.35, 0.92), 4: (1.05, -1.08), 5: (2.42, 0.16)}
    raios = {i: 0.34 + 0.52 * r[i] for i in range(6)}

    fig, ax = plt.subplots(figsize=(7.6, 5.1))
    ax.set_xlim(-2.20, 3.10)
    ax.set_ylim(-1.75, 1.98)
    ax.set_aspect("equal")
    ax.axis("off")

    for u, v in arestas:
        p1, p2 = np.array(pos[u], float), np.array(pos[v], float)
        vec = p2 - p1
        d = float(np.linalg.norm(vec))
        duv = vec / d
        bidir = (v, u) in arestas
        rad = 0.22 if bidir else 0.08
        perp = np.array([-duv[1], duv[0]])
        off = 0.05 * perp if bidir else np.zeros(2)
        ini = p1 + duv * (raios[u] + 0.02) + off
        fim = p2 - duv * (raios[v] + 0.05) + off
        cor = PAL["ocre"] if v == 2 else PAL["ardosia"]
        ax.add_patch(FancyArrowPatch(
            tuple(ini), tuple(fim), connectionstyle=f"arc3,rad={rad}",
            arrowstyle="-|>,head_length=8,head_width=4.5", color=cor, lw=2.1 if v == 2 else 1.4, zorder=3 if v == 2 else 2,
        ))

    for i in range(6):
        x, y = pos[i]
        fc, ec, tc = (PAL["ocre"], "#8C3B0C", "white") if i == 2 else (("#EFECE4", PAL["ardosia"], PAL["tinta"]) if i == 5 else (PAL["azul"], "#10253B", "white"))
        ax.add_patch(mpatches.Circle((x, y), raios[i], facecolor=fc, edgecolor=ec, lw=2.2, ls="--" if i == 5 else "-", zorder=5))
        pct = f"{100*r[i]:.1f}%".replace(".", ",")
        ax.text(x, y, f"{nomes[i]}\n{pct}", ha="center", va="center", fontsize=8.8 if i != 2 else 9.6, fontweight="bold", color=tc, zorder=6)

    ax.set_title("Importância estrutural em uma rede de 6 páginas", fontweight="bold", color=PAL["azul"], pad=6)
    salvar_webp(fig, "fig_grafo_web")


def fig_embeddings_pca() -> None:
    rotulos = [
        "SVD", "Matriz invertível", "Matriz singular",
        "Carro econômico", "Transporte público", "Oficina mecânica",
        "SQL relacional", "Banco central", "Índice B-tree",
        "Arquitetura RAG", "Norma ISO 27001", "Protocolo HTTP",
    ]
    temas = [
        "Álgebra Linear", "Álgebra Linear", "Álgebra Linear",
        "Mobilidade", "Mobilidade", "Mobilidade",
        "Dados e Finanças", "Dados e Finanças", "Dados e Finanças",
        "IA e Protocolos", "IA e Protocolos", "IA e Protocolos",
    ]
    docs = [
        "A decomposição em valores singulares fatora matrizes retangulares em bases ortonormais e valores singulares não negativos.",
        "Uma matriz quadrada é invertível quando possui determinante diferente de zero e posto completo.",
        "Matrizes singulares possuem determinante nulo, colunas linearmente dependentes e núcleo não trivial.",
        "O carro econômico consome pouca gasolina durante viagens longas na estrada asfaltada.",
        "O transporte público urbano reduz congestionamentos e emissões de poluentes nas metrópoles.",
        "A oficina mecânica realiza revisão de freios, troca de óleo e alinhamento automotivo.",
        "Um banco de dados relacional armazena tabelas estruturadas e executa consultas SQL com transações ACID.",
        "O banco central define a taxa básica de juros e regula instituições financeiras e crédito bancário.",
        "Índices B-tree aceleram buscas exatas por chave primária em sistemas gerenciadores de banco de dados.",
        "Sistemas de geração aumentada por recuperação buscam trechos relevantes antes de formular respostas com modelos de linguagem.",
        "A norma técnica ISO27001 estabelece requisitos auditáveis para sistemas de gestão de segurança da informação.",
        "O protocolo HTTP definido na RFC9110 padroniza requisições, respostas e códigos de estado na Web.",
    ]
    cod, meta = criar_codificador_fastembed(modelo=MODELO_PADRAO, cache_dir=RAIZ / ".cache_embeddings" / "models", apenas_local=True)
    D_emb, _ = codificar_com_cache(docs, cod, meta, cache_dir=RAIZ / ".cache_embeddings" / "vetores_p7")
    D_hat = normalizar_colunas(D_emb)
    q1 = cod(["veículo com baixo gasto de combustível na rodovia"])[:, 0]
    q2 = cod(["fatoração de tabelas numéricas retangulares"])[:, 0]
    coords, var_exp = projetar_pca_2d(np.column_stack([D_hat, q1 / np.linalg.norm(q1), q2 / np.linalg.norm(q2)]))

    cores = {"Álgebra Linear": PAL["azul"], "Mobilidade": PAL["verde"], "Dados e Finanças": PAL["ocre"], "IA e Protocolos": PAL["roxo"]}
    fig, ax = plt.subplots(figsize=(8.6, 5.0))
    for tema in dict.fromkeys(temas):
        idxs = [i for i, t in enumerate(temas) if t == tema]
        ax.scatter(coords[0, idxs], coords[1, idxs], s=125, label=tema, color=cores[tema], edgecolors="white", lw=1.3, zorder=4)

    ax.scatter(coords[0, 12], coords[1, 12], marker="*", s=310, color=PAL["verde"], edgecolors=PAL["tinta"], lw=1.0, zorder=6)
    ax.scatter(coords[0, 13], coords[1, 13], marker="*", s=310, color=PAL["azul"], edgecolors=PAL["tinta"], lw=1.0, zorder=6)

    offsets = {
        0: (-12, -24, "right"), 1: (0, 16, "center"), 2: (14, -4, "left"),
        3: (15, 4, "left"), 4: (15, -2, "left"), 5: (0, -22, "center"),
        6: (15, 4, "left"), 7: (-16, 18, "right"), 8: (0, -22, "center"),
        9: (14, 14, "left"), 10: (-14, 2, "right"), 11: (-14, -4, "right"),
    }
    for i, rot in enumerate(rotulos):
        dx, dy, ha = offsets[i]
        ax.annotate(rot, (coords[0, i], coords[1, i]), xytext=(dx, dy), textcoords="offset points",
                    fontsize=9.2, color=PAL["tinta"], ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color=PAL["grade"], lw=0.9), zorder=5)

    ax.annotate("Consulta: “veículo econômico...”", (coords[0, 12], coords[1, 12]), xytext=(20, 22), textcoords="offset points",
                fontsize=9.3, fontweight="bold", color=PAL["verde"], ha="left",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="#EAF3EE", edgecolor=PAL["verde"], lw=0.9),
                arrowprops=dict(arrowstyle="->", color=PAL["verde"], lw=1.2), zorder=7)
    ax.annotate("Consulta: “fatoração retangular...”", (coords[0, 13], coords[1, 13]), xytext=(-12, -28), textcoords="offset points",
                fontsize=9.3, fontweight="bold", color=PAL["azul"], ha="center",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="#EEF3F8", edgecolor=PAL["azul"], lw=0.9),
                arrowprops=dict(arrowstyle="->", color=PAL["azul"], lw=1.2), zorder=7)

    ax.set_xlim(float(coords[0].min()) - 0.28, float(coords[0].max()) + 0.36)
    ax.set_ylim(float(coords[1].min()) - 0.24, float(coords[1].max()) + 0.28)
    ax.grid(True, color=PAL["grade"], linestyle="--", alpha=0.8)
    despine(ax)
    ax.set_xlabel("Componente principal 1")
    ax.set_ylabel("Componente principal 2")
    ax.set_title(r"Vizinhanças semânticas em embeddings ($\mathbb{R}^{384} \to \mathbb{R}^2$)", fontweight="bold", color=PAL["azul"], pad=10)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=4, frameon=False, fontsize=9.5)
    salvar_webp(fig, "fig_embeddings_pca")


def fig_comparacao_final() -> None:
    dados = json.loads((RAIZ / "resultados" / "p9" / "resumo_experimento.json").read_text(encoding="utf-8"))
    mt = dados["metricas_test"]
    metodos = ["M1_BoW", "M2_TFIDF", "M3_LSI_k16", "M4_Embeddings"]
    nomes = ["Bag of Words", "TF-IDF", "LSI (posto 16)", "Embeddings"]

    fig, ax = plt.subplots(figsize=(7.8, 3.9))
    x = np.arange(4)
    w = 0.25
    for off, k, lab, col in [
        (-w, "P@1", "Precisão no topo (P@1)", PAL["azul"]),
        (0.0, "MRR@5", "Posição recíproca (MRR@5)", PAL["ocre"]),
        (w, "NDCG@5", "Qualidade do ranking (NDCG@5)", PAL["verde"]),
    ]:
        vals = [mt[m][k] for m in metodos]
        bs = ax.bar(x + off, vals, w, label=lab, color=col, edgecolor=PAL["bg"])
        for b, v in zip(bs, vals):
            ax.text(b.get_x() + b.get_width()/2, v + 0.015, f"{v:.2f}".replace(".", ","),
                    ha="center", fontsize=9.0, fontweight="bold", color=col)
    ax.set_xticks(x, nomes, fontsize=10.5)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("Pontuação média (18 consultas de teste)")
    ax.set_title("Evolução comparativa dos métodos de recuperação", fontweight="bold", color=PAL["azul"], pad=24)
    ax.grid(axis="y", color=PAL["grade"], linestyle="--")
    ax.set_axisbelow(True)
    despine(ax)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=3, fontsize=9.0)
    salvar_webp(fig, "fig_comparacao_final")


def main() -> None:
    print("Gerando figuras limpas para slides em:", OUT)
    fig_matriz_A()
    fig_ranking_tfidf()
    fig_gram()
    fig_imagens_reais()
    fig_recomendacao()
    fig_grafo_web()
    fig_embeddings_pca()
    fig_comparacao_final()
    print("Concluído.")


if __name__ == "__main__":
    main()
