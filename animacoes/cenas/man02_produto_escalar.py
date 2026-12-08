"""Pares de coordenadas e um documento com escala duplicada."""
from manim import DOWN, LEFT, RIGHT, Arrow, Create, DashedLine, Dot, FadeIn, Indicate, Line, VGroup

from animacoes.identidade_visual import AZUL, CINZA, LARANJA, LINHA, VERDE, CenaEditorial, formula, texto


class Man02(CenaEditorial):
    def construct(self):
        self.abrir(2, "Produto escalar", "O que muda quando o documento dobra?")
        q = formula(r"q=\begin{bmatrix}1\\0\\1\end{bmatrix}", cor=LARANJA).move_to([-2.5, 0.65, 0])
        d = formula(r"d_1=\begin{bmatrix}2\\0\\3\end{bmatrix}", cor=AZUL).move_to([-0.2, 0.65, 0])
        termos = VGroup(*[texto(t, 27, CINZA) for t in ("computação", "futebol", "matemática")])
        termos.arrange(direction=DOWN, aligned_edge=LEFT, buff=0.27).move_to([-4.9, 0.65, 0])
        nota = self.nota("Consulta e documento usam as mesmas coordenadas.")
        self.play(FadeIn(termos), FadeIn(q), FadeIn(d), FadeIn(nota), run_time=0.85)
        self.wait(1.1)

        produtos = VGroup()
        for i, parcela in enumerate((r"1(2)", r"0(0)", r"1(3)")):
            y = 1.16 - i * 0.5
            par = Line([-1.72, y, 0], [-0.56, y, 0], color=LINHA, stroke_width=2)
            num = formula(parcela, tamanho=40).move_to([1.87, y, 0])
            produtos.add(par, num)
            self.play(Create(par), FadeIn(num), run_time=0.45)
        soma = formula(r"q^Td_1=1(2)+0(0)+1(3)=5", tamanho=55, cor=VERDE).set_y(-1.43)
        self.play(FadeIn(soma), run_time=0.6)
        self.wait(1.15)

        origem = [0.2, -1.92, 0]
        ponta = [1.62, 0.21, 0]
        longa = [3.04, 2.34, 0]
        eixos = VGroup(Line([-0.15, -1.92, 0], [4.73, -1.92, 0], color=LINHA),
                       Line([0.2, -2.17, 0], [0.2, 2.34, 0], color=LINHA))
        nomes = VGroup(texto("computação", 23, CINZA).move_to([4.42, -2.2, 0]),
                       texto("matemática", 23, CINZA).move_to([-0.66, 2.10, 0]))
        seta = Arrow(origem, ponta, buff=0, color=AZUL)
        rot_d = formula(r"d_1", tamanho=38, cor=AZUL).next_to(seta.get_end(), RIGHT + 0.5 * DOWN, buff=0.12)
        nota2 = self.nota("Futebol vale zero nos dois vetores. Veja o plano das outras coordenadas.")
        dobrado = formula(r"2d_1=\begin{bmatrix}4\\0\\6\end{bmatrix}", tamanho=55, cor=AZUL).move_to([-3.48, 0.82, 0])
        escore = formula(r"q^T(2d_1)=2\cdot5=10", tamanho=49, cor=VERDE).move_to([-3.48, -1.15, 0])
        self.trocar([termos, q, d, produtos, soma, nota], [eixos, nomes, seta, rot_d, nota2], 0.85)
        self.wait(0.85)
        guia = DashedLine(origem, longa, color=LINHA)
        self.add(guia)
        self.bring_to_front(seta, rot_d)
        seta_longa = Arrow(origem, longa, buff=0, color=AZUL, stroke_width=4)
        rot_longa = formula(r"2d_1", tamanho=38, cor=AZUL).move_to([3.68, 2.01, 0])
        self.play(seta.animate.become(seta_longa), FadeIn(rot_longa), FadeIn(dobrado), run_time=1.15)
        marca = Dot(ponta, radius=.058, color=AZUL)
        self.play(FadeIn(escore), FadeIn(marca), Indicate(rot_d, color=AZUL), run_time=0.75)
        fim = self.nota("Mesma direção, produto dobrado. E se comparássemos só o alinhamento?", VERDE)
        self.trocar([nota2], [fim], 0.45)
        self.wait(2.5)
