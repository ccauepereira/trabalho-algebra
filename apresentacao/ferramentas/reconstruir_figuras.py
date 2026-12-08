"""Reconstrução editorial em alta resolução (PNG 300 DPI + SVG + PDF) das figuras científicas REC-*.

Preserva integralmente os dados científicos reais de P0–P9 (sem fabricar resultados)
e aplica a identidade visual acadêmica aprovada:
  - Fundo editorial branco puro (#FFFFFF) ou marfim sutil (#FAF8F4)
  - Azul Prússia (#1B3A5C) para documentos/estruturas
  - Ocre Terracota (#C2591A) para consulta/destaque/transformação
  - Verde Sálvia (#2D6A4F) para embeddings/evidência válida
  - Grafite Profundo (#1E242B) para tipografia e eixos
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Arc, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.vetores import (
    cosseno,
    escores_cosseno,
    matriz_termo_documento,
    norma,
    ranking_lexical,
    vetorizar,
    vocabulario,
)
from src.tfidf import (
    normalizar_colunas,
    pesos_idf,
    ponderar_consulta,
    ponderar_matriz,
    ranking_tfidf,
)
from src.gram import matriz_gram_documentos, matriz_similaridade_cosseno
from src.pagerank import (
    matriz_adjacencia_de_arestas,
    matriz_google,
    matriz_transicao,
    pagerank_potencia,
)
from src.svd import (
    aproximacao_posto_k,
    decompor_svd,
    energia_espectral_acumulada,
    erro_frobenius_teorico,
    parametros_svd_truncada,
)
from src.lsi import construir_indice_lsi, ranking_lsi
from src.embeddings import (
    MODELO_PADRAO,
    criar_codificador_fastembed,
    codificar_com_cache,
    projetar_pca_2d,
)
from src.rag import (
    carregar_colecao_manifesto,
    executar_rag,
    indexar_trechos,
    segmentar_documentos,
)

OUT_DIR = RAIZ / "apresentacao" / "assets" / "reconstruir"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PALETA = {
    "marfim": "#FAF8F4",
    "branco": "#FFFFFF",
    "tinta": "#1E242B",
    "azul": "#1B3A5C",
    "azul_claro": "#4A6FA5",
    "ocre": "#C2591A",
    "ocre_claro": "#E39B6D",
    "verde": "#2D6A4F",
    "verde_claro": "#74A892",
    "ardosia": "#64707D",
    "areia": "#EAE6DF",
    "grade": "#D8D3C8",
    "roxo": "#5E4B8B",
}

CMAP_PRUSSIA = LinearSegmentedColormap.from_list(
    "prussia_editorial", ["#FAF8F4", "#C8D6E5", "#5B82AA", "#1B3A5C"]
)
CMAP_DIV = LinearSegmentedColormap.from_list(
    "editorial_div", ["#C2591A", "#FAF8F4", "#1B3A5C"]
)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Liberation Serif", "Times New Roman"],
    "mathtext.fontset": "cm",
    "figure.facecolor": PALETA["branco"],
    "axes.facecolor": PALETA["branco"],
    "axes.edgecolor": PALETA["ardosia"],
    "axes.linewidth": 0.9,
    "axes.labelcolor": PALETA["tinta"],
    "xtick.color": PALETA["tinta"],
    "ytick.color": PALETA["tinta"],
    "text.color": PALETA["tinta"],
    "axes.titlesize": 12.5,
    "axes.labelsize": 11.0,
    "xtick.labelsize": 9.8,
    "ytick.labelsize": 9.8,
    "legend.fontsize": 9.5,
    "svg.fonttype": "none",
})


def salvar(fig: plt.Figure, nome_base: str) -> None:
    """Exporta figura em PNG (300 DPI), SVG e PDF vetorial."""
    for ext in ("png", "svg", "pdf"):
        destino = OUT_DIR / f"{nome_base}.{ext}"
        kwargs = {"bbox_inches": "tight", "facecolor": fig.get_facecolor()}
        if ext == "png":
            kwargs["dpi"] = 300
        fig.savefig(destino, **kwargs)
    plt.close(fig)
    print(f"  [OK] {nome_base}.{{png,svg,pdf}}")


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


# ---------------------------------------------------------------------------
# REC-02: Matriz termo-documento A (P1) + consulta q
# ---------------------------------------------------------------------------
def gerar_rec02() -> None:
    docs = [
        "matemática matemática matemática computação computação",
        "matemática computação computação",
        "futebol futebol futebol futebol",
    ]
    termos = vocabulario(docs)
    A = matriz_termo_documento(docs, termos)
    q = vetorizar("matemática computação", termos)

    fig, (axA, axQ) = plt.subplots(
        1, 2, figsize=(7.6, 3.8), gridspec_kw={"width_ratios": [3.2, 1.15], "wspace": 0.25}
    )
    imA = axA.imshow(A, cmap=CMAP_PRUSSIA, vmin=0, vmax=4, aspect="auto")
    axA.set_xticks(range(3), [r"$\mathbf{d}_1$", r"$\mathbf{d}_2$", r"$\mathbf{d}_3$"], fontsize=11.5)
    axA.set_yticks(range(3), termos, fontsize=11)
    axA.set_title(r"Matriz termo-documento $A \in \mathbb{R}^{3\times 3}$", fontweight="bold", pad=10)
    for i in range(3):
        for j in range(3):
            v = int(A[i, j])
            cor = "white" if v >= 3 else PALETA["tinta"]
            axA.text(j, i, str(v), ha="center", va="center", fontsize=14, fontweight="bold", color=cor)

    cmap_q = LinearSegmentedColormap.from_list("ocre_q", ["#FAF8F4", "#E6B38E", "#C2591A"])
    axQ.imshow(q[:, None], cmap=cmap_q, vmin=0, vmax=1.5, aspect="auto")
    axQ.set_xticks([0], [r"$\mathbf{q}$"], fontsize=12)
    axQ.set_yticks(range(3), ["", "", ""])
    axQ.set_title("Consulta", fontweight="bold", color=PALETA["ocre"], pad=10)
    for i in range(3):
        v = int(q[i])
        cor = "white" if v >= 1 else PALETA["ardosia"]
        axQ.text(0, i, str(v), ha="center", va="center", fontsize=14, fontweight="bold", color=cor)

    for ax in (axA, axQ):
        ax.set_xticks(np.arange(-0.5, ax.get_xlim()[1], 1), minor=True)
        ax.set_yticks(np.arange(-0.5, 3, 1), minor=True)
        ax.grid(which="minor", color="white", linewidth=2.2)
        ax.tick_params(which="minor", bottom=False, left=False)

    fig.subplots_adjust(bottom=0.14)
    fig.text(
        0.5, 0.02,
        "Linhas = termos do vocabulário ordenado   |   Colunas = documentos   |   Consulta: “matemática computação”",
        ha="center", fontsize=9.2, color=PALETA["ardosia"],
    )
    salvar(fig, "REC-02_matriz_termo_documento")


# ---------------------------------------------------------------------------
# REC-04 (PRIORITÁRIA): Transformação diagonal TF-IDF em R^2
# ---------------------------------------------------------------------------
def gerar_rec04() -> None:
    w_2d = np.array([1.0, 2.5])
    q_2d = np.array([1.0, 1.0])
    da_2d = np.array([3.0, 1.0])
    db_2d = np.array([1.0, 4.0])

    Dq = ponderar_consulta(q_2d, w_2d)
    Dda = ponderar_consulta(da_2d, w_2d)
    Ddb = ponderar_consulta(db_2d, w_2d)

    def ang(u: np.ndarray, v: np.ndarray) -> float:
        return float(np.rad2deg(np.arccos(cosseno(u, v))))

    ang_a0, ang_b0 = ang(q_2d, da_2d), ang(q_2d, db_2d)
    ang_a1, ang_b1 = ang(Dq, Dda), ang(Dq, Ddb)

    fig = plt.figure(figsize=(11.4, 4.7))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 0.36, 1.0], wspace=0.18)
    ax0 = fig.add_subplot(gs[0])
    axm = fig.add_subplot(gs[1])
    ax1 = fig.add_subplot(gs[2])

    def desenhar_painel(
        ax: plt.Axes,
        titulo: str,
        vq: np.ndarray,
        va: np.ndarray,
        vb: np.ndarray,
        ang_a: float,
        ang_b: float,
        xlim: tuple[float, float],
        ylim: tuple[float, float],
        r_arc_a: float,
        r_arc_b: float,
        destaque_vencedor: str,
        pos_rotulos: dict[str, tuple[float, float]],
    ) -> None:
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.grid(True, color=PALETA["grade"], linestyle="--", linewidth=0.65, alpha=0.8)
        ax.axhline(0, color=PALETA["ardosia"], linewidth=0.9)
        ax.axvline(0, color=PALETA["ardosia"], linewidth=0.9)
        despine(ax)

        # Arcos dos ângulos
        th_q = np.rad2deg(np.arctan2(vq[1], vq[0]))
        th_a = np.rad2deg(np.arctan2(va[1], va[0]))
        th_b = np.rad2deg(np.arctan2(vb[1], vb[0]))

        arc_a = Arc(
            (0, 0), 2 * r_arc_a, 2 * r_arc_a, angle=0,
            theta1=min(th_a, th_q), theta2=max(th_a, th_q),
            color=PALETA["azul"], lw=1.6, ls="-", zorder=2,
        )
        arc_b = Arc(
            (0, 0), 2 * r_arc_b, 2 * r_arc_b, angle=0,
            theta1=min(th_q, th_b), theta2=max(th_q, th_b),
            color=PALETA["verde"], lw=1.8, ls="-", zorder=2,
        )
        ax.add_patch(arc_a)
        ax.add_patch(arc_b)

        # Vetores
        itens = [
            (va, PALETA["azul"], 2.3, r"$\mathbf{d}_a$" + f"\n(termo comum)\n$\\theta_a = {ang_a:.1f}^\\circ$", "da"),
            (vb, PALETA["verde"], 2.5 if destaque_vencedor == "b" else 2.2,
             r"$\mathbf{d}_b$" + f"\n(termo raro)\n$\\theta_b = {ang_b:.1f}^\\circ$", "db"),
            (vq, PALETA["ocre"], 2.6, r"$\mathbf{q}$ (consulta)", "q"),
        ]
        for vec, cor, lw, texto, chave in itens:
            seta = FancyArrowPatch(
                (0, 0), (vec[0], vec[1]),
                arrowstyle="-|>,head_length=7.5,head_width=4.2",
                color=cor, lw=lw, zorder=4, shrinkA=0, shrinkB=0,
            )
            ax.add_patch(seta)
            lx, ly = pos_rotulos[chave]
            peso = "bold" if (chave == "q" or (chave == "da" and destaque_vencedor == "a") or (chave == "db" and destaque_vencedor == "b")) else "normal"
            ax.text(
                lx, ly, texto, color=cor, fontsize=9.5, fontweight=peso,
                va="center", ha="left",
                bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETA["branco"], edgecolor="none", alpha=0.88),
                zorder=5,
            )

        ax.set_title(titulo, fontweight="bold", pad=10, color=PALETA["tinta"])
        ax.set_xlabel("Eixo 1 — termo comum ($w_1 = 1{,}0$)", fontsize=9.8)
        ax.set_ylabel("Eixo 2 — termo raro ($w_2 = 2{,}5$)", fontsize=9.8)

    desenhar_painel(
        ax0,
        "Antes: espaço BoW original",
        q_2d, da_2d, db_2d, ang_a0, ang_b0,
        xlim=(-0.15, 4.7), ylim=(-0.2, 5.15),
        r_arc_a=1.15, r_arc_b=1.45,
        destaque_vencedor="a",
        pos_rotulos={"q": (1.16, 1.02), "da": (3.12, 0.95), "db": (1.16, 3.85)},
    )
    ax0.text(
        3.55, 4.65, "Vence $\\mathbf{d}_a$\n($26{,}6^\\circ < 31{,}0^\\circ$)",
        fontsize=9.2, fontweight="bold", color=PALETA["azul"], ha="center", va="top",
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETA["marfim"], edgecolor=PALETA["azul"], lw=1.0),
    )

    desenhar_painel(
        ax1,
        r"Depois: $T(\mathbf{v}) = D\mathbf{v}$ (eixo 2 esticado $2{,}5\times$)",
        Dq, Dda, Ddb, ang_a1, ang_b1,
        xlim=(-0.15, 4.7), ylim=(-0.4, 11.8),
        r_arc_a=1.35, r_arc_b=2.15,
        destaque_vencedor="b",
        pos_rotulos={"q": (1.16, 2.45), "da": (3.12, 2.25), "db": (1.16, 8.75)},
    )
    ax1.text(
        3.48, 11.1, "Inversão: vence $\\mathbf{d}_b$\n($16{,}1^\\circ < 28{,}4^\\circ$)",
        fontsize=9.2, fontweight="bold", color=PALETA["verde"], ha="center", va="top",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#EEF6F2", edgecolor=PALETA["verde"], lw=1.1),
    )

    # Painel central com seta da transformação linear (sem colidir com eixos!)
    axm.axis("off")
    axm.set_xlim(0, 1)
    axm.set_ylim(0, 1)
    seta_mid = FancyArrowPatch(
        (0.06, 0.52), (0.94, 0.52),
        arrowstyle="-|>,head_length=8,head_width=4.5",
        lw=2.2, color=PALETA["ocre"], zorder=4,
    )
    axm.add_patch(seta_mid)
    axm.text(
        0.5, 0.60,
        r"$D = \mathrm{diag}(1{,}0;\; 2{,}5)$",
        ha="center", va="bottom", fontsize=10.2, color=PALETA["ocre"], fontweight="bold",
    )
    axm.text(
        0.5, 0.44,
        "Linear e invertível,\nmas altera ângulos",
        ha="center", va="top", fontsize=8.6, color=PALETA["ardosia"], style="italic",
    )

    fig.subplots_adjust(left=0.07, right=0.98, top=0.90, bottom=0.14)
    salvar(fig, "REC-04_tfidf_vetores_diagonal")


# ---------------------------------------------------------------------------
# REC-04b: Ranking BoW vs TF-IDF harmonizado (Slide 11 piloto)
# ---------------------------------------------------------------------------
def gerar_rec04b() -> None:
    documentos = [
        "dados dados dados",
        "rede protocolo",
        "dados tabela",
        "dados arquivo",
    ]
    rotulos = [
        "D1\n“dados dados\ndados”",
        "D2\n“rede\nprotocolo”",
        "D3\n“dados\ntabela”",
        "D4\n“dados\narquivo”",
    ]
    termos = vocabulario(documentos)
    A = matriz_termo_documento(documentos, termos)
    w = pesos_idf(A)
    B = ponderar_matriz(A, w)
    q = vetorizar("dados rede", termos)
    q_tfidf = ponderar_consulta(q, w)

    s_bow = escores_cosseno(A, q)
    s_tfidf = escores_cosseno(B, q_tfidf)

    fig, ax = plt.subplots(figsize=(6.8, 3.85))
    x = np.arange(len(documentos))
    larg = 0.36
    b1 = ax.bar(x - larg / 2, s_bow, larg, label="M1: BoW + cosseno", color=PALETA["azul"], edgecolor="white")
    b2 = ax.bar(x + larg / 2, s_tfidf, larg, label="M2: TF-IDF + cosseno", color=PALETA["ocre"], edgecolor="white")

    for barras, cor in [(b1, PALETA["azul"]), (b2, PALETA["ocre"])]:
        for b in barras:
            h = b.get_height()
            ax.text(
                b.get_x() + b.get_width() / 2, h + 0.016, f"{h:.3f}".replace(".", ","),
                ha="center", va="bottom", fontsize=9.3, fontweight="bold", color=cor,
            )

    # Anotação da inversão no D2 (sem sobrepor legenda nem número 0,500 de D4)
    ax.annotate(
        "Inversão do ranking:\nD2 sobe de 2º para 1º\n(termo raro “rede”)",
        xy=(1 + larg / 2 + 0.08, s_tfidf[1] + 0.015),
        xytext=(2.05, 0.65),
        fontsize=8.8, fontweight="bold", color=PALETA["ocre"],
        arrowprops=dict(arrowstyle="->", color=PALETA["ocre"], lw=1.4, connectionstyle="arc3,rad=-0.10"),
        bbox=dict(boxstyle="round,pad=0.30", facecolor=PALETA["marfim"], edgecolor=PALETA["ocre"], lw=0.95),
    )

    ax.set_xticks(x, rotulos, fontsize=9.3)
    ax.set_ylim(0, 0.90)
    ax.set_ylabel("Similaridade do cosseno")
    ax.set_title("Alteração real do ranking — consulta “dados rede”", fontweight="bold", pad=24)
    ax.grid(axis="y", color=PALETA["grade"], linestyle="--", alpha=0.8)
    ax.set_axisbelow(True)
    despine(ax)
    ax.legend(
        frameon=True, facecolor=PALETA["branco"], edgecolor=PALETA["grade"],
        loc="upper center", bbox_to_anchor=(0.5, 1.08), ncol=2, fontsize=9.3,
    )
    fig.tight_layout()
    salvar(fig, "REC-04b_tfidf_rankings_comparacao")


# ---------------------------------------------------------------------------
# REC-05: Matriz de Gram A^T * A = G e C = A_hat^T A_hat
# ---------------------------------------------------------------------------
def gerar_rec05() -> None:
    docs = [
        "matemática matemática matemática computação computação",
        "matemática computação computação",
        "futebol futebol futebol futebol",
    ]
    termos = vocabulario(docs)
    A = matriz_termo_documento(docs, termos)
    G = matriz_gram_documentos(A)
    C = matriz_similaridade_cosseno(A)

    fig = plt.figure(figsize=(13.6, 3.9))
    gs = fig.add_gridspec(1, 7, width_ratios=[1, 0.36, 1, 0.34, 1, 0.44, 1.05], wspace=0.22)
    axes = [fig.add_subplot(gs[i]) for i in range(7)]

    def plot_mat(ax, M, titulo, xlabels, ylabels, fmt="{:.0f}", vmax=None, highlight=None, cmap=CMAP_PRUSSIA):
        vm = vmax if vmax is not None else float(np.max(M))
        ax.imshow(M, cmap=cmap, vmin=0, vmax=vm, aspect="equal")
        ax.set_xticks(range(M.shape[1]), xlabels, fontsize=9.8)
        ax.set_yticks(range(M.shape[0]), ylabels, fontsize=9.5)
        ax.set_title(titulo, fontweight="bold", pad=8, fontsize=11.0)
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                val = M[i, j]
                cor = "white" if val > 0.62 * vm else PALETA["tinta"]
                txt = fmt.format(val).replace(".", ",")
                ax.text(j, i, txt, ha="center", va="center", fontsize=11.5, fontweight="bold", color=cor)
        if highlight:
            for (r, c) in highlight:
                rect = mpatches.Rectangle((c - 0.48, r - 0.48), 0.96, 0.96, fill=False, edgecolor=PALETA["ocre"], lw=2.4)
                ax.add_patch(rect)

    plot_mat(axes[0], A.T, r"$A^T$", ["comp.", "fut.", "mat."], ["D1", "D2", "D3"], vmax=4, highlight=[(0, 0), (0, 1), (0, 2)])
    axes[1].axis("off")
    axes[1].text(0.28, 0.5, r"$\times$", ha="center", va="center", fontsize=22, color=PALETA["tinta"])

    plot_mat(axes[2], A, r"$A$", ["D1", "D2", "D3"], ["comp.", "fut.", "mat."], vmax=4, highlight=[(0, 1), (1, 1), (2, 1)])
    axes[3].axis("off")
    axes[3].text(0.32, 0.5, r"$=$", ha="center", va="center", fontsize=22, color=PALETA["tinta"])

    plot_mat(axes[4], G, r"$G = A^T A$", ["D1", "D2", "D3"], ["D1", "D2", "D3"], vmax=16, highlight=[(0, 1), (1, 0)])
    axes[5].axis("off")
    axes[5].annotate("", xy=(0.72, 0.5), xytext=(0.08, 0.5), arrowprops=dict(arrowstyle="-|>", lw=1.8, color=PALETA["verde"]))
    axes[5].text(0.38, 0.62, "norm.\nL2", ha="center", va="bottom", fontsize=8.5, color=PALETA["verde"], fontweight="bold")

    cmap_g = LinearSegmentedColormap.from_list("verde_c", ["#FAF8F4", "#B7D7C8", "#2D6A4F"])
    plot_mat(axes[6], C, r"$C = \hat{A}^T \hat{A}$ (cossenos)", ["D1", "D2", "D3"], ["D1", "D2", "D3"], fmt="{:.2f}", vmax=1.0, cmap=cmap_g)

    fig.suptitle(
        r"Exemplo P1: $G_{12} = G_{21} = \mathbf{d}_1^T \mathbf{d}_2 = 2\cdot 2 + 0\cdot 0 + 3\cdot 1 = 7$   |   $\mathrm{sim}(\mathbf{d}_1,\mathbf{d}_2) = 0{,}87$",
        y=1.02, fontsize=11.0, color=PALETA["ocre"], fontweight="bold",
    )
    salvar(fig, "REC-05_gram_multiplicacao")


# ---------------------------------------------------------------------------
# REC-06 (PRIORITÁRIA): Grafo PageRank (setas 100% visíveis!) + Convergência/Ranking
# ---------------------------------------------------------------------------
def gerar_rec06() -> None:
    nomes_nos = ["P1\nPortal", "P2\nArtigos", "P3\nBiblioteca", "P4\nLab.", "P5\nTutoriais", "P6*\nPDF"]
    rotulos = ["P1", "P2", "P3", "P4", "P5", "P6*"]
    arestas = [
        (0, 1), (0, 2),
        (1, 2), (1, 3),
        (2, 0), (2, 3), (2, 4),
        (3, 2), (3, 4), (3, 5),
        (4, 2),
    ]
    W = matriz_adjacencia_de_arestas(6, arestas)
    P = matriz_transicao(W)
    M = matriz_google(P, alpha=0.85)
    r_pot, historico, _ = pagerank_potencia(M, tol=1e-12, max_iter=500)
    hist_arr = np.array(historico)

    fig = plt.figure(figsize=(13.2, 4.9))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.35, 1.05, 0.95], wspace=0.28)
    ax_g = fig.add_subplot(gs[0])
    ax_c = fig.add_subplot(gs[1])
    ax_r = fig.add_subplot(gs[2])

    # --- Painel 1: Grafo direcionado com raios reais em coordenadas de dados ---
    pos = {
        0: (-1.45, 0.55),
        1: (-0.55, 1.35),
        2: (0.05, 0.02),
        3: (1.28, 0.92),
        4: (1.02, -1.05),
        5: (2.28, 0.18),
    }
    # Raio em unidades de dados proporcional ao PageRank (com folga para texto legível)
    raios = {i: 0.30 + 0.56 * r_pot[i] for i in range(6)}

    ax_g.set_xlim(-2.15, 2.95)
    ax_g.set_ylim(-1.95, 1.92)
    ax_g.set_aspect("equal")
    ax_g.axis("off")

    # Desenhar arestas parando EXATAMENTE na borda externa de cada círculo (+ margem 0.04)
    for u, v in arestas:
        p1 = np.array(pos[u], dtype=float)
        p2 = np.array(pos[v], dtype=float)
        vec = p2 - p1
        dist = float(np.linalg.norm(vec))
        dir_uv = vec / dist
        # Desloca pontos inicial e final até a borda dos círculos
        bidir = (v, u) in arestas
        rad = 0.22 if bidir else 0.08
        # Pequeno desvio perpendicular no início/fim para curvas bidirecionais não se tocarem
        perp = np.array([-dir_uv[1], dir_uv[0]])
        off = 0.05 * perp if bidir else np.zeros(2)
        ini = p1 + dir_uv * (raios[u] + 0.02) + off
        fim = p2 - dir_uv * (raios[v] + 0.045) + off

        cor_seta = PALETA["ocre"] if v == 2 else PALETA["ardosia"]
        lw_seta = 1.9 if v == 2 else 1.25
        z_seta = 3 if v == 2 else 2
        seta = FancyArrowPatch(
            tuple(ini), tuple(fim),
            connectionstyle=f"arc3,rad={rad}",
            arrowstyle="-|>,head_length=7.0,head_width=4.0",
            color=cor_seta, lw=lw_seta, zorder=z_seta,
            shrinkA=0, shrinkB=0,
        )
        ax_g.add_patch(seta)

    # Desenhar nós
    for i in range(6):
        x, y = pos[i]
        if i == 2:
            fc, ec, tc = PALETA["ocre"], "#8C3B0C", "white"
        elif i == 5:
            fc, ec, tc = PALETA["marfim"], PALETA["ardosia"], PALETA["tinta"]
        else:
            fc, ec, tc = PALETA["azul"], "#10253B", "white"
        circ = mpatches.Circle(
            (x, y), radius=raios[i], facecolor=fc, edgecolor=ec,
            linewidth=2.0, linestyle="--" if i == 5 else "-", zorder=5,
        )
        ax_g.add_patch(circ)
        val_fmt = f"{r_pot[i]:.3f}".replace(".", ",")
        ax_g.text(
            x, y, f"{nomes_nos[i]}\n{val_fmt}",
            ha="center", va="center", fontsize=7.5 if i != 2 else 8.2,
            fontweight="bold", color=tc, zorder=6,
        )

    ax_g.set_title("Grafo de 6 páginas ($P6^*$ = sem saída)", fontweight="bold", pad=8)
    ax_g.text(
        0.4, -1.78, "Setas em ocre: links convergindo para P3 (líder)",
        ha="center", fontsize=8.5, color=PALETA["ocre"], style="italic",
    )

    # --- Painel 2: Convergência da iteração de potência (P3 em OCRE consistente!) ---
    cores_linhas = {
        0: "#4A6FA5",
        1: "#7B98BA",
        2: PALETA["ocre"],
        3: PALETA["azul"],
        4: PALETA["verde"],
        5: PALETA["ardosia"],
    }
    passos = 16
    for i in range(6):
        lw = 2.6 if i == 2 else 1.45
        ls = "--" if i == 5 else "-"
        ax_c.plot(
            range(passos), hist_arr[:passos, i],
            marker="o" if i == 2 else None, markersize=4.0,
            lw=lw, ls=ls, color=cores_linhas[i], label=rotulos[i],
            zorder=5 if i == 2 else 3,
        )
    ax_c.set_title(r"Convergência: $\mathbf{r}^{(k+1)} = M\mathbf{r}^{(k)}$", fontweight="bold", pad=8)
    ax_c.set_xlabel("Iteração $k$")
    ax_c.set_ylabel(r"Probabilidade $r_i^{(k)}$")
    ax_c.set_ylim(0.05, 0.43)
    ax_c.grid(True, color=PALETA["grade"], linestyle="--", alpha=0.8)
    despine(ax_c)
    ax_c.legend(
        ncol=3, fontsize=8.4, frameon=True,
        facecolor=PALETA["branco"], edgecolor=PALETA["grade"],
        loc="center right", bbox_to_anchor=(0.99, 0.57),
    )

    # --- Painel 3: Ranking estacionário (P3 em OCRE consistente!) ---
    ordem = np.argsort(-r_pot)
    y_pos = np.arange(6)
    vals = [r_pot[i] for i in ordem][::-1]
    labs = [rotulos[i] for i in ordem][::-1]
    cols = [PALETA["ocre"] if i == 2 else (PALETA["ardosia"] if i == 5 else PALETA["azul"]) for i in ordem][::-1]

    barras = ax_r.barh(y_pos, vals, color=cols, height=0.62, edgecolor="white")
    for b, val, col in zip(barras, vals, cols):
        ax_r.text(
            val + 0.008, b.get_y() + b.get_height() / 2,
            f"{val:.4f}".replace(".", ","), va="center", ha="left",
            fontsize=9.2, fontweight="bold" if col == PALETA["ocre"] else "normal",
            color=col,
        )
    ax_r.set_yticks(y_pos, labs, fontsize=10.0)
    ax_r.set_xlim(0, 0.43)
    ax_r.set_xlabel("PageRank estacionário")
    ax_r.set_title(r"Autovetor $M\mathbf{r}=\mathbf{r}$ ($\alpha=0{,}85$)", fontweight="bold", pad=8)
    ax_r.grid(axis="x", color=PALETA["grade"], linestyle="--", alpha=0.8)
    ax_r.set_axisbelow(True)
    despine(ax_r)

    salvar(fig, "REC-06_pagerank_unificado")


# ---------------------------------------------------------------------------
# REC-07 (PRIORITÁRIA): Decomposição SVD proporcional + truncamento k
# ---------------------------------------------------------------------------
def gerar_rec07() -> None:
    docs_lsi = [
        "carro motor estrada combustível viagem",
        "automóvel motor estrada combustível oficina",
        "carro automóvel oficina motor mecânico",
        "rede protocolo pacote roteador conexão",
        "protocolo internet pacote latência roteador",
        "rede roteador latência conexão transmissão",
        "banco dados relacional tabela consulta sql",
        "banco juros conta crédito agência dinheiro",
    ]
    termos = vocabulario(docs_lsi)
    A = matriz_termo_documento(docs_lsi, termos)
    B = ponderar_matriz(A, pesos_idf(A))
    U, sigma, Vt = decompor_svd(B, completa=False)
    m, n = B.shape  # 27 x 8
    r = len(sigma)  # 8
    k = 3

    fig = plt.figure(figsize=(12.2, 5.2))
    ax = fig.add_axes([0.03, 0.08, 0.94, 0.80])
    ax.axis("off")

    # Escala proporcional em unidades de célula
    escala = 0.145
    h_m = m * escala  # 27 * 0.145 = 3.915
    w_n = n * escala  # 8 * 0.145 = 1.16
    w_r = r * escala  # 8 * 0.145 = 1.16
    w_k = k * escala

    y_top = 4.35
    y_bot_m = y_top - h_m
    y_bot_r = y_top - w_r

    def desenhar_matriz_bloco(M, x0, y0, w, h, cmap, vmax, vmin, titulo, subtitulo, corte_col=None, corte_row=None):
        # Imagem da matriz real
        ax.imshow(M, cmap=cmap, vmin=vmin, vmax=vmax, extent=[x0, x0 + w, y0, y0 + h], aspect="auto", zorder=2)
        # Borda externa
        ax.add_patch(mpatches.Rectangle((x0, y0), w, h, fill=False, edgecolor=PALETA["tinta"], lw=1.2, zorder=4))
        # Regiões descartadas (acinzentadas) e caixa ocre da região k retida
        if corte_col is not None and corte_row is None:
            dx = corte_col * escala
            ax.add_patch(mpatches.Rectangle((x0 + dx, y0), w - dx, h, facecolor="#FAF8F4", alpha=0.68, edgecolor="none", zorder=3))
            ax.add_patch(mpatches.Rectangle((x0, y0), dx, h, fill=False, edgecolor=PALETA["ocre"], lw=2.4, zorder=5))
            ax.plot([x0 + dx, x0 + dx], [y0 - 0.1, y0 + h + 0.1], color=PALETA["ocre"], ls="--", lw=1.6, zorder=6)
        elif corte_col is not None and corte_row is not None:
            dx = corte_col * escala
            dy = corte_row * escala
            # Descartado: tudo fora do canto superior esquerdo k x k
            ax.add_patch(mpatches.Rectangle((x0 + dx, y0), w - dx, h, facecolor="#FAF8F4", alpha=0.68, edgecolor="none", zorder=3))
            ax.add_patch(mpatches.Rectangle((x0, y0), dx, h - dy, facecolor="#FAF8F4", alpha=0.68, edgecolor="none", zorder=3))
            ax.add_patch(mpatches.Rectangle((x0, y0 + h - dy), dx, dy, fill=False, edgecolor=PALETA["ocre"], lw=2.4, zorder=5))
        elif corte_row is not None and corte_col is None:
            dy = corte_row * escala
            ax.add_patch(mpatches.Rectangle((x0, y0), w, h - dy, facecolor="#FAF8F4", alpha=0.68, edgecolor="none", zorder=3))
            ax.add_patch(mpatches.Rectangle((x0, y0 + h - dy), w, dy, fill=False, edgecolor=PALETA["ocre"], lw=2.4, zorder=5))
            ax.plot([x0 - 0.1, x0 + w + 0.1], [y0 + h - dy, y0 + h - dy], color=PALETA["ocre"], ls="--", lw=1.6, zorder=6)

        ax.text(x0 + w / 2, y0 + h + 0.34, titulo, ha="center", va="bottom", fontsize=12.5, fontweight="bold", color=PALETA["tinta"])
        ax.text(x0 + w / 2, y0 + h + 0.10, subtitulo, ha="center", va="bottom", fontsize=9.5, color=PALETA["ardosia"])

    # Posições horizontais bem distribuídas
    xB = 0.6
    xU = 2.65
    xS = 4.65
    xV = 6.65

    desenhar_matriz_bloco(
        B, xB, y_bot_m, w_n, h_m, CMAP_PRUSSIA, vmax=float(B.max()), vmin=0.0,
        titulo=r"$B$", subtitulo=f"${m} \\times {n}$ (TF-IDF)",
    )
    ax.text((xB + w_n + xU) / 2, y_top - h_m / 2, r"$=$", ha="center", va="center", fontsize=22, color=PALETA["tinta"])

    lim_u = float(np.max(np.abs(U)))
    desenhar_matriz_bloco(
        U, xU, y_bot_m, w_r, h_m, CMAP_DIV, vmax=lim_u, vmin=-lim_u,
        titulo=r"$U$", subtitulo=f"${m} \\times {r}$ (termos)", corte_col=k,
    )
    ax.text((xU + w_r + xS) / 2, y_top - w_r / 2, r"$\times$", ha="center", va="center", fontsize=20, color=PALETA["tinta"])

    Sigma_mat = np.diag(sigma)
    desenhar_matriz_bloco(
        Sigma_mat, xS, y_bot_r, w_r, w_r, CMAP_PRUSSIA, vmax=float(sigma[0]), vmin=0.0,
        titulo=r"$\Sigma$", subtitulo=f"${r} \\times {r}$ ($\\sigma_1 \\geq \\dots \\geq \\sigma_r$)",
        corte_col=k, corte_row=k,
    )
    ax.text((xS + w_r + xV) / 2, y_top - w_r / 2, r"$\times$", ha="center", va="center", fontsize=20, color=PALETA["tinta"])

    lim_v = float(np.max(np.abs(Vt)))
    desenhar_matriz_bloco(
        Vt, xV, y_bot_r, w_n, w_r, CMAP_DIV, vmax=lim_v, vmin=-lim_v,
        titulo=r"$V^T$", subtitulo=f"${r} \\times {n}$ (docs)", corte_row=k,
    )

    # Anotações de destaque abaixo de Sigma e V^T (espaço livre natural das matrizes compactas!)
    en = energia_espectral_acumulada(sigma)
    err = erro_frobenius_teorico(sigma, k)
    ax.text(
        xS + w_r / 2, y_bot_r - 0.55,
        f"Truncamento ótimo de posto $k = {k}$ (bordas em ocre):\n"
        r"$B_k = U_k \Sigma_k V_k^T$" + f"\n"
        f"• $U_k \\in \\mathbb{{R}}^{{{m}\\times {k}}}$, $\\Sigma_k \\in \\mathbb{{R}}^{{{k}\\times {k}}}$, $V_k^T \\in \\mathbb{{R}}^{{{k}\\times {n}}}$\n"
        f"• Valores retidos: $\\sigma_1={sigma[0]:.2f},\\; \\sigma_2={sigma[1]:.2f},\\; \\sigma_3={sigma[2]:.2f}$\n"
        f"• Energia espectral $R_3 = {100*en[k-1]:.1f}\\%$   |   $\\|B - B_3\\|_F = {err:.2f}$",
        ha="left", va="top", fontsize=9.8, color=PALETA["tinta"],
        bbox=dict(boxstyle="round,pad=0.55", facecolor=PALETA["marfim"], edgecolor=PALETA["ocre"], lw=1.3),
    )

    # Setas de dimensão em B
    ax.annotate("", xy=(xB - 0.16, y_top), xytext=(xB - 0.16, y_bot_m), arrowprops=dict(arrowstyle="<->", color=PALETA["azul"], lw=1.2))
    ax.text(xB - 0.24, (y_top + y_bot_m) / 2, f"$m = {m}$\ntermos", ha="right", va="center", fontsize=9.5, color=PALETA["azul"], fontweight="bold")
    ax.annotate("", xy=(xB, y_bot_m - 0.16), xytext=(xB + w_n, y_bot_m - 0.16), arrowprops=dict(arrowstyle="<->", color=PALETA["azul"], lw=1.2))
    ax.text(xB + w_n / 2, y_bot_m - 0.28, f"$n = {n}$ docs", ha="center", va="top", fontsize=9.5, color=PALETA["azul"], fontweight="bold")

    ax.set_xlim(-0.15, 8.6)
    ax.set_ylim(0.0, 5.1)
    fig.suptitle("Decomposição SVD em proporção real das dimensões ($B = U\\Sigma V^T$)", y=0.97, fontsize=13.0, fontweight="bold")
    salvar(fig, "REC-07_svd_proporcional")


# ---------------------------------------------------------------------------
# REC-08: Valores singulares + energia / erro Frobenius (1x2 limpo)
# ---------------------------------------------------------------------------
def gerar_rec08() -> None:
    docs_lsi = [
        "carro motor estrada combustível viagem",
        "automóvel motor estrada combustível oficina",
        "carro automóvel oficina motor mecânico",
        "rede protocolo pacote roteador conexão",
        "protocolo internet pacote latência roteador",
        "rede roteador latência conexão transmissão",
        "banco dados relacional tabela consulta sql",
        "banco juros conta crédito agência dinheiro",
    ]
    termos = vocabulario(docs_lsi)
    B = ponderar_matriz(matriz_termo_documento(docs_lsi, termos), pesos_idf(matriz_termo_documento(docs_lsi, termos)))
    _, sigma, _ = decompor_svd(B, completa=False)
    energia = 100.0 * energia_espectral_acumulada(sigma)
    ks = np.arange(1, len(sigma) + 1)
    erros = [erro_frobenius_teorico(sigma, int(k)) for k in ks]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    cols = [PALETA["ocre"] if k <= 3 else PALETA["azul"] for k in ks]
    barras = ax1.bar(ks, sigma, color=cols, width=0.62, edgecolor="white")
    for b, val in zip(barras, sigma):
        ax1.text(b.get_x() + b.get_width() / 2, val + 0.14, f"{val:.2f}".replace(".", ","), ha="center", fontsize=8.8)
    ax1.set_xticks(ks, [rf"$\sigma_{k}$" for k in ks])
    ax1.set_ylim(0, 7.6)
    ax1.set_ylabel("Magnitude do valor singular")
    ax1.set_title("Espectro de valores singulares (k = 3 em destaque)", fontweight="bold", pad=8)
    ax1.grid(axis="y", color=PALETA["grade"], linestyle="--", alpha=0.8)
    despine(ax1)

    l1 = ax2.plot(ks, energia, marker="o", lw=2.2, color=PALETA["verde"], label="Energia acumulada $R_k$ (%)")
    ax2.set_ylabel("Energia acumulada $R_k$ (%)", color=PALETA["verde"])
    ax2.set_ylim(0, 108)
    ax2.set_xticks(ks)
    ax2.set_xlabel("Posto de truncamento $k$")
    ax2.grid(True, color=PALETA["grade"], linestyle="--", alpha=0.7)
    ax2.spines["top"].set_visible(False)

    ax2b = ax2.twinx()
    l2 = ax2b.plot(ks, erros, marker="s", lw=2.2, ls="--", color=PALETA["ocre"], label=r"Erro $\|B - B_k\|_F$")
    ax2b.set_ylabel(r"Erro de Frobenius $\|B - B_k\|_F$", color=PALETA["ocre"])
    ax2b.set_ylim(-0.5, max(erros) + 2.2)
    ax2b.spines["top"].set_visible(False)
    ax2.set_title("Compromisso entre posto $k$, energia e erro", fontweight="bold", pad=8)

    linhas = l1 + l2
    ax2.legend(linhas, [l.get_label() for l in linhas], loc="center right", frameon=True, facecolor=PALETA["branco"])
    fig.tight_layout()
    salvar(fig, "REC-08_svd_espectro_energia")


# ---------------------------------------------------------------------------
# REC-09: LSI sinonímia focada ('automóvel' -> D1 carro) sem 60% vazio
# ---------------------------------------------------------------------------
def gerar_rec09() -> None:
    docs_lsi = [
        "carro motor estrada combustível viagem",
        "automóvel motor estrada combustível oficina",
        "carro automóvel oficina motor mecânico",
        "rede protocolo pacote roteador conexão",
        "protocolo internet pacote latência roteador",
        "rede roteador latência conexão transmissão",
        "banco dados relacional tabela consulta sql",
        "banco juros conta crédito agência dinheiro",
    ]
    rot = ["D1\n“carro motor\nestrada...”", "D2\n“automóvel motor\noficina...”", "D3\n“carro automóvel\nmecânico”"]
    termos = vocabulario(docs_lsi)
    A = matriz_termo_documento(docs_lsi, termos)
    w = pesos_idf(A)
    B = ponderar_matriz(A, w)
    q = vetorizar("automóvel", termos)
    idx_lsi = construir_indice_lsi(docs_lsi, k=3)

    s_bow = escores_cosseno(A, q)[:3]
    s_tfidf = escores_cosseno(B, ponderar_consulta(q, w))[:3]
    lsi_map = dict(ranking_lsi("automóvel", idx_lsi, top_k=8))
    s_lsi = np.array([lsi_map.get(i, 0.0) for i in range(3)])

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    x = np.arange(3)
    larg = 0.25
    b1 = ax.bar(x - larg, s_bow, larg, label="BoW", color=PALETA["ardosia"])
    b2 = ax.bar(x, s_tfidf, larg, label="TF-IDF", color=PALETA["azul"])
    b3 = ax.bar(x + larg, s_lsi, larg, label="LSI ($k=3$)", color=PALETA["ocre"])

    for barras in (b1, b2, b3):
        for b in barras:
            h = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, h + 0.02, f"{h:.2f}".replace(".", ","), ha="center", fontsize=9.0, fontweight="bold")

    ax.annotate(
        "Sem o termo “automóvel”!\nRecuperado por coocorrência via LSI",
        xy=(0 + larg, s_lsi[0] + 0.08),
        xytext=(0.52, 0.92),
        fontsize=9.2, fontweight="bold", color=PALETA["ocre"],
        arrowprops=dict(arrowstyle="->", color=PALETA["ocre"], lw=1.4),
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETA["marfim"], edgecolor=PALETA["ocre"], lw=0.9),
    )

    ax.set_xticks(x, rot, fontsize=9.5)
    ax.set_ylim(0, 1.15)
    ax.set_ylabel("Similaridade do cosseno")
    ax.set_title("Sinonímia na consulta “automóvel” — grupo automotivo (D4–D8 = 0,00)", fontweight="bold", pad=10)
    ax.grid(axis="y", color=PALETA["grade"], linestyle="--", alpha=0.8)
    ax.set_axisbelow(True)
    despine(ax)
    ax.legend(frameon=True, facecolor=PALETA["branco"], edgecolor=PALETA["grade"], loc="upper right")
    fig.tight_layout()
    salvar(fig, "REC-09_lsi_sinonimia")


# ---------------------------------------------------------------------------
# REC-10 (PRIORITÁRIA) & REC-11: Embeddings PCA 2D sem colisões + Blocos D_hat^T D_hat
# ---------------------------------------------------------------------------
def gerar_rec10_e_rec11() -> None:
    rotulos_docs = [
        "D01 (SVD)", "D02 (Invertível)", "D03 (Singular)",
        "D04 (Carro)", "D05 (Transporte)", "D06 (Oficina)",
        "D07 (SQL)", "D08 (Banco Central)", "D09 (B-tree)",
        "D10 (RAG)", "D11 (ISO27001)", "D12 (RFC9110)",
    ]
    temas_docs = [
        "Álgebra Linear", "Álgebra Linear", "Álgebra Linear",
        "Mobilidade", "Mobilidade", "Mobilidade",
        "Dados & Finanças", "Dados & Finanças", "Dados & Finanças",
        "IA & Protocolos", "IA & Protocolos", "IA & Protocolos",
    ]
    documentos = [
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

    codificador, meta = criar_codificador_fastembed(
        modelo=MODELO_PADRAO,
        cache_dir=RAIZ / ".cache_embeddings" / "models",
        apenas_local=True,
    )
    D_emb, _ = codificar_com_cache(
        documentos, codificador, meta, cache_dir=RAIZ / ".cache_embeddings" / "vetores_p7"
    )
    D_hat = normalizar_colunas(D_emb)

    # --- REC-10: PCA 2D sem colisões ---
    q_paraf = codificador(["veículo com baixo gasto de combustível na rodovia"])[:, 0]
    q_alg = codificador(["fatoração de tabelas numéricas retangulares"])[:, 0]
    D_vis = np.column_stack([D_hat, q_paraf / np.linalg.norm(q_paraf), q_alg / np.linalg.norm(q_alg)])
    coords, var_exp = projetar_pca_2d(D_vis)

    cores_tema = {
        "Álgebra Linear": PALETA["azul"],
        "Mobilidade": PALETA["verde"],
        "Dados & Finanças": PALETA["ocre"],
        "IA & Protocolos": PALETA["roxo"],
    }

    fig, ax = plt.subplots(figsize=(9.8, 5.4))
    for tema in dict.fromkeys(temas_docs):
        idxs = [i for i, t in enumerate(temas_docs) if t == tema]
        ax.scatter(
            coords[0, idxs], coords[1, idxs],
            s=115, label=tema, color=cores_tema[tema],
            edgecolors="white", linewidth=1.2, zorder=4,
        )

    # Consultas como estrelas destacadas
    ax.scatter(
        coords[0, 12], coords[1, 12], marker="*", s=290,
        color=PALETA["verde"], edgecolors=PALETA["tinta"], lw=1.0, zorder=6,
        label=r"$Q_1$: paráfrase (“veículo econômico...”)",
    )
    ax.scatter(
        coords[0, 13], coords[1, 13], marker="*", s=290,
        color=PALETA["azul"], edgecolors=PALETA["tinta"], lw=1.0, zorder=6,
        label=r"$Q_2$: conceito (“fatoração retangular...”)",
    )

    # Posicionamento manual calibrado com linhas-guia sutis para ZERO colisões
    offsets = {
        0:  (-12, -24, "right"),   # D01 SVD
        1:  (0, 16, "center"),     # D02 Invertível
        2:  (14, -4, "left"),      # D03 Singular
        3:  (16, 4, "left"),       # D04 Carro
        4:  (16, -2, "left"),      # D05 Transporte
        5:  (0, -22, "center"),    # D06 Oficina
        6:  (16, 4, "left"),       # D07 SQL
        7:  (-16, 18, "right"),    # D08 Banco Central (espaço totalmente aberto!)
        8:  (0, -22, "center"),    # D09 B-tree
        9:  (14, 14, "left"),      # D10 RAG
        10: (-14, 2, "right"),     # D11 ISO27001
        11: (-14, -4, "right"),    # D12 RFC9110
    }
    for i, rot in enumerate(rotulos_docs):
        dx, dy, ha = offsets[i]
        ax.annotate(
            rot,
            xy=(coords[0, i], coords[1, i]),
            xytext=(dx, dy), textcoords="offset points",
            fontsize=8.9, color=PALETA["tinta"], ha=ha, va="center",
            arrowprops=dict(arrowstyle="-", color=PALETA["grade"], lw=0.8),
            zorder=5,
        )

    # Rótulos das duas consultas
    ax.annotate(
        r"$Q_1$ (paráfrase)",
        xy=(coords[0, 12], coords[1, 12]),
        xytext=(-4, 20), textcoords="offset points",
        fontsize=9.4, fontweight="bold", color=PALETA["verde"], ha="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#EEF6F2", edgecolor=PALETA["verde"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETA["verde"], lw=1.1),
        zorder=7,
    )
    ax.annotate(
        r"$Q_2$ (fatoração)",
        xy=(coords[0, 13], coords[1, 13]),
        xytext=(-8, -28), textcoords="offset points",
        fontsize=9.4, fontweight="bold", color=PALETA["azul"], ha="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#EEF3F8", edgecolor=PALETA["azul"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETA["azul"], lw=1.1),
        zorder=7,
    )

    xmin, xmax = float(coords[0].min()), float(coords[0].max())
    ymin, ymax = float(coords[1].min()), float(coords[1].max())
    ax.set_xlim(xmin - 0.25, xmax + 0.34)
    ax.set_ylim(ymin - 0.22, ymax + 0.24)
    ax.grid(True, color=PALETA["grade"], linestyle="--", alpha=0.75)
    despine(ax)
    ax.set_xlabel(f"PC1 ({100*var_exp[0]:.1f}% da variância)".replace(".", ","))
    ax.set_ylabel(f"PC2 ({100*var_exp[1]:.1f}% da variância)".replace(".", ","))
    ax.set_title(
        r"Geometria dos embeddings neurais — projeção PCA ($\mathbb{R}^{384} \to \mathbb{R}^2$, "
        f"{100*sum(var_exp):.1f}% da variância)".replace(".", ","),
        fontweight="bold", pad=12,
    )
    ax.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3,
        frameon=True, facecolor=PALETA["marfim"], edgecolor=PALETA["grade"], fontsize=9.0,
    )
    fig.subplots_adjust(bottom=0.24)
    salvar(fig, "REC-10_pca_embeddings")

    # --- REC-11: Matriz de similaridade D_hat^T D_hat com 4 blocos temáticos ---
    termos = vocabulario(documentos)
    A = matriz_termo_documento(documentos, termos)
    B = ponderar_matriz(A, pesos_idf(A))
    C_tfidf = matriz_similaridade_cosseno(B)
    C_emb = D_hat.T @ D_hat

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 5.1))
    codigos = [f"D{i:02d}" for i in range(1, 13)]
    blocos = [
        (0, 3, "Álgebra Linear", PALETA["azul"]),
        (3, 6, "Mobilidade", PALETA["verde"]),
        (6, 9, "Dados/Fin.", PALETA["ocre"]),
        (9, 12, "IA/Protoc.", PALETA["roxo"]),
    ]

    for ax, mat, tit in [
        (ax1, C_tfidf, r"TF-IDF ($\hat{B}^T \hat{B}$) — esparsa fora da diagonal"),
        (ax2, C_emb, r"Embeddings ($\hat{D}^T \hat{D}$) — blocos semânticos nítidos"),
    ]:
        im = ax.imshow(mat, cmap=CMAP_PRUSSIA, vmin=0.0, vmax=1.0)
        ax.set_xticks(range(12), codigos, fontsize=8.8, rotation=45)
        ax.set_yticks(range(12), codigos, fontsize=8.8)
        ax.set_title(tit, fontweight="bold", pad=10, fontsize=11.0)
        for ini, fim, nome_b, cor_b in blocos:
            rect = mpatches.Rectangle(
                (ini - 0.5, ini - 0.5), fim - ini, fim - ini,
                fill=False, edgecolor=cor_b, lw=2.2, zorder=4,
            )
            ax.add_patch(rect)
            ax.text(
                fim - 0.55, ini - 0.15, nome_b, fontsize=7.8, fontweight="bold",
                color=cor_b, ha="right", va="top",
                bbox=dict(boxstyle="round,pad=0.14", facecolor=PALETA["branco"], edgecolor="none", alpha=0.82),
                zorder=5,
            )

    cbar = fig.colorbar(im, ax=[ax1, ax2], fraction=0.025, pad=0.03)
    cbar.set_label("Similaridade do cosseno")
    salvar(fig, "REC-11_blocos_embeddings")


# ---------------------------------------------------------------------------
# REC-12 (PRIORITÁRIA): Similaridades e limiar do RAG (1x2 focado Q3 vs Q4)
# ---------------------------------------------------------------------------
def gerar_rec12() -> None:
    docs, _ = carregar_colecao_manifesto(RAIZ / "datasets" / "rag_computacao" / "manifesto.json")
    trechos = segmentar_documentos(docs, tamanho_palavras=55, sobreposicao=12)
    codificador, meta = criar_codificador_fastembed(
        modelo=MODELO_PADRAO,
        cache_dir=RAIZ / ".cache_embeddings" / "models",
        apenas_local=True,
    )
    indice = indexar_trechos(trechos, codificador, meta, cache_dir=RAIZ / ".cache_embeddings" / "vetores_p8")

    limiar = 0.45
    q3 = "Como um sistema RAG deve proteger o prompt contra instruções maliciosas dentro dos documentos?"
    q4 = "Qual o calendário oficial de férias letivas do IFCE em 2027 e o valor da bolsa de pesquisa?"
    res3 = executar_rag(q3, indice, codificador, gerador=None, top_k=3, limiar_minimo=limiar)
    res4 = executar_rag(q4, indice, codificador, gerador=None, top_k=3, limiar_minimo=limiar)

    max3 = f"{res3.recuperacao.escores_todos.max():.3f}".replace(".", ",")
    max4 = f"{res4.recuperacao.escores_todos.max():.3f}".replace(".", ",")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.3), sharey=True)
    paineis = [
        (
            ax1, res3.recuperacao.escores_todos,
            "Q3 — Na base (Segurança contra prompt injection)",
            PALETA["verde"], True,
            f"Aceita: máx. = {max3} $\\geq$ 0,45\nTop-1: DOC-05#C08",
        ),
        (
            ax2, res4.recuperacao.escores_todos,
            "Q4 — Fora da base (Férias IFCE 2027 / bolsa)",
            PALETA["ocre"], False,
            f"Recusada: máx. = {max4} $<$ 0,45\nEvidência insuficiente",
        ),
    ]

    xs = np.arange(1, len(trechos) + 1)
    for ax, escores, titulo, cor_dest, aceita, texto_box in paineis:
        top3_idx = set(np.argsort(-escores)[:3])
        cores = [
            cor_dest if (i in top3_idx and (escores[i] >= limiar or not aceita)) else "#C7CDD4"
            for i in range(len(escores))
        ]
        ax.bar(xs, escores, color=cores, width=0.82, edgecolor="none")
        ax.axhline(limiar, color=PALETA["tinta"], ls="--", lw=1.6, label=r"Limiar $\tau = 0{,}45$")
        ax.set_title(titulo, fontweight="bold", pad=10, fontsize=11.0)
        ax.set_xlabel("Índice do trecho na coleção ($n = 48$ trechos)")
        ax.set_xlim(0, 49)
        ax.set_ylim(-0.08, 0.84)
        ax.grid(axis="y", color=PALETA["grade"], linestyle="--", alpha=0.75)
        ax.set_axisbelow(True)
        despine(ax)
        ax.text(
            24.5, 0.74, texto_box,
            ha="center", va="top", fontsize=9.6, fontweight="bold", color=cor_dest,
            bbox=dict(boxstyle="round,pad=0.38", facecolor=PALETA["marfim"], edgecolor=cor_dest, lw=1.2),
        )
        ax.legend(loc="lower right", frameon=True, facecolor=PALETA["branco"], edgecolor=PALETA["grade"])

    ax1.set_ylabel(r"Similaridade $\mathbf{s} = \hat{D}^T \hat{\mathbf{q}}$")
    fig.suptitle(
        r"Controle de evidência no RAG via produto interno normalizado ($\mathbf{s} = \hat{D}^T \hat{\mathbf{q}}$)",
        y=1.01, fontsize=12.5, fontweight="bold",
    )
    fig.tight_layout()
    salvar(fig, "REC-12_rag_limiar_1x2")


# ---------------------------------------------------------------------------
# REC-14, REC-15, REC-16: Figuras P9 (categorias, tempos, curva LSI)
# ---------------------------------------------------------------------------
def gerar_rec14_15_16() -> None:
    dados = json.loads((RAIZ / "resultados" / "p9" / "resumo_experimento.json").read_text(encoding="utf-8"))

    # --- REC-14: Desempenho por categoria sem snake_case ---
    nomes_cat = {
        "ambigua": "Ambígua (n=2)",
        "lexical_simples": "Lexical simples (n=2)",
        "oov_e_negacao": "OOV e negação (n=3)",
        "parafrase": "Paráfrase (n=3)",
        "polissemia": "Polissemia (n=2)",
        "sinonimo": "Sinônimo (n=3)",
        "termo_raro": "Termo raro (n=3)",
    }
    cats = dados["metricas_por_categoria"]
    metodos = ["M1_BoW", "M2_TFIDF", "M3_LSI_k16", "M4_Embeddings"]
    rot_m = ["M1: BoW", "M2: TF-IDF", "M3: LSI ($k^*=16$)", "M4: Embeddings"]
    M_cat = np.array([[c[f"{m}_NDCG@5"] for m in metodos] for c in cats])
    y_labs = [nomes_cat[c["categoria"]] for c in cats]

    fig, ax = plt.subplots(figsize=(8.4, 4.9))
    im = ax.imshow(M_cat, cmap=CMAP_PRUSSIA, vmin=0.2, vmax=1.0, aspect="auto")
    ax.set_xticks(range(4), rot_m, fontsize=10.2)
    ax.set_yticks(range(len(y_labs)), y_labs, fontsize=10.0)
    for i in range(M_cat.shape[0]):
        melhor = np.max(M_cat[i])
        for j in range(4):
            v = M_cat[i, j]
            cor = "white" if v >= 0.72 else PALETA["tinta"]
            peso = "bold" if np.isclose(v, melhor) else "normal"
            ax.text(j, i, f"{v:.3f}".replace(".", ","), ha="center", va="center", fontsize=10.2, fontweight=peso, color=cor)
    cbar = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.03)
    cbar.set_label("NDCG@5 médio")
    ax.set_title("Desempenho (NDCG@5) por categoria de consulta — conjunto de teste (n = 18)", fontweight="bold", pad=12)
    fig.tight_layout()
    salvar(fig, "REC-14_p9_categorias")

    # --- REC-15: Tempos computacionais separados (11,25 ms vs 0,053 ms) ---
    tempos = dados["tempos_computacionais"]
    rot_t = ["M1\nBoW", "M2\nTF-IDF", "M3\nLSI (k=16)", "M4\nEmbeddings"]
    cod = [t["cod_consulta_mediana_ms"] for t in tempos]
    bus = [t["busca_vetorial_mediana_ms"] for t in tempos]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    b1 = ax1.bar(rot_t, cod, color=[PALETA["azul"], PALETA["azul"], PALETA["azul"], PALETA["ocre"]], width=0.56)
    for b, v in zip(b1, cod):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v:.3f} ms".replace(".", ","), ha="center", fontsize=9.2, fontweight="bold")
    ax1.set_ylim(0, 13.2)
    ax1.set_ylabel("Mediana por consulta (ms)")
    ax1.set_title(r"Codificação da consulta $E(q)$ (etapa não linear)", fontweight="bold", pad=10)
    ax1.grid(axis="y", color=PALETA["grade"], linestyle="--", alpha=0.8)
    despine(ax1)

    b2 = ax2.bar(rot_t, bus, color=[PALETA["azul"], PALETA["azul"], PALETA["azul"], PALETA["verde"]], width=0.56)
    for b, v in zip(b2, bus):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.007, f"{v:.4f} ms".replace(".", ","), ha="center", fontsize=9.2, fontweight="bold")
    ax2.set_ylim(0, 0.25)
    ax2.set_ylabel("Mediana por consulta (ms)")
    ax2.set_title(r"Busca vetorial linear ($\hat{D}^T \hat{\mathbf{q}}$)", fontweight="bold", pad=10)
    ax2.grid(axis="y", color=PALETA["grade"], linestyle="--", alpha=0.8)
    despine(ax2)
    ax2.text(
        3, 0.145, "212× mais rápida\nque a codificação neural",
        ha="center", va="center", fontsize=9.2, fontweight="bold", color=PALETA["verde"],
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#EEF6F2", edgecolor=PALETA["verde"], lw=1.1),
    )

    fig.tight_layout()
    salvar(fig, "REC-15_p9_tempos")

    # --- REC-16: Curva erro Frobenius vs qualidade LSI ---
    varr = dados["varredura_lsi"]
    ks = [v["k"] for v in varr]
    ndcg_dev = [v["dev_NDCG@5"] for v in varr]
    ndcg_test = [v["test_NDCG@5_referencia"] for v in varr]
    erro_f = [v["erro_frobenius"] for v in varr]

    fig, ax1 = plt.subplots(figsize=(8.6, 4.2))
    l1 = ax1.plot(ks, ndcg_dev, marker="o", lw=2.3, color=PALETA["azul"], label="NDCG@5 (dev — seleção de $k^*$)")
    l2 = ax1.plot(ks, ndcg_test, marker="s", lw=1.8, ls=":", color=PALETA["verde"], label="NDCG@5 (test — referência)")
    ax1.axvline(16, color=PALETA["ocre"], ls="--", lw=1.5)
    ax1.text(16.5, 0.30, "$k^* = 16$\n(escolhido em dev)", color=PALETA["ocre"], fontweight="bold", fontsize=9.5)
    ax1.set_xlabel("Posto de truncamento $k$ na SVD")
    ax1.set_ylabel("Qualidade de ranking (NDCG@5)", color=PALETA["azul"])
    ax1.set_ylim(0.1, 1.0)
    ax1.grid(True, color=PALETA["grade"], linestyle="--", alpha=0.75)
    ax1.spines["top"].set_visible(False)

    ax2 = ax1.twinx()
    l3 = ax2.plot(ks, erro_f, marker="^", lw=2.0, ls="--", color=PALETA["ocre"], label=r"Erro de reconstrução $\|B - B_k\|_F$")
    ax2.set_ylabel(r"Erro de Frobenius $\|B - B_k\|_F$", color=PALETA["ocre"])
    ax2.spines["top"].set_visible(False)

    linhas = l1 + l2 + l3
    ax1.legend(linhas, [l.get_label() for l in linhas], loc="lower right", frameon=True, facecolor=PALETA["branco"])
    ax1.set_title(r"Menor erro $\|B - B_k\|_F$ não garante melhor qualidade de busca (LSI)", fontweight="bold", pad=10)
    fig.tight_layout()
    salvar(fig, "REC-16_p9_curva_lsi")


# ---------------------------------------------------------------------------
# Quadros reais individuais da P6 (flower.jpg CC0) para Slide 15 piloto
# ---------------------------------------------------------------------------
def gerar_quadros_svd_flower() -> None:
    from sklearn.datasets import load_sample_image

    img_rgb = load_sample_image("flower.jpg")[::2, ::2, :].astype(float) / 255.0
    I_gray = 0.299 * img_rgb[:, :, 0] + 0.587 * img_rgb[:, :, 1] + 0.114 * img_rgb[:, :, 2]
    h, w_img = I_gray.shape
    _, s_img, _ = decompor_svd(I_gray, completa=False)
    en_img = energia_espectral_acumulada(s_img)

    # Salva cada quadro limpo (sem margens) em PNG de alta qualidade para composição no Beamer
    plt.imsave(OUT_DIR / "SVD_flower_orig.png", I_gray, cmap="gray", vmin=0.0, vmax=1.0)
    metricas_flower = {
        "dimensoes": [h, w_img],
        "pixels": h * w_img,
        "reconstrucoes": {},
    }
    for k_val in (5, 20, 50, 100):
        I_k_raw = aproximacao_posto_k(I_gray, k_val)
        I_k = np.clip(I_k_raw, 0.0, 1.0)
        err_rel = float(np.linalg.norm(I_gray - I_k_raw, ord="fro") / np.linalg.norm(I_gray, ord="fro"))
        n_par = parametros_svd_truncada(h, w_img, k_val)
        pct = 100.0 * n_par / (h * w_img)
        plt.imsave(OUT_DIR / f"SVD_flower_k{k_val}.png", I_k, cmap="gray", vmin=0.0, vmax=1.0)
        metricas_flower["reconstrucoes"][str(k_val)] = {
            "parametros": n_par,
            "percentual_parametros": round(pct, 1),
            "erro_frobenius_pct": round(100.0 * err_rel, 2),
            "energia_pct": round(100.0 * float(en_img[k_val - 1]), 2),
        }
    (OUT_DIR / "SVD_flower_metricas.json").write_text(
        json.dumps(metricas_flower, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("  [OK] SVD_flower_{orig,k5,k20,k50,k100}.png + metricas.json")


def main() -> None:
    print("Reconstruindo figuras científicas em:", OUT_DIR)
    gerar_rec02()
    gerar_rec04()
    gerar_rec04b()
    gerar_rec05()
    gerar_rec06()
    gerar_rec07()
    gerar_rec08()
    gerar_rec09()
    gerar_rec10_e_rec11()
    gerar_rec12()
    gerar_rec14_15_16()
    gerar_quadros_svd_flower()
    print("Concluído com sucesso.")


if __name__ == "__main__":
    main()
