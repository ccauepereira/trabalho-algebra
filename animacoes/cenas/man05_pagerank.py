"""Grafo P5, colunas da matriz e iteração até a distribuição estacionária."""
import numpy as np
from manim import Arrow, Circle, CurvedArrow, FadeIn, FadeOut, Indicate, Line, Transform, VGroup

from animacoes.dados_cientificos import ARESTAS_P5, pagerank_p5
from animacoes.identidade_visual import AZUL, CINZA, LINHA, VERDE, CenaEditorial, decimal, formula, texto

PONTOS = np.array([[-5.5, 0.33, 0], [-4.55, 1.55, 0], [-3.51, -0.22, 0],
                   [-2.05, 1.15, 0], [-1.61, -1.65, 0], [-0.23, 0.78, 0]])


def grafo_p5():
    arcos = {}
    for i, j in ARESTAS_P5:
        p, q = PONTOS[[i, j]]
        if (j, i) in ARESTAS_P5:
            v = (q - p) / np.linalg.norm(q - p)
            normal = np.array([-v[1], v[0], 0])
            arcos[i, j] = CurvedArrow(p + 0.31*v + 0.16*normal, q - 0.34*v + 0.16*normal,
                                      angle=-0.36, color=CINZA, stroke_width=2.6, tip_length=.16)
        else:
            arcos[i, j] = Arrow(p, q, buff=0.36, color=CINZA, stroke_width=2.5, tip_length=.16)
    nos = VGroup()
    for i, ponto in enumerate(PONTOS):
        cor = VERDE if i == 2 else AZUL
        nos.add(VGroup(Circle(radius=.32, color=cor, fill_color="#FFFDFA", fill_opacity=1),
                       formula(rf"P_{i+1}", tamanho=32, cor=cor)).move_to(ponto))
    return arcos, nos


def barras(valores, iteracao):
    linhas = VGroup(formula(rf"r^{{({iteracao})}}", tamanho=44, cor=AZUL).move_to([3.2, 1.93, 0]))
    for i, valor in enumerate(valores):
        y = 1.20 - .54*i
        cor = VERDE if i == 2 else AZUL
        linhas.add(VGroup(
            formula(rf"P_{i+1}", tamanho=29, cor=cor).move_to([1.0, y, 0]),
            Line([1.48, y, 0], [5.25, y, 0], color=LINHA, stroke_width=2),
            Line([1.48, y, 0], [1.48 + 9.3*valor, y, 0], color=cor, stroke_width=10),
            formula(decimal(valor, 3), tamanho=30, cor=cor).move_to([5.83, y, 0]),
        ))
    return linhas


class Man05(CenaEditorial):
    def construct(self):
        self.abrir(5, "PageRank clássico", "Como os links distribuem importância?")
        p, _, _, hist = pagerank_p5()
        arcos, nos = grafo_p5()
        setas = VGroup(*arcos.values())
        entrada = texto("As setas saem da página\nque contém o link.", 35, AZUL).move_to([3.3, 0.77, 0])
        nota = self.nota("Rede didática de seis páginas do experimento P5.")
        self.play(FadeIn(setas), FadeIn(nos), FadeIn(entrada), FadeIn(nota), run_time=0.8)
        self.wait(1.15)

        matriz = VGroup(
            formula(rf"P_{{2,1}}=P_{{3,1}}=\frac{{1}}{{{round(1/p[1,0])}}}", tamanho=49, cor=AZUL),
            texto("A coluna 1 reparte a saída de P1.\nP6 não tem saída e usa distribuição uniforme.", 28, CINZA),
            formula(r"M=0{,}85P+0{,}15\,\frac{\mathbf{1}\mathbf{1}^T}{6}", tamanho=44),
        ).arrange(direction=np.array([0, -1, 0]), buff=.44).move_to([3.32, 0.02, 0])
        self.play(FadeOut(entrada), FadeIn(matriz), Indicate(nos[0], color=AZUL),
                  *[arcos[e].animate.set_color(AZUL).set_stroke(width=5) for e in ((0, 1), (0, 2))],
                  run_time=0.85)
        self.wait(2.3)

        vetor = barras(hist[0], 0)
        eq = formula(r"r^{(k+1)}=Mr^{(k)}", tamanho=45).move_to([3.28, -2.12, 0])
        inicial = self.nota("O vetor inicial distribui igualmente a massa entre as seis páginas.")
        self.trocar([matriz, nota], [vetor, eq, inicial], 0.65)
        self.wait(1.05)
        andamento = self.nota("A cada passo, M redistribui a massa. As barras mostram os valores reais.")
        self.trocar([inicial], [andamento], 0.4)
        for k in [1, 2, 3, 6, 15, len(hist) - 1]:
            proximo = barras(hist[k], k)
            self.play(*(Transform(linha[2], nova[2]) for linha, nova in zip(vetor[1:], proximo[1:])),
                      run_time=.55)
            self.remove(vetor)
            self.add(proximo)
            vetor = proximo
            self.wait(.43)
        estavel = formula(r"Mr=r=1\cdot r", tamanho=52, cor=VERDE).move_to([3.28, -2.12, 0])
        fim = self.nota("O vetor estacionário é um autovetor de M para o autovalor 1.", VERDE)
        self.trocar([eq, andamento], [estavel, fim], .65)
        self.wait(3.2)
