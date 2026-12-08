"""Renderiza as cenas e exporta MP4, quadros e folhas de contato."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

PASTA = Path(__file__).resolve().parents[1]
ARQUIVOS = (
    "man01_bag_of_words", "man02_produto_escalar", "man03_cosseno", "man04_tfidf",
    "man05_pagerank", "man06_svd", "man07_rag",
)
QUADROS = json.loads((PASTA / "validacao/quadros.json").read_text(encoding="utf-8"))


def executar(comando):
    subprocess.run(comando, check=True, cwd=PASTA,
                   env={**os.environ, "PYTHONPATH": str(PASTA.parent), "NO_COLOR": "1"})


def inspecionar(video):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video),
    ]))


def extrair(video, instante, imagem):
    executar(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{instante:.4f}", "-i", str(video),
              "-frames:v", "1", "-threads", "1", "-update", "1", str(imagem)])


def folha(imagens, instantes, duracao, destino):
    tela = Image.new("RGB", (1338, 552), "#E5E5DF")
    pincel = ImageDraw.Draw(tela)
    for i, (imagem, tempo) in enumerate(zip(imagens, instantes)):
        x, y = 12 + i % 3 * 442, 10 + i // 3 * 271
        with Image.open(imagem) as quadro:
            tela.paste(quadro.resize((430, 242), Image.Resampling.LANCZOS), (x, y))
        legenda = f"{tempo:.2f} s" if i < len(imagens)-1 else f"Final / {duracao:.2f} s"
        pincel.text((x, y + 247), legenda, fill="#1E242B")
    tela.save(destino, optimize=True)


def renderizar(cena, destino, previa):
    nome = cena.lower()
    fonte = PASTA / "cenas" / f"{ARQUIVOS[int(cena[3:5])-1]}.py"
    resolucao, fps = ("854,480", "15") if previa else ("1920,1080", "30")
    video = destino / "videos" / f"{nome}.mp4"
    with tempfile.TemporaryDirectory(prefix=f"p10-{nome}-") as media:
        executar([sys.executable, "-m", "manim", "--config_file", str(PASTA / "manim.cfg"),
                  "--media_dir", media, "--resolution", resolucao, "--fps", fps,
                  "--progress_bar", "none", str(fonte), cena])
        fonte_video, = Path(media).rglob(f"{cena}.mp4")
        executar(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(fonte_video), "-an",
                  "-c:v", "libx264", "-threads", "2", "-preset", "fast", "-crf", "18",
                  "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(video)])

    dados = inspecionar(video)
    stream, = dados["streams"]
    duracao = float(stream["duration"])
    assert stream["codec_name"] == "h264"
    assert (stream["width"], stream["height"]) == tuple(map(int, resolucao.split(",")))
    assert stream["avg_frame_rate"] == f"{fps}/1"
    # Decodifica o fluxo todo para verificar a reprodução e detectar MP4 truncado.
    executar(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-threads", "2",
              "-i", str(video), "-f", "null", "-"])
    if cena not in QUADROS:
        return
    pasta_quadros = destino / "quadros" / nome
    pasta_quadros.mkdir(parents=True, exist_ok=True)
    instantes = [*QUADROS[cena], duracao-2/int(fps)]
    imagens = [pasta_quadros / f"{i+1:02d}.png" for i in range(len(instantes)-1)]
    imagens.append(pasta_quadros / "final.png")
    for tempo, imagem in zip(instantes, imagens):
        extrair(video, tempo, imagem)
    folha(imagens, instantes, duracao, destino / "folhas_contato" / f"{nome}.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cenas", nargs="*", default=list(QUADROS) + ["Man06A", "Man06B", "Man06C"])
    parser.add_argument("--destino", type=Path, default=PASTA / "export")
    parser.add_argument("--previa", action="store_true")
    parser.add_argument("--processos", type=int, default=2)
    args = parser.parse_args()
    for cena in args.cenas:
        if cena not in (*QUADROS, "Man06A", "Man06B", "Man06C"):
            parser.error(f"Cena desconhecida: {cena}")
    destino = args.destino.resolve()
    if args.previa and destino == PASTA / "export":
        parser.error("Use --destino para separar as prévias da exportação final.")
    if args.processos < 1:
        parser.error("--processos deve ser positivo.")
    for nome in ("videos", "quadros", "folhas_contato"):
        (destino / nome).mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.processos) as fila:
        for _ in fila.map(lambda cena: renderizar(cena, destino, args.previa), args.cenas):
            pass


if __name__ == "__main__":
    main()
