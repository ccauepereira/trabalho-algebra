"""Normalização ao longo de raios e casos angulares de referência."""
import numpy as np
from manim import Arc, Arrow, Circle, Create, FadeIn, Line, VGroup

from animacoes.identidade_visual import AZUL, CINZA, LARANJA, LINHA, VERDE, CenaEditorial, formula, texto


def seta(centro, vetor, cor):
    return Arrow(centro, centro + np.r_[vetor, 0], buff=0, color=cor, stroke_width=5)


class Man03(CenaEditorial):
    def construct(self):
        self.abrir(3, "Similaridade", "O cosseno compara direções")
        centro = np.array([-4.0, -1.05, 0.0])
        q, d = np.array([1, 1]), np.array([2, 3])
        unit = lambda x: x / np.linalg.norm(x)
        escala = 0.47
        eixo = VGroup(Line(centro - [1.55, 0, 0], centro + [2.75, 0, 0], color=LINHA),
                      Line(centro - [0, 1.45, 0], centro + [0, 3.25, 0], color=LINHA))
        longo = seta(centro, 2 * escala * d, AZUL)
        medio = seta(centro, escala * d, AZUL)
        consulta = seta(centro, 1.35 * q, LARANJA)
        a_q = np.arctan2(*q[::-1])
        a_d = np.arctan2(*d[::-1])
        arco = Arc(radius=0.63, start_angle=a_q, angle=a_d-a_q, arc_center=centro, color=VERDE, stroke_width=5)
        rotulos = VGroup(
            formula(r"2d_1", cor=AZUL, tamanho=37).move_to([-1.9, 1.89, 0]),
            formula(r"d_1", cor=AZUL, tamanho=37).move_to([-3.49, 0.53, 0]),
            formula(r"q", cor=LARANJA, tamanho=37).move_to([-2.38, 0.26, 0]),
        )
        inicio = texto("Os comprimentos diferem.\nO ângulo mede a abertura.", 37, AZUL).move_to([2.7, 0.64, 0])
        self.play(FadeIn(eixo), Create(longo), Create(medio), Create(consulta), FadeIn(rotulos),
                  Create(arco), FadeIn(inicio), run_time=1.2)
        self.wait(1.25)
        raio = 1.18
        circulo = Circle(radius=raio, color=LINHA, stroke_width=3).move_to(centro)
        raio_unitario = texto("Círculo unitário", 24, CINZA).move_to([-4.0, -2.61, 0])
        norma = formula(r"\hat u=\frac{u}{\|u\|_2},\qquad \hat v=\frac{v}{\|v\|_2}", tamanho=46).move_to([2.65, 1.14, 0])
        identidade = formula(r"\widehat{2d_1}=\hat d_1", tamanho=51, cor=AZUL).move_to([2.65, 0.03, 0])
        self.trocar([inicio, rotulos], [circulo, raio_unitario, norma], 0.65)
        self.play(longo.animate.become(seta(centro, raio * unit(d), AZUL)),
                  medio.animate.become(seta(centro, raio * unit(d), AZUL)),
                  consulta.animate.become(seta(centro, raio * unit(q), LARANJA)),
                  FadeIn(identidade), run_time=1.5)
        self.wait(1)
        sim = formula(r"\operatorname{sim}(u,v)=\frac{u^Tv}{\|u\|_2\|v\|_2}=\cos\theta", tamanho=46).move_to([2.62, 1.13, 0])
        exemplo = formula(r"\operatorname{sim}(q,d_1)=\frac{5}{\sqrt{26}}\approx0{,}9806", tamanho=48, cor=VERDE).move_to([2.62, -0.25, 0])
        self.trocar([norma, identidade], [sim, exemplo], 0.65)
        self.wait(2.3)

        pares = VGroup()
        for x, graus, escore in zip([-4.2, 0, 4.2], [0, 90, 180], [1, 0, -1]):
            o = np.array([x, 0.37, 0.0])
            t = np.deg2rad(graus)
            pares.add(Circle(radius=1.1, color=LINHA).move_to(o),
                      seta(o, np.array([1.05, 0]), LARANJA),
                      seta(o, (0.79 if graus == 0 else 1.05) * np.array([np.cos(t), np.sin(t)]), AZUL),
                      formula(rf"{graus}^\circ:\quad {escore}", tamanho=51).move_to([x, -1.51, 0]))
        observacao = texto("O caso de oposição vale para vetores reais genéricos.", 27, CINZA).set_y(-2.36)
        nota = self.nota("O cosseno compara alinhamento e é indefinido para vetor nulo.", VERDE)
        self.trocar([eixo, longo, medio, consulta, arco, circulo, raio_unitario, sim, exemplo],
                    [pares, observacao, nota], 0.9)
        self.wait(3.6)
