"""Fatores da SVD, truncamento e projeção ortogonal em três módulos."""
import numpy as np
from manim import (
    Arrow, Circle, Create, DashedLine, Dot, FadeIn, FadeOut, Line, Polygon, Rotate, Transform, VGroup, VMobject,
)

from animacoes.dados_cientificos import svd_didatica
from animacoes.identidade_visual import AZUL, CINZA, LARANJA, LINHA, VERDE, CenaEditorial, decimal, formula, texto
from src.svd import coordenadas_reduzidas, projetar_no_espaco_original


def figura(origem, matriz):
    def p(x, y):
        return origem + np.r_[0.62 * matriz @ [x, y], 0]

    malha = VGroup(*[
        Line(p(-1.2, v), p(1.2, v), color=LINHA, stroke_width=1.7) for v in np.linspace(-1.2, 1.2, 7)
    ], *[
        Line(p(v, -1.2), p(v, 1.2), color=LINHA, stroke_width=1.7) for v in np.linspace(-1.2, 1.2, 7)
    ])
    contorno = Circle(radius=0.62, stroke_width=4.5, color=AZUL, fill_color=AZUL, fill_opacity=0.07)
    contorno.apply_matrix(matriz).shift(origem)
    return malha.add(contorno, Arrow(origem, p(1, 0), buff=0, color=LARANJA, stroke_width=4),
                     Arrow(origem, p(0, 1), buff=0, color=VERDE, stroke_width=4))


