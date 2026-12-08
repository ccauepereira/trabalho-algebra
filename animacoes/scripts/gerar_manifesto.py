"""Mede os artefatos e atualiza o manifesto depois da inspeção visual."""
import argparse
import hashlib
import json

from PIL import Image

from renderizar import PASTA, inspecionar

NB = "../notebooks/"
P8 = "validacao/recorte_p8.json"
CENAS = (
    (6, "Como transformar um texto em vetor?", "01_busca_vetorial.ipynb",
     "Bag of Words e vetores coluna", "Ligar a contagem à posição no vocabulário.",
     [r"d_1=(2,0,3)^T"], ["Exemplo aprovado e src/vetores.py"],
     "As duas ocorrências de computação vêm primeiro porque essa é a ordem do vocabulário.",
     "Exemplo didático de cinco tokens."),
    (8, "O que muda quando o documento dobra?", "01_busca_vetorial.ipynb",
     "Produto escalar e magnitude", "Mostrar um escore que dobra com as frequências.",
     [r"q^Td_1=5", r"q^T(2d_1)=10"], ["Vetores do storyboard e src/vetores.py"],
     "A seta cresce no mesmo raio e o produto cresce na mesma proporção.",
     "O desenho mostra o plano computação–matemática porque futebol vale zero."),
    (9, "O cosseno compara direções", "01_busca_vetorial.ipynb",
     "Norma, normalização e cosseno", "Mostrar por que a escala positiva não muda o alinhamento.",
     [r"\hat u=u/\|u\|_2", r"\operatorname{sim}(u,v)=u^Tv/(\|u\|_2\|v\|_2)",
      r"\operatorname{sim}(q,d_1)=5/\sqrt{26}"], ["Vetores do storyboard e src/vetores.py"],
     "Os dois documentos chegam ao mesmo ponto do círculo unitário.",
     "Cosseno de vetor nulo é matematicamente indefinido. O ângulo de 180° requer vetores reais genéricos."),
    (11, "Ponderar termos muda a geometria", "02_tfidf_transformacoes_lineares.ipynb",
     "Transformação diagonal TF-IDF", "Ver a alteração dos ângulos e da ordem dos documentos.",
     [r"D=\operatorname{diag}(w_1,\ldots,w_m)", r"T(x)=Dx", r"B=DA"],
     ["Experimento P3 de quatro documentos, consulta dados rede", "src/tfidf.py"],
     "A ponderação reescala linhas da matriz. Na P3, D2 ultrapassa D1.",
     "A diagonal 1 e 2,5 é ilustrativa. Mudar o ranking não estabelece relevância semântica."),
    (13, "Como os links distribuem importância?", "04_autovetores_pagerank.ipynb",
     "Iteração de potência e autovalor unitário", "Ligar transição de links à distribuição estacionária.",
     [r"M=0{,}85P+0{,}15\mathbf{1}\mathbf{1}^T/6", r"r^{(k+1)}=Mr^{(k)}", r"Mr=1\cdot r"],
     ["Grafo e configuração do notebook P5", "src/pagerank.py"],
     "Cada coluna distribui a massa de uma página de origem. O estado se estabiliza.",
     "Exemplo clássico simplificado. A animação amostra o histórico numérico."),
    (14, "Uma matriz, três operações", "05_svd_lsi.ipynb",
     "SVD, posto reduzido e projeção", "Relacionar os fatores à geometria e à perda de direção.",
     [r"A=U\Sigma V^T", r"A_k=U_k\Sigma_kV_k^T", r"P_k=U_kU_k^T"],
     ["Matriz didática [[3,1],[0,2]] calculada com NumPy", "Exemplo separado em R³ com src/svd.py"],
     "O primeiro componente produz um segmento. Na projeção, cada linha tracejada marca um resíduo.",
     "A projeção usa uma vista oblíqua, e a base 3D demonstrativa é diferente da fatoração 2D."),
    (17, "Como a pergunta encontra seus trechos?", "07_rag.ipynb",
     "Embeddings e recuperação em lote", "Distinguir busca, avaliação de evidência e geração.",
     [r"q=E(p)", r"d_i=E(c_i)", r"D=[d_1\ \cdots\ d_{48}]", r"s=\widehat D^T\widehat q"],
     [P8, "P8, consultas Q1/Q4 e 48 escores reais por consulta", "src/rag/recuperacao.py"],
     "Top-3 recupera itens. O melhor escore decide se a evidência passa pelo limiar de 0,45.",
     "Geração ilustrativa. Não houve avaliação de resposta por LLM nesta cena."),
)


def caminho(arquivo):
    return arquivo.relative_to(PASTA).as_posix()


def medir_video(video):
    dados = inspecionar(video)
    stream, = dados["streams"]
    assert stream["codec_name"] == "h264" and stream["pix_fmt"] == "yuv420p"
    assert stream["width"] == 1920 and stream["height"] == 1080
    assert stream["avg_frame_rate"] == "30/1"
    return dict(arquivo=caminho(video), duracao_s=float(stream["duration"]),
                resolucao=[stream["width"], stream["height"]], codec=stream["codec_name"],
                fps=30, quadros=int(stream["nb_frames"]), bytes=video.stat().st_size,
                sha256=hashlib.sha256(video.read_bytes()).hexdigest())


def gerar(confirmado):
    manifesto = []
    for i, (slide, titulo, nb, conceito, objetivo, formulas, dados, voz, limite) in enumerate(CENAS, 1):
        assert (PASTA / NB / nb).is_file(), nb
        nome = f"man{i:02d}"
        export = PASTA / "export"
        video = medir_video(export / "videos" / f"{nome}.mp4")
        imagens = sorted((export / "quadros" / nome).glob("*.png"))
        final = imagens.pop()
        assert final.name == "final.png" and 3 <= len(imagens) <= 5
        for imagem in [*imagens, final]:
            with Image.open(imagem) as png:
                assert png.size == (1920, 1080) and png.format == "PNG"
        folha = export / "folhas_contato" / f"{nome}.png"
        with Image.open(folha) as png:
            png.verify()
        minimo, maximo = [(10, 15), (10, 15), (12, 18), (15, 20), (15, 20), (20, 25), (15, 20)][i-1]
        assert minimo <= video["duracao_s"] <= maximo, (nome, video["duracao_s"])
        manifesto.append(dict(
            id=f"MAN-{i:02d}", titulo=titulo, slide=slide, notebook=NB+nb,
            conceito=conceito, objetivo=objetivo, video=video, png_final=caminho(final),
            quadros_intermediarios=[caminho(p) for p in imagens], folha_contato=caminho(folha),
            formulas=formulas, dados=dados, limitacoes=limite, narracao_sugerida=voz,
            clipes=[medir_video(export / "videos" / f"man06{letra}.mp4") for letra in "abc"] if i == 6 else [],
            validacao={"matematica": "PASS" if confirmado else "PENDENTE",
                       "inspecao_visual": "PASS" if confirmado else "PENDENTE",
                       "status": "PASS" if confirmado else "PARTIAL"},
        ))

    saida = PASTA / "validacao/manifesto.json"
    saida.write_text(json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validado", action="store_true",
                        help="Registra PASS após a auditoria matemática e visual.")
    gerar(parser.parse_args().validado)
