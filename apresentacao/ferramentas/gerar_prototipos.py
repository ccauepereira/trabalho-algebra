#!/usr/bin/env python3
"""Author six identical scientific beats in three editable SVG art directions."""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
W, H = 1280, 720
NAVY, YELLOW, PAPER, WHITE, INK, MUTED = "#032D4E", "#F8E008", "#F7F5EE", "#FFFFFF", "#17232D", "#66727B"

DIRECTIONS = {
    "A_editorial_classico": {"bg": PAPER, "fg": NAVY, "accent": YELLOW, "body": INK, "mode": "editorial"},
    "B_atlas_matematico": {"bg": NAVY, "fg": WHITE, "accent": YELLOW, "body": "#EAF0F3", "mode": "atlas"},
    "C_editorial_computacional": {"bg": "#F0F2F1", "fg": NAVY, "accent": YELLOW, "body": "#1A2630", "mode": "computational"},
}

def esc(s: str) -> str:
    return html.escape(str(s), quote=True)

class Page:
    def __init__(self, d: dict, num: str, slug: str, title: str, deck: str):
        self.d, self.num, self.slug, self.title, self.deck = d, num, slug, title, deck
        self.nodes: list[str] = []
        self.nodes.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{d["bg"]}"/>')
        if d["mode"] == "editorial":
            self.nodes += [f'<line x1="48" y1="48" x2="48" y2="672" stroke="{d["fg"]}" stroke-width="1" opacity=".28"/>',
                           f'<text x="30" y="64" font-family="Calibri" font-size="15" fill="{d["fg"]}" transform="rotate(-90 30 64)">IFCE  ·  ÁLGEBRA LINEAR</text>']
        elif d["mode"] == "atlas":
            self.nodes += [f'<path d="M0 655 H1280" stroke="{d["accent"]}" stroke-width="2" opacity=".72"/>',
                           f'<circle cx="1218" cy="56" r="7" fill="{d["accent"]}"/>']
        else:
            self.nodes += [f'<rect x="0" y="0" width="14" height="720" fill="{d["accent"]}"/>',
                           f'<text x="1190" y="54" font-family="Calibri" font-size="16" fill="{d["fg"]}" text-anchor="end">IFCE / CC</text>']
        self.text(74, 62, f'{num}   /   {slug.upper()}', 16, d["fg"], "Calibri", weight="bold", letter=1)
        title_font="Cambria" if d["mode"] == "editorial" else "Calibri"
        self.text(74, 112, title, 42, d["fg"], title_font, weight="bold")
        self.text(74, 145, deck, 19, d["body"], "Calibri")
        self.nodes.append(f'<line x1="74" y1="166" x2="1206" y2="166" stroke="{d["fg"]}" stroke-width="1" opacity=".28"/>')
        self.text(1206, 690, f'{num}  ·  IFCE', 15, d["fg"], "Calibri", anchor="end")

    def text(self, x: float, y: float, value: str, size: int = 22, color: str | None = None,
             font: str = "Calibri", weight: str = "normal", anchor: str = "start", letter: float = 0):
        color = color or self.d["body"]
        self.nodes.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}px" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" letter-spacing="{letter}px">{esc(value)}</text>')

    def lines(self, x: float, y: float, values: list[str], size: int = 22, color: str | None = None,
              font: str = "Calibri", leading: int | None = None, weight: str = "normal"):
        for i, line in enumerate(values): self.text(x, y + i * (leading or int(size * 1.25)), line, size, color, font, weight)

    def rect(self, x: float, y: float, w: float, h: float, fill: str = "none", stroke: str | None = None,
             sw: float = 1, rx: int = 0, opacity: float = 1):
        self.nodes.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke or "none"}" stroke-width="{sw}" opacity="{opacity}"/>')

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str | None = None, sw: float = 2, dash: str = ""):
        dash_attr = f' stroke-dasharray="{esc(dash)}"' if dash else ""
        self.nodes.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color or self.d["fg"]}" stroke-width="{sw}"{dash_attr}/>')

    def circle(self, x: float, y: float, r: float, fill: str = "none", stroke: str | None = None, sw: float = 2):
        self.nodes.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke or self.d["fg"]}" stroke-width="{sw}"/>')

    def formula(self, id_: str, x: float, y: float, w: float, h: float, latex: str,
                preview: str, size: int = 31, color: str | None = None, align: str = "left"):
        color = color or self.d["fg"]
        metadata = json.dumps({"latex": latex, "display": "block", "font_size": size, "color": color, "align": align}, ensure_ascii=False)
        tx = x if align == "left" else x + w / 2 if align == "center" else x + w
        anchor = "start" if align == "left" else "middle" if align == "center" else "end"
        self.nodes.append(f'<g id="{id_}" data-pptx-replace-with="formula" data-pptx-x="{x}" data-pptx-y="{y}" data-pptx-width="{w}" data-pptx-height="{h}" data-pptx-bounds="{x} {y} {w} {h}"><metadata type="application/json"><![CDATA[{metadata}]]></metadata><text x="{tx}" y="{y+h*0.69}" text-anchor="{anchor}" font-family="Cambria Math" font-size="{size}px" fill="{color}">{esc(preview)}</text></g>')

    def image(self, x: float, y: float, w: float, h: float, name: str, fit: str = "meet"):
        self.nodes.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="../images/{esc(name)}" preserveAspectRatio="xMidYMid {fit}"/>')

    def save(self, path: Path):
        body = "\n".join(self.nodes)
        path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xml:lang="pt-BR">\n{body}\n</svg>\n', encoding="utf-8")