class ModulosSVD(CenaEditorial):
    def geometria(self):
        a, u, s, vt = svd_didatica()
        centro = np.array([-3.48, .05, 0])
        transformacao = figura(centro, np.eye(2))
        equacao = formula(r"A=U\Sigma V^T", tamanho=64, cor=AZUL).move_to([2.95, 1.42, 0])
        matriz = formula(r"A=\begin{bmatrix}3&1\\0&2\end{bmatrix}", tamanho=50).move_to([2.95, -0.98, 0])
        passo = texto("Círculo unitário e malha", 32, AZUL).move_to([2.95, 0.35, 0])
        self.play(FadeIn(transformacao), FadeIn(equacao), FadeIn(matriz), FadeIn(passo), run_time=.7)
        self.wait(.8)
        etapas = (
            (Rotate(transformacao, angle=np.arctan2(vt[1, 0], vt[0, 0]), about_point=centro),
             "mudança ortogonal", r"V^T"),
            (Transform(transformacao, figura(centro, np.diag(s) @ vt)),
             "escalas singulares", r"\Sigma"),
            (Rotate(transformacao, angle=np.arctan2(u[1, 0], u[0, 0]), about_point=centro),
             "orientação final", r"U"),
        )
        for operacao, legenda, fator in etapas:
            rot = VGroup(formula(fator, tamanho=43, cor=LARANJA), texto(legenda, 33, AZUL))
            rot.arrange(buff=.24).move_to(passo)
            self.play(operacao, FadeOut(passo), FadeIn(rot), run_time=.88)
            passo = rot
            self.wait(.46)
        nota = self.nota("Fatores ortogonais giram ou refletem. Aqui, os dois são rotações.")
        comparacao = formula(r"U\Sigma V^T=A", tamanho=50, cor=VERDE).move_to(matriz)
        direto = figura(centro, a)[14].copy().set_fill(opacity=0).set_stroke(VERDE, width=2.3)
        self.play(Create(direto), Transform(matriz, comparacao), FadeIn(nota), run_time=.55)
        self.wait(1.8)
        return transformacao, equacao, matriz, passo, direto, nota

    def truncamento(self, anteriores=()):
        _, u, s, vt = svd_didatica()
        eq = formula(r"A_k=U_k\Sigma_kV_k^T", tamanho=55, cor=AZUL).set_y(1.77)
        parcelas = VGroup(*[
            formula(rf"\sigma_{i+1}u_{i+1}v_{i+1}^T", tamanho=51,
                    cor=VERDE if i == 0 else AZUL).move_to([x, .96, 0])
            for i, x in enumerate([-3.0, 3.0])
        ])
        sigmas = VGroup(*[
            formula(rf"\sigma_{i+1}\approx " + decimal(s[i], 3), tamanho=39).move_to([x, .25, 0])
            for i, x in enumerate([-3.0, 3.0])
        ])
        t = np.linspace(0, 2*np.pi, 129)
        circulo = np.stack([np.cos(t), np.sin(t)])
        origem = np.array([0.0, -1.32, 0.0])

        def contorno(k):
            mat = (u[:, :k] * s[:k]) @ vt[:k]
            pts = (0.56 * mat @ circulo).T
            return VMobject(color=VERDE, stroke_width=4).set_points_as_corners(
                [origem + np.r_[p, 0] for p in pts]
            )

        forma = contorno(1)
        posto = formula(r"k=1", tamanho=49, cor=VERDE).move_to([4.35, -1.28, 0])
        nota = self.nota("Com um componente, a imagem do círculo vira um segmento.")
        self.trocar(anteriores, [eq, parcelas[0], sigmas[0], forma, posto, nota], .65)
        self.wait(2.15)
        nota2 = self.nota("Ao somar o segundo componente, a elipse completa reaparece.")
        self.play(FadeIn(parcelas[1]), FadeIn(sigmas[1]), Transform(forma, contorno(2)),
                  Transform(posto, formula(r"k=2", tamanho=49, cor=VERDE).move_to(posto)),
                  FadeOut(nota), FadeIn(nota2), run_time=.95)
        self.wait(2.0)
        return eq, *parcelas, *sigmas, forma, posto, nota2

    def projecao(self, anteriores=()):
        # Vista paralela oblíqua do plano xy em R³. Cada ponto mantém o mesmo
        # par x,y na projeção e perde a componente na direção ortogonal e3.
        base = np.eye(3)[:, :2]
        pontos = np.array([[-1.25, -.52, .8], [-.25, .55, 1.0],
                           [.57, -.4, 1.55], [1.20, .42, .65]]).T
        reduzidos = coordenadas_reduzidas(base, pontos)
        projetados = projetar_no_espaco_original(base, pontos)
        mapa = np.array([[1.32, -.61, 0], [.05, .63, 1.03]])
        centro = np.array([-3.0, -.59, 0])

        def vista(p):
            return centro + np.r_[mapa @ p, 0]

        plano = Polygon(*(vista(p) for p in ((-1.8, -1.1, 0), (1.8, -1.1, 0),
                                              (1.8, 1.1, 0), (-1.8, 1.1, 0))),
                        color=AZUL, stroke_width=2, fill_color=AZUL, fill_opacity=.09)
        fontes = VGroup(*(Dot(vista(p), radius=.075, color=AZUL) for p in pontos.T))
        alvos = VGroup(*(Dot(vista(p), radius=.078, color=VERDE) for p in projetados.T))
        residuos = VGroup(*(DashedLine(vista(p), vista(q), color=LARANJA, stroke_width=3.8)
                            for p, q in zip(pontos.T, projetados.T)))
        base_label = texto("Plano das duas direções", 28, AZUL).move_to([-3.0, -1.72, 0])
        eq = formula(r"P_k=U_kU_k^T", tamanho=55, cor=AZUL).move_to([3.35, 1.6, 0])
        descricoes = VGroup(
            formula(r"U_k^Tx\in\mathbb{R}^2", tamanho=42),
            texto("Coordenadas na base reduzida", 27, CINZA),
            formula(r"P_kx\in\mathbb{R}^3", tamanho=42, cor=VERDE),
            texto("Projeção no espaço original", 27, VERDE),
            formula(r"x-P_kx", tamanho=42, cor=LARANJA),
            texto("Componente ortogonal descartada", 27, LARANJA),
        ).arrange(direction=np.array([0, -1, 0]), buff=.16).move_to([3.33, -.42, 0])
        nota = self.nota("Direções ortogonais ajudam a reduzir a dimensão em imagens e em busca.", VERDE)
        assert np.allclose(base @ reduzidos, projetados)
        self.trocar(anteriores, [plano, fontes, eq, base_label], .72)
        self.wait(.9)
        self.play(Create(residuos), FadeIn(descricoes), run_time=.9)
        copias = fontes.copy()
        self.add(copias)
        self.play(Transform(copias, alvos), FadeIn(nota), run_time=.75)
        self.wait(3.85)


class Man06(ModulosSVD):
    def construct(self):
        self.abrir(6, "Decomposição em valores singulares", "Uma matriz, três operações")
        geometria = self.geometria()
        truncamento = self.truncamento(geometria)
        self.projecao(truncamento)


class Man06A(ModulosSVD):
    def construct(self):
        self.abrir(6, "SVD / Geometria", "Do círculo à elipse")
        self.geometria()


class Man06B(ModulosSVD):
    def construct(self):
        self.abrir(6, "SVD / Truncamento", "O que muda ao selecionar componentes?")
        self.truncamento()


class Man06C(ModulosSVD):
    def construct(self):
        self.abrir(6, "SVD / Projeção", "O que se perde na projeção?")
        self.projecao()
