"""Recuperação P8 com 48 escores medidos e geração conceitual."""
import numpy as np
from manim import Arrow, DashedLine, FadeIn, Indicate, Line, Rectangle, Transform, VGroup

from animacoes.dados_cientificos import recorte_p8
from animacoes.identidade_visual import (
    AZUL, CINZA, LARANJA, LINHA, VERDE, CenaEditorial, cartao, decimal, formula, texto
)


def grafico(consulta, limiar):
    escores = sorted(consulta["escores"], reverse=True)
    zero = -0.96
    escala = 2.72
    eixo = Line([-5.6, zero, 0], [2.17, zero, 0], color=LINHA, stroke_width=2.3)
    corte = DashedLine([-5.6, zero + escala*limiar, 0], [2.17, zero + escala*limiar, 0],
                       color=LARANJA, stroke_width=2.3, dash_length=.08)
    rotulo = formula(r"\tau=0{,}45", tamanho=28, cor=LARANJA).move_to([1.42, .52, 0])
    barras = VGroup()
    for i, s in enumerate(escores):
        cor = VERDE if i < 3 and consulta["evidencia"] else AZUL if i < 3 else "#ABB9C3"
        barras.add(Rectangle(width=.125, height=max(abs(s)*escala, .003), stroke_width=0,
                             fill_opacity=1, fill_color=cor).move_to([-5.47 + i*.157, zero+s*escala/2, 0]))
    return VGroup(eixo, corte, rotulo), barras


def resumo(consulta, chave):
    topo = consulta["top"]
    titulo = texto(f"{chave}   /   TOP-3 RECUPERADO", 26, AZUL)
    linhas = [VGroup(texto(par["trecho"], 28, AZUL), formula(decimal(par["escore"]), tamanho=34))
              .arrange(buff=.3) for par in topo]
    veredito = texto("Evidência suficiente" if consulta["evidencia"] else "Evidência insuficiente",
                     31, VERDE if consulta["evidencia"] else LARANJA)
    return VGroup(titulo, *linhas, veredito).arrange(direction=np.array([0, -1, 0]), buff=.30).move_to([4.2, -.03, 0])


class Man07(CenaEditorial):
    def construct(self):
        self.abrir(7, "RAG / Geração aumentada por recuperação", "Como a pergunta encontra seus trechos?")
        dados = recorte_p8()
        q1, q4 = (dados["consultas"][chave] for chave in ("Q1", "Q4"))
        pergunta = cartao(texto("Como o PageRank trata páginas\nsem links de saída e qual\no papel do fator alfa?", 32, LARANJA), 6.05, 1.94).move_to([-3.24, .45, 0])
        documentos = cartao(texto("Matriz de transição\nMatriz Google\nOutros trechos da coleção", 32, AZUL), 5.25, 1.94).move_to([3.43, .45, 0])
        pergunta_label = texto("PERGUNTA REAL DA P8", 24, LARANJA).move_to([-3.24, 1.72, 0])
        colecao_label = texto("COLEÇÃO DE 48 TRECHOS", 24, AZUL).move_to([3.43, 1.72, 0])
        self.play(*(FadeIn(o) for o in (pergunta, documentos, pergunta_label, colecao_label)), run_time=.65)
        self.wait(1.5)
        mapeamento = VGroup(
            formula(r"q=E(p)", tamanho=61, cor=LARANJA).move_to([-3.2, .75, 0]),
            formula(r"d_i=E(c_i)", tamanho=60, cor=AZUL).move_to([3.0, .75, 0]),
        )
        matriz = formula(r"D=[d_1\ \ d_2\ \ \cdots\ \ d_{48}]\in\mathbb{R}^{384\times 48}",
                         tamanho=47, cor=AZUL).set_y(-.6)
        nota = self.nota("Um codificador neural E gera um vetor para cada pergunta ou trecho.")
        self.trocar([pergunta, documentos, pergunta_label, colecao_label], [mapeamento, matriz, nota], .65)
        self.wait(1.65)

        eq = formula(r"s=\widehat D^T\widehat q\in\mathbb{R}^{48}", tamanho=53, cor=VERDE).set_y(1.65)
        normal = self.nota("Normalizamos cada vetor. Um produto matricial calcula os 48 cossenos.")
        eixo, barras = grafico(q1, dados["limiar"])
        lista = resumo(q1, "Q1")
        rot = texto("48 ESCORES REAIS  /  ORDEM DECRESCENTE", 22, CINZA).move_to([-2.72, -1.63, 0])
        self.trocar([mapeamento, matriz, nota], [eq, normal, eixo, rot], .65)
        self.play(*(FadeIn(barra, shift=np.array([0, -.06, 0])) for barra in barras),
                  FadeIn(lista), run_time=.75)
        self.wait(1.8)
        regra = self.nota("Top-3 escolhe os trechos. O melhor escore é comparado ao limiar.")
        self.trocar([normal], [regra], .5)
        self.play(Indicate(lista[1], color=VERDE), run_time=.6)
        self.wait(1.2)
        _, outras = grafico(q4, dados["limiar"])
        q4_label = texto("Q4  /  Férias e bolsa no IFCE", 28, LARANJA).move_to([-2.5, -2.22, 0])
        self.play(Transform(barras, outras), Transform(lista, resumo(q4, "Q4")), FadeIn(q4_label), run_time=.72)
        self.wait(1.4)

        contexto = cartao(texto("RECUPERAÇÃO  /  Q1\nTop-3 e pergunta\nformam o contexto.", 33, VERDE), 5.0, 2.00).move_to([-3.38, .08, 0])
        geracao = cartao(texto("GERAÇÃO  /  CONCEITUAL\nUm modelo de linguagem\nreceberia o contexto.", 32, AZUL), 5.35, 2.00).move_to([3.38, .08, 0])
        seta = Arrow(contexto.get_right(), geracao.get_left(), buff=.15, color=VERDE)
        fim = self.nota("A recuperação seleciona possíveis evidências. A geração precisa avaliá-las.", VERDE)
        self.trocar([eixo, barras, lista, eq, rot, regra, q4_label], [contexto, seta, geracao, fim], .75)
        self.wait(3.15)