def arrow(p: Page, x1: float, y1: float, x2: float, y2: float, color: str, sw: float = 3):
    marker = "arrow_" + color.lstrip("#").lower()
    if not any(f'id="{marker}"' in node for node in p.nodes):
        p.nodes.append(f'<defs><marker id="{marker}" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0 L10 4 L0 8 Z" fill="{color}"/></marker></defs>')
    p.nodes.append(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{sw}" marker-end="url(#{marker})"/>')

def slide01(d: dict, out: Path):
    p = Page.__new__(Page); p.d=d; p.num="01"; p.slug="capa"; p.title=""; p.deck=""; p.nodes=[]
    mode=d["mode"]
    p.nodes.append(f'<rect width="1280" height="720" fill="{d["bg"]}"/>')
    if mode == "editorial":
        for x in range(700, 1201, 60): p.line(x, 0, x, 720, NAVY, 1)
        for y in range(0, 721, 60): p.line(680, y, 1280, y, NAVY, 1)
        p.nodes.append(f'<path d="M760 460 L930 290 L1100 460 Z" fill="none" stroke="{NAVY}" stroke-width="3"/>')
        p.nodes.append(f'<path d="M820 450 A150 150 0 0 1 1060 335" fill="none" stroke="{YELLOW}" stroke-width="13"/>')
        p.text(82, 92, "INSTITUTO FEDERAL DO CEARÁ  ·  CIÊNCIA DA COMPUTAÇÃO", 17, NAVY, "Calibri", "bold", letter=1.5)
        p.text(82, 235, "Recuperação da", 62, NAVY, "Cambria", "bold")
        p.text(82, 310, "Informação", 70, NAVY, "Cambria", "bold")
        p.rect(82, 340, 218, 12, YELLOW)
        p.text(82, 395, "da Álgebra Linear à Inteligência Artificial Generativa", 26, INK, "Calibri")
        p.text(82, 530, "Álgebra Linear  ·  Bacharelado em Ciência da Computação", 19, NAVY, "Calibri")
        p.text(82, 573, "Pedro Victor Holanda Cajazeiras  ·  Iudison Marllow Lourenço Rodrigues", 18, INK)
        p.text(82, 650, "IFCE  /  20 MIN  /  PORTUGUÊS", 14, NAVY, "Calibri", "bold", letter=1)
    elif mode == "atlas":
        p.nodes.append('<defs><marker id="arrowhead" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0 L10 4 L0 8 Z" fill="#F8E008"/></marker></defs>')
        for t in range(-4, 5):
            x=940+t*48; y=350+t*33
            p.line(x, 80, x, 640, "#426076", 1)
            p.line(720, y, 1205, y, "#426076", 1)
        p.line(720, 430, 1205, 430, WHITE, 2); p.line(930, 640, 930, 80, WHITE, 2)
        arrow(p,930,430,1100,280,YELLOW,5); arrow(p,930,430,1060,470,WHITE,4)
        p.text(80, 100, "IFCE  /  CIÊNCIA DA COMPUTAÇÃO", 17, YELLOW, "Calibri", "bold", letter=1.5)
        p.text(80, 265, "Recuperação da", 57, WHITE, "Calibri", "bold")
        p.text(80, 330, "Informação", 68, WHITE, "Cambria", "bold")
        p.text(82, 395, "da Álgebra Linear à", 28, "#BFD0DB", "Calibri")
        p.text(82, 435, "Inteligência Artificial Generativa", 27, YELLOW, "Calibri", "bold")
        p.text(82, 560, "Álgebra Linear  /  Pedro Victor Holanda Cajazeiras", 19, WHITE)
        p.text(82, 592, "Iudison Marllow Lourenço Rodrigues", 19, WHITE)
        p.text(82, 652, "BACHARELADO EM CIÊNCIA DA COMPUTAÇÃO", 15, "#BFD0DB", "Calibri", "bold", letter=1)
    else:
        p.rect(68, 72, 6, 570, YELLOW)
        p.text(100, 100, "IFCE     ·     BACHARELADO EM CIÊNCIA DA COMPUTAÇÃO", 17, NAVY, "Calibri", "bold", letter=1.4)
        p.text(100, 232, "Recuperação da", 61, NAVY, "Cambria", "bold")
        p.text(100, 306, "Informação", 72, NAVY, "Cambria", "bold")
        p.text(100, 367, "da Álgebra Linear à Inteligência Artificial Generativa", 26, INK)
        p.line(100, 407, 720, 407, NAVY, 2)
        p.text(100, 475, "ÁLGEBRA LINEAR", 16, NAVY, "Calibri", "bold", letter=1.2)
        p.text(100, 517, "Pedro Victor Holanda Cajazeiras", 21, INK)
        p.text(100, 553, "Iudison Marllow Lourenço Rodrigues", 21, INK)
        p.text(100, 625, "20 minutos     /     português brasileiro", 16, MUTED)
        p.nodes.append('<defs><marker id="arrowhead" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0 L10 4 L0 8 Z" fill="#032D4E"/></marker></defs>')
        for y in range(120, 611, 60): p.line(810,y,1190,y,"#B6C3C8",1)
        for x in range(810, 1191, 60): p.line(x,120,x,610,"#B6C3C8",1)
        p.line(810, 430, 1190, 430, NAVY, 2); p.line(980, 610, 980, 120, NAVY, 2)
        arrow(p,980,430,1140,260,YELLOW,7); arrow(p,980,430,1085,490,NAVY,4)
        p.nodes.append('<path d="M980 360 A70 70 0 0 1 1032 382" fill="none" stroke="#F8E008" stroke-width="5"/>')
        p.text(1070, 248, "q", 26, NAVY, "Cambria Math", "bold")
        p.text(1098, 515, "d", 24, NAVY, "Cambria Math", "bold")
    p.save(out)

def slide03(d: dict, out: Path):
    p=Page(d,"03","casos","A mesma álgebra, seis superfícies de busca","Produtos reais ilustram a tarefa; os modelos matemáticos abaixo são esquemas didáticos, não descrições de algoritmos proprietários.")
    cards=[
        ("google-search-explanation.webp","Busca na Web","q, d ∈ ℝᵐ"),
        ("google-scholar-results.webp","Busca acadêmica","qᵀd  ·  Cited by"),
        ("google-lens-multisearch.webp","Busca visual","φ(imagem) ∈ ℝᵈ"),
        ("youtube-recommendations.png","Recomendação","sim(u, item)"),
        ("p3-ranking.png","Recuperação lexical","Aᵀq  →  D₁, D₂"),
        ("rag-blueprint-ui.png","Assistente com RAG","Top-K  →  contexto"),
    ]
    # Each panel is an image first; captions are a compact index rather than six paragraphs.
    xs=[74,462,850]; ys=[190,416]; iw,ih=344,145
    for i,(img,label,mathline) in enumerate(cards):
        col=i%3; row=i//3; x,y=xs[col],ys[row]
        p.image(x,y,iw,ih,img,"meet")
        p.line(x,y+ih+12,x+iw,y+ih+12,d["accent"],4)
        p.text(x,y+ih+42,label,23,d["fg"],"Cambria" if d["mode"]=="editorial" else "Calibri","bold")
        p.text(x,y+ih+69,mathline,18,d["body"],"Cambria Math")
    # One continuous mathematical spine connects the examples.
    p.save(out)

def slide08(d: dict, out: Path):
    p=Page(d,"08","cosseno","A direção mede semelhança; a norma remove escala","Exemplo em ℝ³ com vetores de frequência não negativos; à direita, uma busca visual real refina a imagem por texto.")
    # Project q=(1,0,1) and d1=(2,0,3) onto the x1-x3 plane. Their
    # displayed directions differ by arccos(5/sqrt(26)) ≈ 11.3 degrees.
    origin=(170,580)
    p.line(100,580,565,580,d["fg"],2); p.line(170,610,170,218,d["fg"],2)
    for x in (270,370,470,570): p.line(x,575,x,585,d["fg"],1)
    for y in (480,380,280): p.line(165,y,175,y,d["fg"],1)
    arrow(p,*origin,370,280,d["accent"],6)
    arrow(p,*origin,270,480,d["fg"],4)
    p.nodes.append(f'<path d="M216 534 A65 65 0 0 0 206 526" fill="none" stroke="{d["fg"]}" stroke-width="2"/>')
    p.text(375,265,"d₁",24,d["fg"],"Cambria Math","bold"); p.text(280,475,"q",24,d["fg"],"Cambria Math","bold"); p.text(223,523,"θ",22,d["fg"],"Cambria Math")
    p.text(105,615,"projeção no plano x₁–x₃",15,d["body"])
    p.formula("cosine-definition", 660, 190, 530, 90, r"\operatorname{sim}(u,v)=\frac{u^Tv}{\|u\|_2\|v\|_2}", "sim(u,v) = uᵀv / (‖u‖₂‖v‖₂)", 29)
    p.text(660,313,"q = (1, 0, 1)ᵀ     d₁ = (2, 0, 3)ᵀ",24,d["fg"],"Cambria Math")
    p.text(660,350,"qᵀd₁ = 1·2 + 0·0 + 1·3 = 5",22,d["body"],"Cambria Math")
    # Keep short radical expressions as editable text: LibreOffice's OMML
    # renderer places radicals poorly here. Main equations remain OMML.
    p.text(660,390,"‖q‖₂ = √2     ‖d₁‖₂ = √13",23,d["fg"],"Calibri")
    p.text(660,445,"sim(q,d₁) = 5/√26 ≈ 0,9806",26,d["fg"],"Calibri")
    p.text(660,490,"0° → 1     ·     90° → 0     ·     180° → −1",20,d["fg"],"Cambria Math","bold")
    p.text(660,519,"180° pertence ao espaço genérico; frequências lexicais vivem no ortante não negativo.",16,d["body"])
    p.image(660,540,445,95,"google-lens-multisearch.webp","meet")
    p.text(1118,585,"foto + “verde” →",15,d["fg"],"Calibri","bold")
    p.text(1118,606,"resultados visuais",15,d["fg"],"Calibri")
    p.save(out)

def slide09(d: dict, out: Path):
    p=Page(d,"09","tf–idf","TF–IDF reescala coordenadas; o ranking muda","Experimento didático da P3 (4 documentos, consulta fixa). D₂ ultrapassa D₁ após ponderação por IDF.")
    p.nodes.append('<defs><marker id="arrowhead" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0 L10 4 L0 8 Z" fill="#032D4E"/></marker></defs>')
    p.text(80,205,"COORDENADAS",15,d["fg"],"Calibri","bold",letter=1)
    p.text(80,248,"A",40,d["fg"],"Cambria Math","bold"); arrow(p,145,235,270,235,d["accent"],5)
    p.text(292,248,"D",40,d["fg"],"Cambria Math","bold"); arrow(p,355,235,480,235,d["fg"],4)
    p.text(502,248,"B = DA",35,d["fg"],"Cambria Math","bold")
    p.formula("tfidf-idf",80,278,510,72,r"w_i=1+\ln\left(\frac{n+1}{df_i+1}\right)","wᵢ = 1 + ln((n+1)/(dfᵢ+1))",26)
    p.formula("tfidf-diagonal",80,350,510,72,r"D=\operatorname{diag}(w_1,\ldots,w_m)","D = diag(w₁, …, wₘ)",27)
    p.formula("tfidf-matrix",80,422,510,68,r"B=DA", "B = DA", 30)
    p.formula("tfidf-query",80,487,510,68,r"T(q)=Dq", "T(q) = Dq", 30)
    p.text(80,584,"wᵢ ≥ 1: D é invertível; reponderar termos muda ângulos.",18,d["body"])
    p.image(630,190,555,263,"p3-ranking.png","meet")
    p.text(630,480,"P3 · ranking por cosseno",16,d["body"],"Calibri","bold")
    # Exact values from the P3 didactic run, shown in a native editable table.
    p.text(630,523,"Documento",16,d["fg"],"Calibri","bold")
    p.text(846,523,"BoW",16,d["fg"],"Calibri","bold","middle")
    p.text(970,523,"TF–IDF",16,d["fg"],"Calibri","bold","middle")
    p.text(1120,523,"Posição",16,d["fg"],"Calibri","bold","middle")
    p.line(630,533,1180,533,d["fg"],1)
    p.text(630,565,"D₁",18,d["fg"],"Calibri","bold")
    p.text(846,565,"0,7071",18,d["fg"],"Calibri","normal","middle")
    p.text(970,565,"0,5380",18,d["fg"],"Calibri","normal","middle")
    p.text(1120,565,"1º  →  2º",17,d["fg"],"Calibri","bold","middle")
    p.line(630,576,1180,576,d["fg"],1,"3 3")
    p.text(630,610,"D₂",18,d["fg"],"Calibri","bold")
    p.text(846,610,"0,5000",18,d["fg"],"Calibri","normal","middle")
    p.text(970,610,"0,5960",18,d["fg"],"Calibri","normal","middle")
    p.text(1120,610,"2º  →  1º",17,d["fg"],"Calibri","bold","middle")
    p.text(80,644,"didático · não é benchmark",16,d["body"],"Calibri","bold")
    p.save(out)

def slide14(d: dict, out: Path):
    p=Page(d,"14","svd","SVD separa orientação, escala e coordenadas","A fotografia e a visualização matricial abaixo vêm da P6; valores de posto e erro são os resultados ali calculados.")
    p.formula("svd-full",80,186,525,74,r"A_{m\times n}=U_{m\times m}\Sigma_{m\times n}V^T_{n\times n}","A = UΣVᵀ  (SVD completa)",26)
    p.text(80,276,"U ∈ ℝᵐˣᵐ  ·  Σ ∈ ℝᵐˣⁿ  ·  V ∈ ℝⁿˣⁿ",19,d["body"],"Cambria Math","bold")
    p.text(80,304,"U e V são ortogonais; Σ é diagonal retangular.",17,d["body"],"Calibri")
    p.image(80,320,530,240,"p6-svd.png","meet")
    p.text(80,580,"Matrizes efetivamente geradas na P6 (decomposição econômica).",16,d["body"])
    p.formula("svd-rank-k",650,187,540,74,r"A_k=U_k\Sigma_kV_k^T", "Aₖ = UₖΣₖVₖᵀ", 30)
    p.text(650,276,"reter k direções singulares → aproximação de posto k",20,d["body"],"Calibri","bold")
    p.image(650,302,545,220,"p6-photo.png","meet")
    p.text(650,545,"Fotografia real CC0; posto reduzido na P6.",16,d["body"])
    p.text(650,585,"LSI projeta documentos e consulta: UₖᵀA  e  Uₖᵀq",21,d["fg"],"Cambria Math","bold")
    p.text(650,617,"A P6 mostra economia de representação; não é garantia de melhor ranking universal.",16,d["body"])
    p.save(out)

def slide17(d: dict, out: Path):
    p=Page(d,"17","rag","RAG separa recuperar de gerar","Pipeline conceitual: a resposta depende tanto da recuperação quanto do modelo; recuperar contexto não garante ausência de erro.")
    p.nodes.append('<defs><marker id="arrowhead" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0 L10 4 L0 8 Z" fill="#032D4E"/></marker></defs>')
    p.text(82,203,"INDEXAÇÃO  /  fora da consulta",16,d["fg"],"Calibri","bold",letter=1)
    idx=[("Documentos",90),("Trechos",352),("Embeddings",614),("Índice vetorial",876)]
    for i,(label,x) in enumerate(idx):
        p.rect(x,220,215,72,"none",d["fg"],2)
        p.text(x+107,266,label,21,d["fg"],"Calibri","bold","middle")
        if i<3: arrow(p,x+220,255,x+254,255,d["accent"],4)
    p.text(82,348,"CONSULTA  /  recuperar primeiro, gerar depois",16,d["fg"],"Calibri","bold",letter=1)
    nodes=[("Pergunta",70),("E(p)",238),("cosseno",406),("Top-K",574),("Contexto",742),("LLM",910),("Resposta",1078)]
    group_start=len(p.nodes)
    for i,(label,x) in enumerate(nodes):
        width=130 if label != "Resposta" else 128
        color=YELLOW if label in ("cosseno","Top-K") else "none"
        p.rect(x,370,width,73,color,d["fg"],2)
        p.text(x+width/2,417,label,20,d["fg"],"Calibri","bold","middle")
        if i<len(nodes)-1: arrow(p,x+width+2,407,nodes[i+1][1]-8,407,d["fg"],3)
    # Reveal one semantic flow group, not the whole page.
    flow="".join(p.nodes[group_start:])
    p.nodes[group_start:]=[f'<g id="retrieval-context-group">{flow}</g>']
    p.image(83,472,225,140,"paper-rag.png","meet")
    p.text(82,632,"Documento de referência",15,d["body"],"Calibri","bold")
    p.formula("rag-query-embedding",350,477,270,58,r"q=E(p)","q = E(p)",25)
    p.formula("rag-passage-embedding",630,477,290,58,r"d_i=E(c_i)","dᵢ = E(cᵢ)",25)
    p.formula("rag-cosine",350,535,570,70,r"s_i=\frac{q^Td_i}{\|q\|_2\|d_i\|_2}","sᵢ = qᵀdᵢ / (‖q‖₂‖dᵢ‖₂)",27)
    p.text(955,490,"recuperação",16,d["fg"],"Calibri","bold")
    p.line(938,478,938,610,d["accent"],4)
    p.text(965,570,"geração",16,d["fg"],"Calibri","bold")
    p.text(965,603,"Contexto não elimina erros.",16,d["body"])
    p.save(out)

BUILDERS={"01_capa":slide01,"03_aplicacoes":slide03,"08_cosseno":slide08,"09_tfidf":slide09,"14_svd":slide14,"17_rag":slide17}

def main():
    # Reuse only scientific figures already committed in the project's P3/P6 phases.
    shared={
        "p3-ranking.png": REPO/"figuras/p3/07_comparacao_rankings_bow_tfidf.png",
        "p6-svd.png": REPO/"figuras/p6/01_decomposicao_svd_visual.png",
        "p6-photo.png": REPO/"figuras/p6/06_compressao_imagem_svd.png",
    }
    for deck,d in DIRECTIONS.items():
        project=ROOT/"prototipos"/deck
        svgs=project/"svg_output"; images=project/"images"
        svgs.mkdir(parents=True,exist_ok=True); images.mkdir(parents=True,exist_ok=True)
        for name,src in shared.items(): shutil.copy2(src,images/name)
        for name in ("google-search-explanation.webp","google-scholar-results.webp","google-lens-multisearch.webp","youtube-recommendations.png"):
            shutil.copy2(ROOT/"assets/capturas"/name,images/name)
        shutil.copy2(ROOT/"assets/capturas/nvidia-rag-ui.png",images/"rag-blueprint-ui.png")
        # A real scholarly source page is used as the source-document visual for RAG.
        shutil.copy2(ROOT/"assets/capturas/paper-rag.png",images/"paper-rag.png")
        for slug,fn in BUILDERS.items():
            out=svgs/f"{slug}.svg"
            fn(d,out)
        # A single, deliberately quiet native appear effect on the retrieval/construction flow.
        animation_config={"version":1,"slides":{"17_rag":{"groups":{"retrieval-context-group":{"effects":[{"effect":"entrance_fade","order":1,"duration":0.35,"trigger":"on-click"}]}}}}}
        (project/"animations.json").write_text(json.dumps(animation_config,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

if __name__ == "__main__": main()
