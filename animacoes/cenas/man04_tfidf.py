"""A geometria de uma diagonal e o ranking observado na P3."""
import numpy as np
from manim import Arc, Arrow, FadeIn, Indicate, Line, Transform, VGroup

from animacoes.dados_cientificos import ranking_p3
from animacoes.identidade_visual import (
    AZUL, CINZA, LARANJA, LINHA, VERDE, CenaEditorial, decimal, formula, texto
)


class Man04(CenaEditorial):
    def construct(self):
        self.abrir(4, "TF-IDF", "Ponderar termos muda a geometria")
        definicoes = VGroup(
            texto("TF    Conta o termo em cada documento.", 37, AZUL),
            texto("DF    Conta em quantos documentos o termo aparece.", 37, AZUL),
            texto("IDF   Dá mais peso a termos raros na coleção.", 37, AZUL),
        ).arrange(direction=np.array([0, -1, 0]), aligned_edge=np.array([-1, 0, 0]), buff=0.52)
        self.play(FadeIn(definicoes), run_time=0.6)
        self.wait(2.15)

        origem = np.array([-5.2, -1.8, 0.0])
        passo = 0.37
        matriz = np.diag([1, 2.5])
        q, da, db = np.array([[1, 1], [3, 1], [1, 4]])
        # A grade tem alcance menor que o subconjunto de vetores no eixo vertical.
        def ponto(x, y):
            return origem + passo * np.array([x, y, 0])

        def geometria(d):
            v_pos, h_pos = np.diag(d)
            grade = VGroup(*[
                Line(ponto(i*v_pos, 0), ponto(i*v_pos, 4.0 * h_pos), color=LINHA)
                for i in range(13)
            ], *[
                Line(ponto(0, j*h_pos), ponto(12 * v_pos, j*h_pos), color=LINHA)
                for j in range(5)
            ])
            # Escala comum aos vetores em ambas as vistas.
            vetores = [d @ v for v in (q, da, db)]
            angulos = [np.arctan2(v[1], v[0]) for v in vetores]
            grade.add(*[Arrow(origem, ponto(*v), buff=0, color=c, stroke_width=5)
                        for v, c in zip(vetores, (LARANJA, AZUL, AZUL))])
            grade.add(Arc(radius=.45, start_angle=angulos[1], angle=angulos[0]-angulos[1],
                          arc_center=origem, color=AZUL, stroke_width=3),
                      Arc(radius=.67, start_angle=angulos[0], angle=angulos[2]-angulos[0],
                          arc_center=origem, color=VERDE, stroke_width=3))
            for v, rot, cor, ajuste in zip(vetores, ("q", "d_a", "d_b"), (LARANJA, AZUL, AZUL),
                                             ([0.27, 0.02, 0], [0.34, -0.05, 0], [-0.31, 0.13, 0])):
                grade.add(formula(rot, tamanho=30, cor=cor).move_to(ponto(*v) + ajuste))
            return grade

        inicial = geometria(np.eye(2))
        final = geometria(matriz)
        eq = formula(r"D=\begin{bmatrix}1&0\\0&2{,}5\end{bmatrix},\quad T(x)=Dx", tamanho=45).move_to([2.5, 0.95, 0])
        rotulo = texto("Exemplo geométrico ilustrativo", 29, CINZA).move_to([2.5, -0.02, 0])
        nota = self.nota("Quando o eixo vertical estica, as aberturas entre os vetores mudam.")
        self.trocar([definicoes], [inicial, eq, rotulo, nota])
        self.wait(0.8)
        self.play(Transform(inicial, final), run_time=1.75)
        self.wait(1.0)

        a = formula(r"A=\begin{bmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{bmatrix}", tamanho=53).move_to([-3.8, 0.2, 0])
        b = formula(r"B=DA=\begin{bmatrix}w_1a_{11}&w_1a_{12}\\w_2a_{21}&w_2a_{22}\end{bmatrix}", tamanho=53).move_to([2.88, 0.2, 0])
        diagonal = formula(r"D=\operatorname{diag}(w_1,\ldots,w_m)", tamanho=47,
                           cor=AZUL).set_y(1.53)
        relacao = self.nota("Cada linha recebe o peso de seu termo. A consulta também é ponderada.")
        self.trocar([inicial, eq, rotulo, nota], [diagonal, a, b, relacao])
        self.wait(2.0)

        bow, tfidf = ranking_p3()
        rot = texto("P3   /   CONSULTA “dados rede”   /   TABELA PARCIAL", 27, CINZA).set_y(1.87)
        metodo = texto("Bag of Words + cosseno", 36, AZUL).set_y(1.15)

        def linha(i, escore, pos, lider=False):
            y = 0.35 - pos * 1.02
            cor = VERDE if lider else AZUL
            return VGroup(
                texto(f"{pos + 1}º", 30, CINZA).move_to([-3.84, y, 0]),
                formula(rf"D_{i + 1}", cor=cor).move_to([-2.22, y, 0]),
                Line([-1.4, y, 0], [-1.4 + 5.0*escore, y, 0], color=cor, stroke_width=11),
                formula(decimal(escore), cor=cor).move_to([3.25, y, 0]),
            )

        d1, d2 = linha(0, bow[0], 0, True), linha(1, bow[1], 1)
        self.trocar([diagonal, a, b, relacao], [rot, metodo, d1, d2])
        self.wait(1.3)
        # Os cartões trocam de linha. Os algarismos entram após o movimento.
        self.play(d1.animate.shift(np.array([0, -1.02, 0])),
                  d2.animate.shift(np.array([0, 1.02, 0])), run_time=.85)
        metodo_tfidf = texto("TF-IDF + cosseno", 36, AZUL).set_y(1.15)
        d1_tfidf, d2_tfidf = linha(0, tfidf[0], 1), linha(1, tfidf[1], 0, True)
        self.trocar([d1, d2, metodo], [d1_tfidf, d2_tfidf, metodo_tfidf], .5)
        fim = self.nota("D2 assume o primeiro lugar. Uma mudança no escore pode trocar a ordem.", VERDE)
        self.play(FadeIn(fim), Indicate(d2_tfidf[1], color=VERDE), run_time=0.6)
        self.wait(3.4)
