"""Cinco tokens viram três coordenadas."""
from collections import Counter

from manim import FadeIn, FadeOut, Indicate, TransformFromCopy, VGroup

from animacoes.identidade_visual import (
    AZUL, CINZA, VERDE, CenaEditorial, cartao, coluna, formula, texto
)

PALAVRAS = "matemática matemática matemática computação computação".split()
VOCABULARIO = ("computação", "futebol", "matemática")
CORES = {"matemática": AZUL, "computação": "#475B88", "futebol": CINZA}


class Man01(CenaEditorial):
    def construct(self):
        self.abrir(1, "Representação vetorial", "Como transformar um texto em vetor?")
        rotulo = texto("DOCUMENTO 1  /  CINCO PALAVRAS", 24, CINZA).set_y(1.57)
        fichas = [texto(p, 32, CORES[p]) for p in PALAVRAS]
        pagina = cartao(VGroup().add(*fichas).arrange(buff=0.24), 12.45, 1.05).set_y(0.63)
        nota = self.nota("Bag of Words conta as ocorrências de cada termo do vocabulário.")
        self.play(FadeIn(rotulo), FadeIn(pagina), FadeIn(nota), run_time=0.8)
        self.wait(1.2)

        xs = [-4.1, 0, 4.1]
        grupos = []
        for x, termo in zip(xs, VOCABULARIO):
            grupo = cartao(texto(termo, 33, CORES[termo]), 3.55, 0.75).move_to([x, 1.28, 0])
            grupos.append(grupo)
        self.remove(pagina)
        self.add(pagina[0], *fichas)
        destinos = {"computação": iter([0.35, -0.20]), "matemática": iter([0.35, -0.20, -0.75])}
        movimentos = [ficha.animate.move_to([xs[VOCABULARIO.index(p)], next(destinos[p]), 0])
                      for ficha, p in zip(fichas, PALAVRAS)]
        self.play(FadeOut(rotulo), FadeOut(pagina[0]), *(FadeIn(g) for g in grupos),
                  *movimentos, run_time=1.5)
        self.wait(0.7)

        valores = [Counter(PALAVRAS)[termo] for termo in VOCABULARIO]
        numeros = [formula(str(n), tamanho=56, cor=CORES[termo]).move_to([x, -1.55, 0])
                   for x, termo, n in zip(xs, VOCABULARIO, valores)]
        vazio = texto("sem ocorrências", 28, CINZA).move_to([0, 0.08, 0])
        self.play(FadeIn(vazio), *(FadeIn(n) for n in numeros), run_time=0.65)
        self.play(Indicate(numeros[1], color=VERDE), run_time=0.75)
        self.wait(0.6)

        vetor = formula(r"d_1=" + coluna(valores), tamanho=73, cor=AZUL).move_to([2.5, 0.05, 0])
        etiquetas = VGroup(*(texto(t, 32, CORES[t]) for t in VOCABULARIO))
        for etiqueta, y in zip(etiquetas, [0.86, 0.04, -0.78]):
            etiqueta.move_to([5.12, y, 0])
        legenda = texto("A ordem do vocabulário\nfixa a ordem das coordenadas.", 33, AZUL).move_to([-2.6, 0.07, 0])
        fim = self.nota("A frequência das palavras se tornou um vetor de números.", VERDE)
        self.play(*(FadeOut(obj) for obj in [*fichas, *grupos, vazio, nota]),
                  FadeIn(legenda), TransformFromCopy(VGroup(*numeros), vetor),
                  FadeIn(etiquetas), FadeIn(fim), run_time=1.4)
        self.play(*(FadeOut(n) for n in numeros), run_time=0.4)
        self.wait(3)
