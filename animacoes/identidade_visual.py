"""Tipografia, paleta e componentes comuns às sete cenas."""
from manim import (
    DOWN, LEFT, UP, FadeIn, FadeOut, Line, MathTex, Rectangle, Scene, Text, VGroup
)

PAPEL = "#FAF8F4"
AZUL = "#1B3A5C"
LARANJA = "#C2591A"
VERDE = "#2D6A4F"
TINTA = "#1E242B"
CINZA = "#52606C"
LINHA = "#D4DAD9"
CARTAO = "#FFFDFA"


def texto(frase, tamanho=30, cor=TINTA, fonte="Carlito"):
    return Text(frase, font=fonte, font_size=tamanho, color=cor, line_spacing=0.9)


def formula(*partes, tamanho=48, cor=TINTA):
    return MathTex(*partes, font_size=tamanho, color=cor)


def coluna(valores):
    return r"\begin{bmatrix}" + r"\\".join(map(str, valores)) + r"\end{bmatrix}"


def decimal(valor, digitos=4):
    return format(valor, f".{digitos}f").replace(".", "{,}")


def cartao(obj, largura, altura, cor=LINHA):
    base = Rectangle(width=largura, height=altura, stroke_color=cor,
                     stroke_width=1.4, fill_color=CARTAO, fill_opacity=1)
    return VGroup(base, obj.move_to(base))


class CenaEditorial(Scene):
    """Cabeçalho fixo e área de trabalho de 12,7 por 5,1 unidades."""

    def abrir(self, numero, tema, titulo):
        self.camera.background_color = PAPEL
        selo = texto(f"MAN-{numero:02d}  /  {tema.upper()}", 23, AZUL)
        selo.to_edge(LEFT, buff=0.72).set_y(3.56)
        nome = texto(titulo, 48, AZUL, "Latin Modern Roman")
        nome.to_edge(LEFT, buff=0.70).set_y(2.98)
        linha = Line([-6.39, 2.51, 0], [6.39, 2.51, 0], color=LINHA, stroke_width=1.5)
        assinatura = texto("IFCE  /  ÁLGEBRA LINEAR", 20, CINZA)
        assinatura.to_edge(LEFT, buff=0.72).set_y(-3.65)
        self.add(selo, nome, linha, assinatura)

    def nota(self, frase, cor=CINZA):
        nota = texto(frase, 28, cor)
        if nota.width > 12.5:
            nota.scale_to_fit_width(12.5)
        return nota.set_y(-3.04)

    def trocar(self, antigos, novos, tempo=0.6):
        self.play(*(FadeOut(obj) for obj in antigos),
                  *(FadeIn(obj, shift=0.10 * UP) for obj in novos), run_time=tempo)
