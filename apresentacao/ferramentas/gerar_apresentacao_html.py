"""Gera o entregável único autossuficiente: Recuperacao_da_Informacao.html.

Incorpora 100% offline:
- Reveal.js 5 + KaTeX (com fontes Computer Modern woff2 inline)
- Fontes Computer Modern / Latin Modern (.otf inline via @font-face)
- 30 slides (15 Iudison + 15 Pedro), proporção 16:9, zero identificadores internos
- 8 ilustrações editoriais + 8 figuras científicas limpas + 5 fotografias reais SVD
- 4 vídeos Google Flow (FLOW-02 recortado sem mãos extras) + 7 animações Manim (1080p)
  com reprodução automática ao entrar no slide, pausa ao sair, mudo, controles discretos,
  botão reiniciar e quadros estáticos de contingência
- 2 notebooks completos executados (01_iudison_fundamentos e 02_pedro_aplicacoes)
  acessíveis via painel integrado com retorno imediato ao slide, download dos .ipynb originais
  e controles interativos locais em JavaScript validados contra Python.
"""

from __future__ import annotations

import base64
import html
import json
import re
from pathlib import Path

RAIZ = Path("/home/vvankxs/Área de trabalho/algebra/trabalho-algebra")
VENDOR = Path("/tmp/vendor_web/node_modules")
BUNDLE = Path("/tmp/bundle_media")
SLIDE_FIGS = BUNDLE / "slide_figs"
OUT_HTML = RAIZ / "Recuperacao_da_Informacao.html"


def b64_file(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("ascii")


def data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{b64_file(path)}"


def build_katex_css_inline() -> str:
    katex_dir = VENDOR / "katex" / "dist"
    css = (katex_dir / "katex.min.css").read_text(encoding="utf-8")

    # Substitui apenas URLs woff2 por data URIs inline e remove fallbacks ttf/woff externos
    def repl_src(match: re.Match) -> str:
        block = match.group(0)
        m_woff2 = re.search(r"url\((fonts/[^)]+\.woff2)\)", block)
        if not m_woff2:
            return block
        rel = m_woff2.group(1)
        f_path = katex_dir / rel
        if f_path.is_file():
            uri = data_uri(f_path, "font/woff2")
            return f"src:url({uri}) format('woff2')"
        return block

    css = re.sub(r"src:[^;}]+", repl_src, css)
    return css


def build_cm_fonts_css() -> str:
    lm_dir = Path("/usr/share/texmf/fonts/opentype/public/lm")
    faces = [
        ("Computer Modern", 400, "normal", lm_dir / "lmroman10-regular.otf"),
        ("Computer Modern", 700, "normal", lm_dir / "lmroman10-bold.otf"),
        ("Computer Modern", 400, "italic", lm_dir / "lmroman10-italic.otf"),
        ("Computer Modern", 700, "italic", lm_dir / "lmroman10-bolditalic.otf"),
        ("Computer Modern Typewriter", 400, "normal", lm_dir / "lmmono10-regular.otf"),
    ]
    out = []
    for family, weight, style, path in faces:
        uri = data_uri(path, "font/otf")
        out.append(
            f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};"
            f"font-display:swap;src:url('{uri}') format('opentype');}}"
        )
    return "\n".join(out)


def video_block(vid_id: str, poster_uri: str, caption: str = "", height: str = "470px") -> str:
    cap_html = f'<div class="media-caption">{caption}</div>' if caption else ""
    man_cls = " is-manim" if vid_id.startswith("man") else ""
    return f"""
    <div class="video-stage" style="--vh:{height};">
      <div class="video-frame{man_cls}">
        <video class="slide-video" data-vid="{vid_id}" muted playsinline preload="none" poster="{poster_uri}"></video>
        <div class="vid-controls">
          <button type="button" class="vid-btn vid-toggle" title="Reproduzir / Pausar">⏸</button>
          <button type="button" class="vid-btn vid-restart" title="Reiniciar animação">↺</button>
          <div class="vid-bar"><div class="vid-fill"></div></div>
          <span class="vid-time">0:00</span>
        </div>
      </div>
      {cap_html}
    </div>
    """


def build_slides_html(imgs: dict[str, str], posters: dict[str, str]) -> str:
    # Helper de cabeçalho limpo sem caixas excessivas
    def hdr(title: str, subtitle: str = "", speaker: str = "Iudison") -> str:
        sub = f'<p class="slide-sub">{subtitle}</p>' if subtitle else ""
        badge_cls = "sp-iud" if speaker == "Iudison" else "sp-ped"
        nome = "Iudison Marllow Lourenço Rodrigues" if speaker == "Iudison" else "Pedro Victor Holanda Cajazeiras"
        return f"""
        <div class="slide-head">
          <div class="head-left">
            <h2>{title}</h2>
            {sub}
          </div>
          <span class="speaker-pill {badge_cls}">{nome}</span>
        </div>
        """

    slides = [
        # ====================================================================
        # PARTE I — IUDISON MARLLOW LOURENÇO RODRIGUES (SLIDES 1 A 15)
        # ====================================================================

        # 1. Capa
        f"""
        <section class="slide-cover" data-speaker="iudison">
          <div class="cover-wrap">
            <div class="cover-left">
              <div class="cover-inst">
                <span class="inst-main">Instituto Federal do Ceará (IFCE)</span>
                <span class="inst-sub">Bacharelado em Ciência da Computação · Álgebra Linear</span>
              </div>
              <h1 class="cover-title">Recuperação da<br>Informação</h1>
              <p class="cover-subtitle">Da Álgebra Linear à Inteligência<br>Artificial Generativa</p>
              <div class="cover-rule"></div>
              <div class="cover-authors">
                <span class="authors-label">Apresentadores</span>
                <div class="author-name">Iudison Marllow Lourenço Rodrigues</div>
                <div class="author-name">Pedro Victor Holanda Cajazeiras</div>
              </div>
            </div>
            <div class="cover-right">
              <img src="{imgs['capa']}" alt="Biblioteca acadêmica em aquarela editorial">
            </div>
          </div>
        </section>
        """,

        # 2. O que é Recuperação da Informação?
        f"""
        <section data-speaker="iudison">
          {hdr("O que é Recuperação da Informação?", "Selecionar e ordenar o que importa em grandes coleções de dados")}
          <div class="split split-42-58">
            <div class="col-text">
              <p class="lead">É a área da Computação dedicada a <strong>encontrar e ordenar itens relevantes</strong> para uma necessidade humana expressa em linguagem natural.</p>
              <div class="accent-note">
                <strong>Banco de dados tradicional:</strong> busca correspondência exata por chave.<br>
                <strong>Recuperação da Informação:</strong> lida com consultas abertas e devolve um <em>ranking</em> por grau de relevância.
              </div>
              <p class="quiet-note">O desafio central: como transformar palavras, páginas e imagens em objetos que um computador consiga comparar geometricamente?</p>
            </div>
            <div class="col-media">
              <img class="art-img" src="{imgs['gen02']}" alt="Pesquisador diante de grande acervo com documentos relevantes destacados">
            </div>
          </div>
        </section>
        """,

        # 3. Como encontrar informações relevantes? (FLOW-01 protagonista!)
        f"""
        <section data-speaker="iudison">
          {hdr("Como encontrar informações relevantes?", "De uma necessidade humana até uma lista ordenada de respostas")}
          <div class="stage-top">
            {video_block("flow01", posters["flow01"], "Entre milhares de documentos, o sistema destaca apenas os mais pertinentes à consulta.", height="420px")}
          </div>
          <div class="flow-strip">
            <div class="flow-step"><span class="step-num">1</span><span>Necessidade de informação</span></div>
            <span class="flow-arrow">→</span>
            <div class="flow-step"><span class="step-num">2</span><span>Consulta</span></div>
            <span class="flow-arrow">→</span>
            <div class="flow-step"><span class="step-num">3</span><span>Comparação na coleção</span></div>
            <span class="flow-arrow">→</span>
            <div class="flow-step flow-step-hi"><span class="step-num">4</span><span>Ranking ordenado</span></div>
          </div>
        </section>
        """,

        # 4. Busca textual
        f"""
        <section data-speaker="iudison">
          {hdr("Busca textual", "Artigos científicos, bibliotecas digitais, jurisprudência e motores de busca")}
          <div class="split split-45-55">
            <div class="col-text">
              <p class="lead">Todos os dias consultamos acervos textuais imensos esperando encontrar a resposta certa nos primeiros resultados.</p>
              <ul class="clean-list">
                <li><strong>Pesquisa científica:</strong> localizar artigos relevantes entre milhões de publicações.</li>
                <li><strong>Repositórios institucionais:</strong> consultar regulamentos, relatórios e manuais técnicos.</li>
                <li><strong>Web:</strong> classificar bilhões de páginas em frações de segundo.</li>
              </ul>
            </div>
            <div class="col-media">
              <img class="art-img" src="{imgs['gen03']}" alt="Aplicações reais da recuperação da informação">
              <div class="media-caption">Busca documental, organização visual e recomendação compartilham a mesma base matemática.</div>
            </div>
          </div>
        </section>
        """,

        # 5. Busca por imagens (FLOW-03 protagonista!)
        f"""
        <section data-speaker="iudison">
          {hdr("Busca por imagens", "Encontrar fotografias visualmente semelhantes sem depender apenas de texto")}
          <div class="split split-35-65">
            <div class="col-text">
              <p class="lead">Uma consulta não precisa ser feita só com palavras: pode ser uma <strong>fotografia</strong>.</p>
              <ul class="clean-list">
                <li>Catálogos visuais, acervos médicos e busca multimodal.</li>
                <li>Cada imagem vira um vetor numérico de características visuais.</li>
                <li>Itens semelhantes agrupam-se próximos no espaço vetorial.</li>
              </ul>
            </div>
            <div class="col-media">
              {video_block("flow03", posters["flow03"], "Fotografias com características semelhantes alinham-se enquanto imagens distintas se afastam.", height="450px")}
            </div>
          </div>
        </section>
        """,

        # 6. Sistemas de recomendação
        f"""
        <section data-speaker="iudison">
          {hdr("Sistemas de recomendação", "Sugerir livros, cursos, músicas ou artigos relacionados ao seu interesse")}
          <div class="split split-36-64">
            <div class="col-text">
              <p class="lead">Em vez de esperar uma consulta explícita, o sistema compara o histórico de interações para descobrir <strong>itens parecidos entre si</strong>.</p>
              <div class="accent-note">
                <strong>Exemplo real do nosso estudo:</strong> estudantes que avaliam bem <em>Álgebra Linear</em> também avaliam bem <em>Cálculo Numérico</em> (similaridade <strong>0,97</strong>).
              </div>
              <p class="quiet-note">Na segunda parte, veremos como uma única multiplicação matricial calcula todas essas semelhanças de uma vez.</p>
            </div>
            <div class="col-media">
              <img class="fig-img" src="{imgs['fig_recomendacao']}" alt="Matriz de avaliações e similaridade item-item">
            </div>
          </div>
        </section>
        """,

        # 7. O que é RAG? (GEN-04 grande, ZERO equações!)
        f"""
        <section data-speaker="iudison">
          {hdr("O que é RAG?", "Geração Aumentada por Recuperação (Retrieval-Augmented Generation)")}
          <p class="top-statement">Em vez de responder apenas <em>de memória</em>, um sistema <strong>RAG</strong> primeiro <strong>consulta fontes confiáveis</strong> e depois redige a resposta apoiada nos trechos recuperados.</p>
          <div class="center-art">
            <img class="art-img art-wide" src="{imgs['gen04']}" alt="Comparação entre escrever de memória e consultar fontes abertas">
          </div>
          <div class="two-cols-clean">
            <div class="side-note note-ocre">
              <strong>Sem RAG — responder de memória:</strong> conhecimento congelado no treinamento; maior risco de desatualização e afirmações sem comprovação.
            </div>
            <div class="side-note note-verde">
              <strong>Com RAG — consultar fontes:</strong> a recuperação seleciona a evidência pertinente; o modelo redige com rastreabilidade e citações.
            </div>
          </div>
        </section>
        """,

        # 8. Como funciona o RAG? (FLOW-02 LIMPO protagonista!)
        f"""
        <section data-speaker="iudison">
          {hdr("Como funciona o RAG?", "Três etapas coordenadas entre busca documental e geração de texto")}
          <div class="split split-38-62">
            <div class="col-text">
              <ol class="step-list">
                <li><strong>Pergunta:</strong> o usuário formula uma dúvida em linguagem natural.</li>
                <li><strong>Recuperação:</strong> o sistema busca na base os trechos mais relevantes — <em>é aqui que a Álgebra Linear atua</em>.</li>
                <li><strong>Redação fundamentada:</strong> os trechos recuperados formam o contexto que guia a resposta final.</li>
              </ol>
              <p class="quiet-note">Se nenhum trecho atingir relevância mínima, o sistema pode recusar a resposta com transparência.</p>
            </div>
            <div class="col-media">
              {video_block("flow02", posters["flow02"], "Consulta direta a páginas marcadas de fontes abertas antes de redigir a resposta.", height="445px")}
            </div>
          </div>
        </section>
        """,

        # 9. A Matemática por trás da recuperação (GEN-05 corrigida protagonista!)
        f"""
        <section data-speaker="iudison">
          {hdr("A Matemática por trás da recuperação", "Diferentes áreas cooperam, tendo a Álgebra Linear como linguagem estrutural")}
          <div class="math-map">
            <div class="map-col">
              <div class="map-item">
                <h4>Probabilidade e Estatística</h4>
                <p>Frequências de termos, ponderação por raridade e incerteza.</p>
              </div>
              <div class="map-item">
                <h4>Teoria dos Grafos</h4>
                <p>Estrutura de links da Web e autoridade no PageRank.</p>
              </div>
            </div>
            <div class="map-center">
              <img class="art-img" src="{imgs['gen05']}" alt="Áreas matemáticas conectadas à recuperação da informação">
              <div class="al-highlight">
                <strong>Eixo central — Álgebra Linear:</strong> vetores, matrizes, produto escalar, transformações lineares, autovetores e decomposição SVD.
              </div>
            </div>
            <div class="map-col">
              <div class="map-item">
                <h4>Geometria Vetorial</h4>
                <p>Normas, ângulos, projeções ortogonais e similaridade do cosseno.</p>
              </div>
              <div class="map-item">
                <h4>Cálculo e Otimização</h4>
                <p>Treinamento de redes neurais que geram embeddings semânticos.</p>
              </div>
            </div>
          </div>
        </section>
        """,

        # 10. Como um computador representa textos? (GEN-06 conceitual)
        f"""
        <section data-speaker="iudison">
          {hdr("Como um computador representa textos?", "O modelo Saco de Palavras (Bag of Words)")}
          <div class="center-art">
            <img class="art-img art-wide-mid" src="{imgs['gen06']}" alt="Metáfora visual de Bag of Words: textos separados em pilhas de contagem">
          </div>
          <div class="two-cols-clean">
            <div class="side-note note-azul">
              <strong>Ideia central:</strong> escolhemos um vocabulário ordenado e contamos quantas vezes cada palavra aparece em cada documento, ignorando a ordem das frases.
            </div>
            <div class="side-note note-ocre">
              <strong>Exemplo verificável:</strong> com o vocabulário <code>[computação, futebol, matemática]</code>, o texto <em>“matemática (3×), computação (2×)”</em> torna-se $(2, 0, 3)^T$.
            </div>
          </div>
          <div class="media-caption">Ilustração conceitual do processo de contagem; o exemplo numérico exato segue no próximo slide.</div>
        </section>
        """,

        # 11. Transformando palavras em vetores (MAN-01 protagonista!)
        rf"""
        <section data-speaker="iudison">
          {hdr("Transformando palavras em vetores", r"Cada termo do vocabulário define um eixo de coordenadas em $\mathbb{R}^m$")}
          <div class="split split-32-68">
            <div class="col-text">
              <div class="eq-hero">$$\mathbf{{d}}_j \in \mathbb{{R}}^m$$</div>
              <p class="lead">Cada documento vira um <strong>vetor-coluna</strong> cujas coordenadas guardam a frequência de cada palavra.</p>
              <p class="quiet-note">A consulta $\mathbf{{q}}$ usa exatamente o mesmo vocabulário, permitindo comparar textos como setas no mesmo espaço.</p>
              <button type="button" class="nb-inline-btn" data-open-nb="nb1" data-section="5">Aprofundar no Notebook →</button>
            </div>
            <div class="col-media">
              {video_block("man01", posters["man01"], "Palavras de um documento formam as coordenadas do vetor no espaço.", height="465px")}
            </div>
          </div>
        </section>
        """,

        # 12. Organizando documentos em matrizes
        rf"""
        <section data-speaker="iudison">
          {hdr("Organizando documentos em matrizes", "Toda a coleção passa a existir como um único objeto algébrico")}
          <div class="split split-38-62">
            <div class="col-text">
              <div class="eq-hero">$$A = \begin{{bmatrix}} \mathbf{{d}}_1 & \mathbf{{d}}_2 & \cdots & \mathbf{{d}}_n \end{{bmatrix}} \in \mathbb{{R}}^{{m \times n}}$$</div>
              <ul class="clean-list">
                <li><strong>Linhas ($m$):</strong> termos do vocabulário.</li>
                <li><strong>Colunas ($n$):</strong> documentos da coleção.</li>
                <li><strong>Entrada $A_{{ij}}$:</strong> frequência do termo $i$ no documento $j$.</li>
              </ul>
              <p class="quiet-note">Em coleções reais, $A$ possui dezenas de milhares de termos e mais de 99% de zeros (matriz esparsa).</p>
            </div>
            <div class="col-media">
              <img class="fig-img" src="{imgs['fig_matriz_A']}" alt="Matriz termo-documento A e vetor consulta q">
            </div>
          </div>
        </section>
        """,

        # 13. Comparando documentos pelo produto escalar (MAN-02 protagonista!)
        rf"""
        <section data-speaker="iudison">
          {hdr("Comparando documentos pelo produto escalar", "Soma das coincidências entre consulta e documento — e o viés de tamanho")}
          <div class="split split-32-68">
            <div class="col-text">
              <div class="eq-hero">$$\mathbf{{q}}^T \mathbf{{d}} = \sum_{{i=1}}^{{m}} q_i d_i$$</div>
              <p class="lead">Uma única multiplicação $A^T\mathbf{{q}}$ pontua toda a coleção de uma vez.</p>
              <div class="accent-note">
                <strong>Problema:</strong> duplicar o texto ($2\mathbf{{d}}_1$) dobra o produto escalar ($5 \to 10$) sem melhorar a relevância temática!
              </div>
              <button type="button" class="nb-inline-btn" data-open-nb="nb1" data-section="7">Ver código no Notebook →</button>
            </div>
            <div class="col-media">
              {video_block("man02", posters["man02"], "Dobrar o comprimento do documento dobra o produto escalar mesmo mantendo o assunto.", height="465px")}
            </div>
          </div>
        </section>
        """,

        # 14. Similaridade do cosseno (MAN-03 protagonista!)
        rf"""
        <section data-speaker="iudison">
          {hdr("Similaridade do cosseno", "Normalizar pela norma euclidiana compara apenas a direção temática")}
          <div class="split split-32-68">
            <div class="col-text">
              <div class="eq-hero">$$\cos(\theta) = \frac{{\mathbf{{q}}^T \mathbf{{d}}}}{{\|\mathbf{{q}}\|_2 \|\mathbf{{d}}\|_2}} = \hat{{\mathbf{{q}}}}^T \hat{{\mathbf{{d}}}}$$</div>
              <ul class="clean-list">
                <li><strong>$\cos\theta = 1$:</strong> mesma direção temática.</li>
                <li><strong>$\cos\theta = 0$:</strong> vetores ortogonais (nenhum termo comum).</li>
                <li><strong>Invariância:</strong> $\mathbf{{d}}_1$ e $2\mathbf{{d}}_1$ têm exatamente o mesmo cosseno ($0{{,}}9806$).</li>
              </ul>
            </div>
            <div class="col-media">
              {video_block("man03", posters["man03"], "Normalizar projeta cada vetor no círculo unitário, eliminando o viés de tamanho.", height="465px")}
            </div>
          </div>
        </section>
        """,

        # 15. Demonstração computacional — Notebook do Iudison
        f"""
        <section data-speaker="iudison">
          {hdr("Demonstração computacional — Fundamentos", "Do texto bruto ao ranking vetorial em código Python auditável")}
          <div class="demo-portal">
            <div class="demo-left">
              <p class="lead">Teste agora o mecanismo de busca vetorial por <strong>similaridade do cosseno</strong> diretamente sobre nossa coleção acadêmica, ou abra o notebook completo.</p>
              <div class="mini-search">
                <label for="slide15-query">Consulta interativa (cálculo em tempo real validado contra Python):</label>
                <div class="search-row">
                  <input id="slide15-query" type="text" value="vetores matrizes cosseno" placeholder="Digite termos de busca...">
                  <button type="button" id="slide15-run" class="btn-primary">Buscar</button>
                </div>
                <div id="slide15-results" class="mini-results"></div>
              </div>
              <div class="demo-actions">
                <button type="button" class="btn-hero" data-open-nb="nb1">Abrir Notebook do Iudison (completo)</button>
                <button type="button" class="btn-ghost" data-download-nb="nb1">Baixar .ipynb</button>
              </div>
            </div>
            <div class="demo-right">
              <div class="code-showcase">
                <div class="code-title">Núcleo matemático em NumPy</div>
                <pre><code># 1. Produtos escalares em lote
produtos = A.T @ q

# 2. Normas euclidianas das colunas
normas = np.sqrt(np.sum(A * A, axis=0))

# 3. Similaridade do cosseno
A_hat = A / np.where(normas &gt; 0, normas, 1.0)
q_hat = q / np.sqrt(np.sum(q * q))
escores = A_hat.T @ q_hat</code></pre>
                <p class="code-foot">Sem bibliotecas prontas de busca — apenas Álgebra Linear elementar.</p>
              </div>
            </div>
          </div>
        </section>
        """,

        # ====================================================================
        # PARTE II — PEDRO VICTOR HOLANDA CAJAZEIRAS (SLIDES 16 A 30)
        # ====================================================================

        # 16. Por que algumas palavras são mais importantes?
        rf"""
        <section data-speaker="pedro">
          {hdr("Por que algumas palavras são mais importantes?", "Nem todo termo carrega o mesmo poder de distinguir documentos", "Pedro")}
          <div class="split split-48-52">
            <div class="col-text">
              <p class="lead">Na consulta <em>“dados rede”</em>, um documento que repete apenas <em>“dados dados dados”</em> pode superar um documento focado em <em>“rede protocolo”</em>.</p>
              <div class="concept-trio">
                <div class="trio-row"><span class="tag-ocre">TF</span><span><strong>Frequência no documento:</strong> quantas vezes o termo ocorre naquele texto.</span></div>
                <div class="trio-row"><span class="tag-azul">DF</span><span><strong>Frequência documental:</strong> em quantos documentos da coleção o termo aparece.</span></div>
                <div class="trio-row"><span class="tag-verde">IDF</span><span><strong>Inverso da frequência:</strong> dá peso maior a termos raros e reduz palavras genéricas.</span></div>
              </div>
            </div>
            <div class="col-media">
              <div class="formula-card-light">
                <div class="fc-label">Ponderação TF-IDF suavizada</div>
                <div class="eq-hero">$$w_i = 1 + \ln\!\left(\frac{{n + 1}}{{\mathrm{{df}}_i + 1}}\right) \ge 1$$</div>
                <table class="clean-table">
                  <thead><tr><th>Termo</th><th>Docs ($\mathrm{{df}}_i$)</th><th>Peso ($w_i$)</th></tr></thead>
                  <tbody>
                    <tr><td><code>dados</code> (comum)</td><td>3 de 4</td><td><strong>1,223</strong></td></tr>
                    <tr class="row-hi"><td><code>rede</code> (raro)</td><td>1 de 4</td><td><strong>1,916</strong></td></tr>
                    <tr><td><code>protocolo</code> (raro)</td><td>1 de 4</td><td><strong>1,916</strong></td></tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </section>
        """,

        # 17. TF-IDF e transformações lineares (MAN-04 protagonista!)
        rf"""
        <section data-speaker="pedro">
          {hdr("TF-IDF e transformações lineares", "Ponderar termos é aplicar uma matriz diagonal que estica os eixos raros", "Pedro")}
          <div class="split split-32-68">
            <div class="col-text">
              <div class="eq-hero">$$B = D_{{\mathrm{{IDF}}}} A$$</div>
              <p class="lead">A matriz diagonal $D_{{\mathrm{{IDF}}}} = \operatorname{{diag}}(w_1,\dots,w_m)$ é <strong>linear e invertível</strong> ($\det &gt; 0$).</p>
              <div class="accent-note">
                Ela preserva o posto sem perder informação, mas <strong>altera os ângulos</strong> entre consulta e documentos — corrigindo o ranking!
              </div>
              <button type="button" class="nb-inline-btn" data-open-nb="nb2" data-section="1">Núcleo e inversa no Notebook →</button>
            </div>
            <div class="col-media">
              {video_block("man04", posters["man04"], "Esticar o eixo do termo raro fecha o ângulo do documento relevante e inverte o vencedor.", height="465px")}
            </div>
          </div>
        </section>
        """,

        # 18. Como uma transformação altera os resultados de uma pesquisa?
        rf"""
        <section data-speaker="pedro">
          {hdr("Como uma transformação altera os resultados?", "Evidência concreta da inversão de ranking após aplicar TF-IDF", "Pedro")}
          <div class="split split-62-38">
            <div class="col-media">
              <img class="fig-img" src="{imgs['fig_ranking_tfidf']}" alt="Comparação de rankings Bag of Words versus TF-IDF">
            </div>
            <div class="col-text">
              <p class="lead">Na consulta <em>“dados rede”</em>, os mesmos documentos mudam de posição assim que o espaço é reescalado:</p>
              <ul class="clean-list">
                <li><strong>Antes (Bag of Words):</strong> <em>Doc 1</em> lidera ($0{{,}}707$) apenas por repetir “dados”.</li>
                <li><strong>Depois (TF-IDF):</strong> <em>Doc 2 (“rede protocolo”)</em> sobe para <strong>1º lugar</strong> ($0{{,}}596 &gt; 0{{,}}538$).</li>
              </ul>
              <p class="quiet-note">Uma simples multiplicação diagonal transforma a geometria de busca sem precisar treinar modelos complexos.</p>
            </div>
          </div>
        </section>
        """,

        # 19. Matrizes de Gram
        rf"""
        <section data-speaker="pedro">
          {hdr("Matrizes de Gram", "Comparando todos os pares de documentos de uma só vez", "Pedro")}
          <div class="center-fig">
            <img class="fig-img fig-wide" src="{imgs['fig_gram']}" alt="Multiplicação matricial A transposta vezes A gerando a matriz de Gram e de cossenos">
          </div>
          <div class="two-cols-clean">
            <div class="side-note note-azul">
              <strong>Estrutura algébrica:</strong> $G = A^T A$ é sempre <strong>simétrica</strong> ($G^T = G$) e <strong>semidefinida positiva</strong> ($\mathbf{{x}}^T G \mathbf{{x}} = \|A\mathbf{{x}}\|_2^2 \ge 0$).
            </div>
            <div class="side-note note-verde">
              <strong>Aplicação direta:</strong> normalizando as colunas ($\hat{{A}}$), $C = \hat{{A}}^T \hat{{A}}$ entrega todos os cossenos par a par — base de itens relacionados e recomendações.
            </div>
          </div>
        </section>
        """,

        # 20. Encontrando imagens semelhantes
        rf"""
        <section data-speaker="pedro">
          {hdr("Encontrando imagens semelhantes", "A mesma matriz de cossenos aplicada a fotografias reais", "Pedro")}
          <div class="center-fig">
            <img class="fig-img fig-wide" src="{imgs['fig_imagens_reais']}" alt="Recuperação de fotografias reais semelhantes usando vetores de características">
          </div>
          <div class="two-cols-clean">
            <div class="side-note note-verde">
              <strong>Como funciona:</strong> cada fotografia é convertida em um vetor de distribuição de cores ($\mathbb{{R}}^{{48}}$) e comparada via $C = \hat{{F}}^T\hat{{F}}$.
            </div>
            <div class="side-note note-ocre">
              <strong>Leitura honesta:</strong> histogramas de cor reconhecem variações da mesma flor ($0{{,}}97$ e $0{{,}}96$) frente ao templo ($0{{,}}39$), mas não entendem semântica — motivando embeddings multimodais.
            </div>
          </div>
        </section>
        """,

        # 21. Sistemas de recomendação (visão algébrica)
        rf"""
        <section data-speaker="pedro">
          {hdr("Sistemas de recomendação", "Matriz usuário–item e recomendação colaborativa via Matriz de Gram", "Pedro")}
          <div class="center-fig">
            <img class="fig-img fig-med-wide" src="{imgs['fig_recomendacao']}" alt="Matriz usuário-item e matriz de similaridade item-item">
          </div>
          <div class="two-cols-clean">
            <div class="side-note note-azul">
              <strong>Da tabela à geometria:</strong> cada disciplina (coluna de $R$) é um vetor de avaliações dos estudantes.
            </div>
            <div class="side-note note-ocre">
              <strong>Descoberta automática de afinidade:</strong> $C_R = \hat{{R}}^T\hat{{R}}$ revela dois blocos fortes — <em>Álgebra ↔ Cálculo Numérico</em> e <em>Redes ↔ Segurança</em> (<strong>0,97</strong>).
            </div>
          </div>
        </section>
        """,

        # 22. Classificação de páginas da Web
        rf"""
        <section data-speaker="pedro">
          {hdr("Classificação de páginas da Web", "Na Web, relevância também depende de quem aponta para você", "Pedro")}
          <div class="split split-42-58">
            <div class="col-text">
              <p class="lead">Palavras isoladas podem ser manipuladas. O algoritmo <strong>PageRank</strong> mede autoridade pela estrutura de hiperlinks.</p>
              <ul class="clean-list">
                <li><strong>Navegador aleatório:</strong> segue um link com probabilidade $\alpha = 0{{,}}85$.</li>
                <li><strong>Teleporte ($1-\alpha$):</strong> salta para qualquer página, evitando armadilhas em páginas sem links de saída.</li>
                <li><strong>Resultado no grafo:</strong> <em>Biblioteca</em> concentra links de entrada e lidera com <strong>33,6%</strong>.</li>
              </ul>
            </div>
            <div class="col-media">
              <img class="fig-img" src="{imgs['fig_grafo_web']}" alt="Grafo direcionado de 6 páginas com importâncias PageRank">
            </div>
          </div>
        </section>
        """,

        # 23. PageRank e autovetores (MAN-05 protagonista!)
        rf"""
        <section data-speaker="pedro">
          {hdr("PageRank e autovetores", "O ranking estacionário da Web é o autovetor dominante da matriz Google", "Pedro")}
          <div class="split split-32-68">
            <div class="col-text">
              <div class="eq-hero">$$M\mathbf{{r}} = 1\cdot\mathbf{{r}}$$</div>
              <p class="lead">A matriz de transição $M = \alpha P + (1-\alpha)\mathbf{{v}}\mathbf{{1}}^T$ define um sistema dinâmico que converge para um único estado estável.</p>
              <p class="quiet-note">Pela iteração de potência $\mathbf{{r}}^{{(k+1)}} = M\mathbf{{r}}^{{(k)}}$, a distribuição estabiliza rapidamente no ranking final.</p>
              <button type="button" class="nb-inline-btn" data-open-nb="nb2" data-section="8">Ver autovalores no Notebook →</button>
            </div>
            <div class="col-media">
              {video_block("man05", posters["man05"], "Iteração de potência convergindo para o autovetor estacionário (Biblioteca = 0,336).", height="465px")}
            </div>
          </div>
        </section>
        """,

        # 24. Decomposição em valores singulares (MAN-06 protagonista!)
        rf"""
        <section data-speaker="pedro">
          {hdr("Decomposição em valores singulares (SVD)", "Fatorar qualquer matriz retangular em direções ortogonais ordenadas por importância", "Pedro")}
          <div class="split split-32-68">
            <div class="col-text">
              <div class="eq-hero">$$A = U \Sigma V^T \approx U_k \Sigma_k V_k^T$$</div>
              <p class="lead">Os valores singulares $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ medem a energia de cada componente estrutural.</p>
              <p class="quiet-note">Reter os $k$ primeiros termos gera a <strong>melhor aproximação de posto $k$</strong> possível (Eckart–Young–Mirsky).</p>
              <button type="button" class="nb-inline-btn" data-open-nb="nb2" data-section="10">Ver projeções e SVD no Notebook →</button>
            </div>
            <div class="col-media">
              {video_block("man06", posters["man06"], "Geometria da SVD, truncamento de posto reduzido e projeção ortogonal.", height="465px")}
            </div>
          </div>
        </section>
        """,

        # 25. Reconstruindo fotografias com Álgebra Linear (GEN-07 conceitual + 5 fotos reais GRANDES!)
        rf"""
        <section data-speaker="pedro">
          {hdr("Reconstruindo fotografias com Álgebra Linear", "Uma fotografia em escala de cinza é uma matriz — e a SVD resume sua estrutura", "Pedro")}
          <div class="svd-top-row">
            <div class="svd-concept">
              <img src="{imgs['gen07']}" alt="Esquema conceitual de imagem como matriz de pixels">
              <span>Esquema conceitual: imagem → pixels → matriz</span>
            </div>
            <div class="svd-explain">
              <p>A fotografia real abaixo possui $214 \times 320 = 68\,480$ pixels. Aproximando por $I_k = U_k \Sigma_k V_k^T$, armazenamos apenas $k(h + w + 1)$ parâmetros teóricos.</p>
              <p class="svd-hl">Com apenas <strong>$k = 20$</strong> (<strong>15,6%</strong> dos parâmetros), a forma da flor já é nítida com <strong>98,5%</strong> da energia espectral!</p>
            </div>
          </div>
          <div class="flower-grid">
            <figure><img src="{imgs['fl_orig']}" alt="Fotografia original"><figcaption><strong>Original</strong><span>100% par.</span></figcaption></figure>
            <figure><img src="{imgs['fl_k5']}" alt="Reconstrução SVD posto 5"><figcaption><strong>$k = 5$</strong><span>3,9% · erro 21,8%</span></figcaption></figure>
            <figure class="flower-hi"><img src="{imgs['fl_k20']}" alt="Reconstrução SVD posto 20"><figcaption><strong>$k = 20$</strong><span>15,6% · erro 12,4%</span></figcaption></figure>
            <figure><img src="{imgs['fl_k50']}" alt="Reconstrução SVD posto 50"><figcaption><strong>$k = 50$</strong><span>39,1% · erro 6,1%</span></figcaption></figure>
            <figure><img src="{imgs['fl_k100']}" alt="Reconstrução SVD posto 100"><figcaption><strong>$k = 100$</strong><span>78,1% · erro 1,8%</span></figcaption></figure>
          </div>
        </section>
        """,

        # 26. Encontrando informações pelo significado (FLOW-04 protagonista!)
        rf"""
        <section data-speaker="pedro">
          {hdr("Encontrando informações pelo significado", "Superando a barreira das palavras exatas com espaços semânticos", "Pedro")}
          <div class="split split-38-62">
            <div class="col-text">
              <p class="lead">Se o usuário busca <em>“automóvel”</em> e o documento fala em <em>“carro, motor e estrada”</em>, a busca puramente lexical falha.</p>
              <ul class="clean-list">
                <li><strong>LSI (via SVD):</strong> agrupa termos por coocorrência na própria coleção.</li>
                <li><strong>Espaço semântico contínuo:</strong> textos e imagens de sentido próximo passam a ocupar a mesma vizinhança.</li>
              </ul>
            </div>
            <div class="col-media">
              {video_block("flow04", posters["flow04"], "Documentos e fotografias organizam-se em vizinhanças temáticas; a consulta aproxima-se do grupo relevante.", height="450px")}
            </div>
          </div>
        </section>
        """,

        # 27. Embeddings e busca semântica (PCA real + metáfora GEN-08)
        rf"""
        <section data-speaker="pedro">
          {hdr("Embeddings e busca semântica", "Redes neurais criam vetores densos — mas a busca continua sendo cosseno", "Pedro")}
          <div class="split split-60-40">
            <div class="col-media">
              <img class="fig-img" src="{imgs['fig_embeddings_pca']}" alt="Projeção 2D dos embeddings reais calculados em português">
            </div>
            <div class="col-text">
              <div class="eq-hero">$$\mathbf{{s}} = \hat{{D}}^T \hat{{\mathbf{{q}}}} \in [-1, 1]^n$$</div>
              <p class="lead">Um codificador multilíngue mapeia textos para $\mathbb{{R}}^{{384}}$, acertando paráfrases sem palavras em comum (<strong>0,89</strong>).</p>
              <div class="accent-note">
                <strong>Limite real observado:</strong> embeddings ainda erram negações (<em>“matrizes que não são invertíveis”</em>) — nenhum método é infalível.
              </div>
              <div class="mini-meta-art">
                <img src="{imgs['gen08']}" alt="Metáfora cartográfica de espaço semântico">
                <span>Metáfora visual de vizinhança semântica (dados reais à esquerda).</span>
              </div>
            </div>
          </div>
        </section>
        """,

        # 28. A Álgebra Linear dentro do RAG (MAN-07 protagonista + resultados reais honestos!)
        rf"""
        <section data-speaker="pedro">
          {hdr("A Álgebra Linear dentro do RAG", "Recuperação vetorial sobre 48 trechos e controle de evidência por limiar", "Pedro")}
          <div class="split split-35-65">
            <div class="col-text">
              <div class="eq-hero">$$\mathbf{{s}} = \hat{{D}}^T \hat{{\mathbf{{q}}}}, \quad \max_j s_j \ge 0{{,}}45$$</div>
              <div class="rag-real-box ok">
                <strong>Pergunta na base</strong> (segurança em RAG):<br>
                Similaridade <strong>0,696</strong> → <em>evidência aceita e fontes citadas</em>.
              </div>
              <div class="rag-real-box rej">
                <strong>Pergunta fora da base</strong> (férias IFCE 2027):<br>
                Similaridade <strong>0,402 &lt; 0,45</strong> → <em>recusada sem fabricar resposta</em>.
              </div>
              <p class="quiet-note"><em>Transparência:</em> a etapa de geração por modelo de linguagem não foi executada no ambiente offline disponível; apresentamos os resultados reais da recuperação documental.</p>
            </div>
            <div class="col-media">
              {video_block("man07", posters["man07"], "Produto matriz-vetor filtrando os 48 trechos da coleção pelo limiar de evidência.", height="460px")}
            </div>
          </div>
        </section>
        """,

        # 29. Demonstração computacional — Notebook do Pedro
        rf"""
        <section data-speaker="pedro">
          {hdr("Demonstração computacional — Aplicações e RAG", "Comparação experimental reprodutível e exploração ao vivo", "Pedro")}
          <div class="split split-56-44">
            <div class="col-media">
              <img class="fig-img" src="{imgs['fig_comparacao_final']}" alt="Comparação experimental entre Bag of Words, TF-IDF, LSI e Embeddings">
              <div class="timing-strip">
                <div><strong>11,25 ms</strong><span>codificação neural</span></div>
                <div class="timing-vs">vs.</div>
                <div class="timing-hi"><strong>0,053 ms</strong><span>busca linear $\hat{{D}}^T\hat{{\mathbf{{q}}}}$ (212× mais rápida!)</span></div>
              </div>
            </div>
            <div class="col-text">
              <p class="lead">Os resultados confirmam ganho médio progressivo (<strong>0,79 → 0,90</strong> em NDCG@5), mas cada método tem seu nicho — em consultas lexicais simples, modelos clássicos superam embeddings.</p>
              <p class="quiet-note">No notebook integrado, é possível variar o limiar do RAG, inspecionar a reconstrução da fotografia e conferir todas as implementações em Python.</p>
              <div class="demo-actions">
                <button type="button" class="btn-hero" data-open-nb="nb2">Abrir Notebook do Pedro (completo)</button>
                <button type="button" class="btn-ghost" data-download-nb="nb2">Baixar .ipynb</button>
              </div>
            </div>
          </div>
        </section>
        """,

        # 30. Conclusão e referências
        rf"""
        <section data-speaker="pedro">
          {hdr("Conclusão e Referências", "Da geometria de vetores à Inteligência Artificial Generativa", "Pedro")}
          <div class="split split-48-52">
            <div class="col-text">
              <h3 class="sub-h3">Síntese do trabalho</h3>
              <ol class="step-list">
                <li><strong>Unidade matemática:</strong> o mesmo produto interno normalizado $\hat{{\mathbf{{q}}}}^T\hat{{\mathbf{{d}}}}$ conecta busca lexical, recomendação, imagens e RAG.</li>
                <li><strong>Ferramentas complementares:</strong> transformações diagonais (TF-IDF), autovetores (PageRank), decomposição SVD e embeddings resolvem limites distintos.</li>
                <li><strong>Eficiência computacional:</strong> em sistemas modernos de IA, a busca vetorial linear executa em <strong>0,053 ms</strong> em CPU.</li>
              </ol>
              <div class="repo-foot">
                Repositório aberto e reprodutível:<br>
                <code>github.com/ccauepereira/trabalho-algebra</code>
              </div>
            </div>
            <div class="col-text">
              <h3 class="sub-h3">Referências essenciais</h3>
              <ul class="ref-list">
                <li><strong>Steinbruch, A.; Winterle, P.</strong> (1987). <em>Álgebra Linear</em>. McGraw-Hill / Pearson.</li>
                <li><strong>Strang, G.</strong> (2016). <em>Introduction to Linear Algebra</em>. Wellesley-Cambridge Press.</li>
                <li><strong>Manning, C. D.; Raghavan, P.; Schütze, H.</strong> (2008). <em>Introduction to Information Retrieval</em>. Cambridge Univ. Press.</li>
                <li><strong>Brin, S.; Page, L.</strong> (1998). <em>The Anatomy of a Large-Scale Hypertextual Web Search Engine</em>. WWW7.</li>
                <li><strong>Deerwester, S. et al.</strong> (1990). <em>Indexing by Latent Semantic Analysis</em>. JASIS.</li>
                <li><strong>Lewis, P. et al.</strong> (2020). <em>Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks</em>. NeurIPS.</li>
                <li><strong>Reimers, N.; Gurevych, I.</strong> (2019). <em>Sentence-BERT</em>. EMNLP.</li>
              </ul>
            </div>
          </div>
        </section>
        """,
    ]

    assert len(slides) == 30, f"Esperado 30 slides, obtido {len(slides)}"
    joined = "\n".join(slides)

    # Auditoria automática estrita contra identificadores internos nos textos visíveis dos 30 slides
    texto_visivel = re.sub(r"<[^>]+>", " ", joined)
    texto_visivel = re.sub(r"\s+", " ", texto_visivel)
    proibidos = [
        r"\bP[0-9]{1,2}\b",
        r"\bA[01]\b",
        r"\bGEN-\d+\b",
        r"\bFLOW-\d+\b",
        r"\bMAN-\d+\b",
        r"\bREC-\d+\b",
        r"\bM[1-4]\b",
        r"\bPASS\b",
        r"\bPARTIAL\b",
        r"\bFAIL\b",
        r"\bDOC-\d+",
        r"Espaço.*reservado",
        r"Animação reservada",
        r"\bPiloto\b",
        r"\bProtótipo\b",
    ]
    for pat in proibidos:
        m = re.search(pat, texto_visivel)
        assert not m, f"IDENTIFICADOR INTERNO DETECTADO NOS SLIDES ({pat}): '{m.group(0)}'"
    print("[OK] Auditoria de 30 slides: ZERO identificadores internos encontrados!")
    return joined


def main() -> None:
    print("Carregando recursos locais para empacotamento autossuficiente...")

    reveal_css = (VENDOR / "reveal.js" / "dist" / "reveal.css").read_text(encoding="utf-8")
    reveal_js = (VENDOR / "reveal.js" / "dist" / "reveal.js").read_text(encoding="utf-8")
    katex_css = build_katex_css_inline()
    katex_js = (VENDOR / "katex" / "dist" / "katex.min.js").read_text(encoding="utf-8")
    katex_auto_js = (VENDOR / "katex" / "dist" / "contrib" / "auto-render.min.js").read_text(encoding="utf-8")
    cm_fonts_css = build_cm_fonts_css()

    # Imagens (todas em WebP/JPEG leves e nítidas)
    gerar = RAIZ / "apresentacao" / "assets" / "gerar"
    rec = RAIZ / "apresentacao" / "assets" / "reconstruir"
    imgs = {
        "capa": data_uri(BUNDLE / "GEN-01_capa_tratada.webp", "image/webp"),
        "gen02": data_uri(gerar / "GEN-02.webp", "image/webp"),
        "gen03": data_uri(gerar / "GEN-03.webp", "image/webp"),
        "gen04": data_uri(gerar / "GEN-04.webp", "image/webp"),
        "gen05": data_uri(gerar / "GEN-05.webp", "image/webp"),
        "gen06": data_uri(gerar / "GEN-06.jpeg", "image/jpeg"),
        "gen07": data_uri(gerar / "GEN-07.webp", "image/webp"),
        "gen08": data_uri(gerar / "GEN-08.webp", "image/webp"),
        "fig_matriz_A": data_uri(SLIDE_FIGS / "fig_matriz_A.webp", "image/webp"),
        "fig_ranking_tfidf": data_uri(SLIDE_FIGS / "fig_ranking_tfidf.webp", "image/webp"),
        "fig_gram": data_uri(SLIDE_FIGS / "fig_gram.webp", "image/webp"),
        "fig_imagens_reais": data_uri(SLIDE_FIGS / "fig_imagens_reais.webp", "image/webp"),
        "fig_recomendacao": data_uri(SLIDE_FIGS / "fig_recomendacao.webp", "image/webp"),
        "fig_grafo_web": data_uri(SLIDE_FIGS / "fig_grafo_web.webp", "image/webp"),
        "fig_embeddings_pca": data_uri(SLIDE_FIGS / "fig_embeddings_pca.webp", "image/webp"),
        "fig_comparacao_final": data_uri(SLIDE_FIGS / "fig_comparacao_final.webp", "image/webp"),
        "fl_orig": data_uri(rec / "SVD_flower_orig.png", "image/png"),
        "fl_k5": data_uri(rec / "SVD_flower_k5.png", "image/png"),
        "fl_k20": data_uri(rec / "SVD_flower_k20.png", "image/png"),
        "fl_k50": data_uri(rec / "SVD_flower_k50.png", "image/png"),
        "fl_k100": data_uri(rec / "SVD_flower_k100.png", "image/png"),
    }

    posters = {
        "flow01": data_uri(BUNDLE / "FLOW-01_f4.webp", "image/webp"),
        "flow02": data_uri(BUNDLE / "FLOW-02_limpo_poster.webp", "image/webp"),
        "flow03": data_uri(BUNDLE / "FLOW-03_f4.webp", "image/webp"),
        "flow04": data_uri(BUNDLE / "FLOW-04_f5.webp", "image/webp"),
        "man01": data_uri(BUNDLE / "man01_poster.webp", "image/webp"),
        "man02": data_uri(BUNDLE / "man02_poster.webp", "image/webp"),
        "man03": data_uri(BUNDLE / "man03_poster.webp", "image/webp"),
        "man04": data_uri(BUNDLE / "man04_poster.webp", "image/webp"),
        "man05": data_uri(BUNDLE / "man05_poster.webp", "image/webp"),
        "man06": data_uri(BUNDLE / "man06_poster.webp", "image/webp"),
        "man07": data_uri(BUNDLE / "man07_poster.webp", "image/webp"),
    }

    # 11 Vídeos (4 Google Flow + 7 Manim 1080p) em Base64 para criação lazy de Blob URLs
    man_dir = RAIZ / "animacoes" / "export" / "videos"
    videos_b64 = {
        "flow01": b64_file(BUNDLE / "FLOW-01_web.mp4"),
        "flow02": b64_file(BUNDLE / "FLOW-02_web.mp4"),
        "flow03": b64_file(BUNDLE / "FLOW-03_web.mp4"),
        "flow04": b64_file(BUNDLE / "FLOW-04_web.mp4"),
        "man01": b64_file(man_dir / "man01.mp4"),
        "man02": b64_file(man_dir / "man02.mp4"),
        "man03": b64_file(man_dir / "man03.mp4"),
        "man04": b64_file(man_dir / "man04.mp4"),
        "man05": b64_file(man_dir / "man05.mp4"),
        "man06": b64_file(man_dir / "man06.mp4"),
        "man07": b64_file(man_dir / "man07.mp4"),
    }

    # Dados dos 2 notebooks executados + dados interativos
    nb_data = json.loads((BUNDLE / "notebooks_executados.json").read_text(encoding="utf-8"))
    # Anexa as 5 imagens reais da flor ao payload interativo do Notebook 2 (explorador SVD)
    nb_data["interactive"]["svd_flower"] = [
        {"k": "Original", "pct": "100%", "erro": "0,0%", "energia": "100,0%", "params": "68.480", "src": imgs["fl_orig"]},
        {"k": "k = 5", "pct": "3,9%", "erro": "21,8%", "energia": "95,2%", "params": "2.675", "src": imgs["fl_k5"]},
        {"k": "k = 20", "pct": "15,6%", "erro": "12,4%", "energia": "98,5%", "params": "10.700", "src": imgs["fl_k20"]},
        {"k": "k = 50", "pct": "39,1%", "erro": "6,1%", "energia": "99,6%", "params": "26.750", "src": imgs["fl_k50"]},
        {"k": "k = 100", "pct": "78,1%", "erro": "1,8%", "energia": "99,97%", "params": "53.500", "src": imgs["fl_k100"]},
    ]

    slides_html = build_slides_html(imgs, posters)

    custom_css = r"""
:root {
  --bg: #FAF8F4;
  --paper: #FFFFFF;
  --ink: #1E242B;
  --navy: #1B3A5C;
  --ocre: #C2591A;
  --green: #2D6A4F;
  --slate: #5E6B78;
  --line: #DDD8CE;
  --soft: #F2EFE7;
  --soft-ocre: #FBF1EA;
  --soft-green: #EAF3EE;
  --font-main: 'Computer Modern', Georgia, serif;
  --font-mono: 'Computer Modern Typewriter', monospace;
}

* { box-sizing: border-box; }

html, body {
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100%;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-main);
  -webkit-font-smoothing: antialiased;
}

/* Reveal.js overrides */
.reveal-viewport { background: var(--bg); }
.reveal {
  font-family: var(--font-main);
  font-size: 22px;
  color: var(--ink);
}
.reveal .slides { text-align: left; }
.reveal .slides section {
  height: 720px;
  padding: 26px 46px 34px 46px;
  display: flex !important;
  flex-direction: column;
  justify-content: flex-start;
  background: var(--bg);
}
.reveal h1, .reveal h2, .reveal h3, .reveal h4 {
  font-family: var(--font-main);
  font-weight: 700;
  color: var(--navy);
  text-transform: none;
  letter-spacing: -0.01em;
  margin: 0;
  line-height: 1.15;
}
.reveal p { margin: 0 0 12px 0; line-height: 1.42; }
.reveal code, .reveal pre { font-family: var(--font-mono); }
.reveal .progress { height: 4px; color: var(--ocre); background: rgba(27,58,92,0.12); }
.reveal .slide-number {
  font-family: var(--font-main);
  font-size: 14px;
  color: var(--slate);
  background: transparent;
  right: 22px;
  bottom: 12px;
}
.reveal .controls { color: var(--navy); bottom: 12px; right: 76px; }

/* Barra superior global super discreta */
.top-toolbar {
  position: fixed;
  top: 10px;
  right: 16px;
  z-index: 40;
  display: flex;
  gap: 8px;
  align-items: center;
  opacity: 0.86;
  transition: opacity 0.2s;
}
.top-toolbar:hover { opacity: 1; }
.tb-btn {
  font-family: var(--font-main);
  font-size: 13px;
  font-weight: 700;
  color: var(--navy);
  background: rgba(250,248,244,0.92);
  border: 1px solid var(--line);
  border-radius: 4px;
  padding: 5px 11px;
  cursor: pointer;
  transition: all 0.15s ease;
}
.tb-btn:hover {
  border-color: var(--ocre);
  color: var(--ocre);
  background: var(--paper);
}

/* Cabeçalho padrão dos slides */
.slide-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 20px;
  border-bottom: 1.5px solid var(--line);
  padding-bottom: 10px;
  margin-bottom: 18px;
  flex-shrink: 0;
}
.slide-head h2 { font-size: 35px; color: var(--navy); }
.slide-sub { font-size: 18.5px; color: var(--slate); margin: 4px 0 0 0 !important; font-style: italic; }
.speaker-pill {
  font-size: 13px;
  color: var(--slate);
  white-space: nowrap;
  padding-bottom: 3px;
  border-bottom: 2px solid transparent;
}
.sp-iud { border-bottom-color: rgba(27,58,92,0.35); }
.sp-ped { border-bottom-color: rgba(194,89,26,0.45); }

/* SLIDE 1 — CAPA */
.reveal .slides section.slide-cover { padding: 0; }
.cover-wrap {
  display: grid;
  grid-template-columns: 51% 49%;
  width: 100%;
  height: 720px;
}
.cover-left {
  padding: 56px 34px 48px 66px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  position: relative;
}
.cover-left::before {
  content: "";
  position: absolute;
  left: 42px;
  top: 64px;
  bottom: 64px;
  width: 3.5px;
  background: var(--ocre);
}
.cover-inst { display: flex; flex-direction: column; gap: 3px; margin-bottom: 36px; }
.inst-main { font-size: 15px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--slate); }
.inst-sub { font-size: 16px; color: var(--slate); }
.cover-title { font-size: 58px !important; line-height: 1.04 !important; color: var(--navy); margin-bottom: 18px !important; }
.cover-subtitle { font-size: 26px; line-height: 1.28; color: var(--ink); margin-bottom: 28px !important; }
.cover-rule { width: 88px; height: 2.5px; background: var(--ocre); margin-bottom: 28px; }
.authors-label { font-size: 15px; color: var(--slate); display: block; margin-bottom: 6px; font-style: italic; }
.author-name { font-size: 21px; font-weight: 700; color: var(--ink); line-height: 1.38; }
.cover-right {
  height: 720px;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  overflow: hidden;
}
.cover-right img {
  height: 720px;
  width: auto;
  max-width: 100%;
  object-fit: cover;
  object-position: right center;
  display: block;
  -webkit-mask-image: linear-gradient(to right, transparent 0%, black 14%);
  mask-image: linear-gradient(to right, transparent 0%, black 14%);
}

/* Layouts limpos e variados */
.split {
  display: grid;
  gap: 30px;
  align-items: center;
  flex: 1;
  min-height: 0;
}
.split-42-58 { grid-template-columns: 42% 55%; }
.split-45-55 { grid-template-columns: 44% 53%; }
.split-48-52 { grid-template-columns: 47% 50%; }
.split-38-62 { grid-template-columns: 37% 60%; }
.split-36-64 { grid-template-columns: 35% 62%; }
.split-35-65 { grid-template-columns: 34% 63%; }
.split-32-68 { grid-template-columns: 32% 65%; }
.split-62-38 { grid-template-columns: 60% 37%; }
.split-60-40 { grid-template-columns: 58% 39%; }
.split-56-44 { grid-template-columns: 55% 42%; }

.col-text { display: flex; flex-direction: column; gap: 13px; }
.col-media { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 0; }

.lead { font-size: 22px; line-height: 1.38; color: var(--ink); }
.quiet-note { font-size: 17.5px; color: var(--slate); line-height: 1.38; }
.top-statement { font-size: 21px; line-height: 1.36; color: var(--ink); margin-bottom: 10px !important; }

.accent-note {
  border-left: 3.5px solid var(--ocre);
  background: var(--soft-ocre);
  padding: 12px 16px;
  font-size: 18.5px;
  line-height: 1.38;
}

.clean-list, .step-list {
  margin: 0;
  padding-left: 22px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  font-size: 20px;
  line-height: 1.36;
}
.clean-list li::marker { color: var(--ocre); }
.step-list li::marker { color: var(--navy); font-weight: 700; }

/* Imagens e figuras grandes sem molduras pesadas */
.art-img {
  max-width: 100%;
  max-height: 500px;
  object-fit: contain;
  display: block;
}
.art-wide { max-height: 360px; }
.art-wide-mid { max-height: 375px; }
.fig-img {
  max-width: 100%;
  max-height: 495px;
  object-fit: contain;
  display: block;
}
.fig-wide { max-height: 350px; }
.fig-med-wide { max-height: 390px; }
.center-art, .center-fig {
  display: flex;
  justify-content: center;
  align-items: center;
  flex: 1;
  min-height: 0;
}
.media-caption {
  font-size: 15.5px;
  color: var(--slate);
  font-style: italic;
  text-align: center;
  margin-top: 8px;
}

/* Vídeos protagonistas integrados */
.stage-top { display: flex; justify-content: center; flex: 1; align-items: center; }
.video-stage { width: 100%; display: flex; flex-direction: column; align-items: center; }
.video-frame {
  position: relative;
  width: fit-content;
  max-width: 100%;
  margin: 0 auto;
  display: flex;
  justify-content: center;
  background: var(--bg);
}
.video-frame.is-manim::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 8.1%;
  background: #FAF8F4;
  z-index: 3;
  pointer-events: none;
  border-radius: 4px 4px 0 0;
}
.slide-video {
  max-width: 100%;
  max-height: var(--vh, 460px);
  width: auto;
  height: auto;
  border-radius: 4px;
  box-shadow: 0 4px 18px rgba(27,58,92,0.09);
  background: var(--bg);
  display: block;
}
.vid-controls {
  position: absolute;
  bottom: 10px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(30,36,43,0.74);
  color: #FAF8F4;
  padding: 4px 12px;
  border-radius: 20px;
  opacity: 0.28;
  transition: opacity 0.2s ease;
  min-width: 240px;
}
.video-frame:hover .vid-controls { opacity: 0.96; }
.vid-btn {
  background: none;
  border: none;
  color: #FAF8F4;
  font-size: 14px;
  cursor: pointer;
  padding: 0 3px;
  line-height: 1;
}
.vid-btn:hover { color: #F5B688; }
.vid-bar { flex: 1; height: 4px; background: rgba(255,255,255,0.28); border-radius: 2px; overflow: hidden; cursor: pointer; }
.vid-fill { height: 100%; width: 0%; background: #E39B6D; }
.vid-time { font-family: var(--font-mono); font-size: 12px; color: #EAE6DF; min-width: 34px; text-align: right; }

/* Fluxo horizontal Slide 3 */
.flow-strip {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  margin-top: 12px;
  padding-top: 10px;
  border-top: 1px solid var(--line);
}
.flow-step { display: flex; align-items: center; gap: 8px; font-size: 18px; color: var(--ink); }
.flow-step-hi { color: var(--ocre); font-weight: 700; }
.step-num {
  width: 26px; height: 26px; border-radius: 50%;
  background: var(--navy); color: #FAF8F4;
  display: inline-flex; align-items: center; justify-content: center;
  font-size: 14px; font-weight: 700;
}
.flow-step-hi .step-num { background: var(--ocre); }
.flow-arrow { color: var(--slate); font-size: 20px; }

/* Duas notas inferiores limpas */
.two-cols-clean {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin-top: 12px;
}
.side-note {
  padding: 10px 15px;
  font-size: 17.5px;
  line-height: 1.35;
  border-left: 3.5px solid var(--navy);
  background: var(--soft);
}
.note-ocre { border-left-color: var(--ocre); background: var(--soft-ocre); }
.note-verde { border-left-color: var(--green); background: var(--soft-green); }
.note-azul { border-left-color: var(--navy); background: #EFF3F7; }

/* Slide 9 — Mapa matemático */
.math-map {
  display: grid;
  grid-template-columns: 24% 50% 24%;
  gap: 14px;
  align-items: center;
  flex: 1;
}
.map-col { display: flex; flex-direction: column; gap: 28px; }
.map-item { border-left: 2.5px solid var(--navy); padding-left: 12px; }
.map-item h4 { font-size: 19px; margin-bottom: 4px; color: var(--navy); }
.map-item p { font-size: 16.5px; color: var(--ink); margin: 0; line-height: 1.32; }
.map-center { display: flex; flex-direction: column; align-items: center; gap: 10px; }
.map-center img { max-height: 380px; }
.al-highlight {
  background: var(--soft-ocre);
  border-top: 2px solid var(--ocre);
  padding: 9px 14px;
  font-size: 16.5px;
  text-align: center;
  line-height: 1.32;
}

/* Fórmulas de destaque */
.eq-hero {
  font-size: 26px;
  color: var(--navy);
  padding: 6px 0;
}
.eq-hero .katex-display { margin: 0.2em 0; text-align: left; }

/* Slide 16 — Trio TF/DF/IDF + tabela limpa */
.concept-trio { display: flex; flex-direction: column; gap: 14px; margin-top: 4px; }
.trio-row { display: flex; align-items: baseline; gap: 12px; font-size: 19px; line-height: 1.35; }
.tag-ocre, .tag-azul, .tag-verde {
  font-weight: 700; font-size: 15px; padding: 2px 9px; border-radius: 3px; color: white; min-width: 48px; text-align: center;
}
.tag-ocre { background: var(--ocre); }
.tag-azul { background: var(--navy); }
.tag-verde { background: var(--green); }
.formula-card-light {
  width: 100%;
  padding: 18px 24px;
  border-left: 3px solid var(--navy);
  background: var(--paper);
}
.fc-label { font-size: 15px; color: var(--slate); text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px; }
.clean-table { width: 100%; border-collapse: collapse; margin-top: 14px; font-size: 18px; }
.clean-table th, .clean-table td { padding: 8px 10px; border-bottom: 1px solid var(--line); text-align: left; }
.clean-table th { color: var(--navy); font-weight: 700; border-bottom: 1.5px solid var(--navy); }
.clean-table .row-hi { background: var(--soft-ocre); color: var(--ocre); }

/* Slide 25 — SVD Fotografias reais GRANDES */
.svd-top-row {
  display: grid;
  grid-template-columns: 44% 53%;
  gap: 28px;
  align-items: center;
  margin-bottom: 14px;
}
.svd-concept { display: flex; flex-direction: column; align-items: center; }
.svd-concept img { max-height: 145px; object-fit: contain; }
.svd-concept span { font-size: 13.5px; color: var(--slate); font-style: italic; margin-top: 2px; }
.svd-explain p { font-size: 18.5px; line-height: 1.36; margin-bottom: 8px; }
.svd-hl { color: var(--ocre); }
.flower-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 14px;
  align-items: start;
  flex: 1;
}
.flower-grid figure { margin: 0; text-align: center; }
.flower-grid img {
  width: 100%;
  height: auto;
  display: block;
  border-radius: 3px;
  border: 2px solid transparent;
}
.flower-grid .flower-hi img { border-color: var(--ocre); box-shadow: 0 4px 14px rgba(194,89,26,0.22); }
.flower-grid figcaption { margin-top: 7px; display: flex; flex-direction: column; gap: 2px; font-size: 16.5px; }
.flower-grid figcaption span { font-size: 14.5px; color: var(--slate); }
.flower-grid .flower-hi figcaption strong,
.flower-grid .flower-hi figcaption span { color: var(--ocre); }

/* Slide 27 — Mini metáfora */
.mini-meta-art { display: flex; align-items: center; gap: 12px; margin-top: 4px; }
.mini-meta-art img { height: 76px; border-radius: 3px; }
.mini-meta-art span { font-size: 14.5px; color: var(--slate); font-style: italic; line-height: 1.28; }

/* Slide 28 — RAG caixas leves */
.rag-real-box { padding: 10px 14px; font-size: 17px; line-height: 1.32; border-left: 3.5px solid var(--green); background: var(--soft-green); }
.rag-real-box.rej { border-left-color: var(--ocre); background: var(--soft-ocre); }

/* Slide 15 e 29 — Portais dos Notebooks */
.demo-portal {
  display: grid;
  grid-template-columns: 54% 43%;
  gap: 30px;
  align-items: center;
  flex: 1;
}
.mini-search { margin: 10px 0 14px 0; }
.mini-search label { display: block; font-size: 15.5px; color: var(--slate); margin-bottom: 6px; font-style: italic; }
.search-row { display: flex; gap: 8px; }
.search-row input {
  flex: 1; font-family: var(--font-main); font-size: 18px; padding: 8px 12px;
  border: 1.5px solid var(--line); border-radius: 4px; background: var(--paper); color: var(--ink);
}
.mini-results { margin-top: 10px; font-size: 16px; display: flex; flex-direction: column; gap: 6px; }
.res-row { display: grid; grid-template-columns: 44px 1fr 120px; gap: 10px; align-items: center; padding: 5px 8px; background: var(--paper); border-left: 3px solid var(--navy); }
.res-row.top1 { border-left-color: var(--ocre); background: var(--soft-ocre); }
.res-score { font-family: var(--font-mono); font-size: 14.5px; font-weight: 700; text-align: right; color: var(--navy); }
.res-row.top1 .res-score { color: var(--ocre); }

.code-showcase { background: var(--paper); border-left: 3.5px solid var(--navy); padding: 18px 20px; }
.code-title { font-size: 15px; font-weight: 700; color: var(--navy); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px; }
.code-showcase pre { margin: 0; font-size: 15.5px; line-height: 1.45; white-space: pre-wrap; color: var(--ink); }
.code-foot { font-size: 15px; color: var(--slate); font-style: italic; margin-top: 12px !important; margin-bottom: 0 !important; }

.demo-actions { display: flex; gap: 12px; margin-top: 10px; flex-wrap: wrap; }
.btn-hero, .btn-primary, .btn-ghost, .nb-inline-btn {
  font-family: var(--font-main);
  cursor: pointer;
  border-radius: 4px;
  transition: all 0.15s ease;
}
.btn-hero {
  background: var(--navy); color: #FAF8F4; border: none;
  font-size: 18px; font-weight: 700; padding: 11px 20px;
}
.btn-hero:hover { background: var(--ocre); }
.btn-primary {
  background: var(--ocre); color: #FAF8F4; border: none;
  font-size: 17px; font-weight: 700; padding: 8px 18px;
}
.btn-primary:hover { background: var(--navy); }
.btn-ghost {
  background: transparent; color: var(--navy); border: 1.5px solid var(--navy);
  font-size: 16.5px; font-weight: 700; padding: 10px 16px;
}
.btn-ghost:hover { border-color: var(--ocre); color: var(--ocre); }
.nb-inline-btn {
  align-self: flex-start;
  background: transparent; color: var(--ocre); border: 1px solid rgba(194,89,26,0.45);
  font-size: 15.5px; font-weight: 700; padding: 5px 12px; margin-top: 4px;
}
.nb-inline-btn:hover { background: var(--soft-ocre); }

/* Slide 29 — Faixa de tempos */
.timing-strip {
  display: flex; align-items: center; justify-content: center; gap: 22px;
  margin-top: 12px; padding: 10px 16px; background: var(--paper); border-top: 1.5px solid var(--line);
  width: 100%;
}
.timing-strip > div { display: flex; flex-direction: column; align-items: center; }
.timing-strip strong { font-size: 23px; color: var(--ocre); }
.timing-strip span { font-size: 14.5px; color: var(--slate); }
.timing-strip .timing-hi strong { color: var(--green); }
.timing-vs { font-style: italic; color: var(--slate); font-size: 18px; }

/* Slide 30 — Referências */
.sub-h3 { font-size: 23px !important; color: var(--navy); margin-bottom: 10px !important; }
.ref-list {
  margin: 0; padding-left: 18px;
  display: flex; flex-direction: column; gap: 9px;
  font-size: 16.5px; line-height: 1.32;
}
.repo-foot {
  margin-top: 16px; padding-top: 12px; border-top: 1px solid var(--line);
  font-size: 17px; color: var(--slate);
}
.repo-foot code { color: var(--navy); font-weight: 700; font-size: 16px; }

/* ============================================================================
   PAINEL INTEGRADO DE NOTEBOOKS (MODAL DE APROFUNDAMENTO E DEMONSTRAÇÃO)
   ============================================================================ */
.nb-overlay {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(27, 58, 92, 0.42);
  display: none;
  justify-content: center;
  align-items: center;
  padding: 20px;
}
.nb-overlay.open { display: flex; }
.nb-modal {
  width: min(1180px, 96vw);
  height: 92vh;
  background: var(--bg);
  border-radius: 6px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.28);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border: 1px solid var(--line);
}
.nb-topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 14px;
  padding: 12px 22px;
  background: var(--navy);
  color: #FAF8F4;
  flex-shrink: 0;
}
.nb-tabs { display: flex; gap: 8px; align-items: center; }
.nb-tab {
  font-family: var(--font-main);
  font-size: 15px; font-weight: 700;
  padding: 6px 14px; border-radius: 4px;
  border: 1px solid rgba(255,255,255,0.28);
  background: transparent; color: #EAE6DF; cursor: pointer;
}
.nb-tab.active { background: var(--ocre); border-color: var(--ocre); color: #FFFFFF; }
.nb-top-actions { display: flex; gap: 10px; align-items: center; }
.nb-back-btn {
  font-family: var(--font-main);
  font-size: 15px; font-weight: 700;
  background: #FAF8F4; color: var(--navy);
  border: none; border-radius: 4px; padding: 7px 15px; cursor: pointer;
}
.nb-back-btn:hover { background: #FBF1EA; color: var(--ocre); }
.nb-dl-btn {
  font-family: var(--font-main);
  font-size: 14px; background: transparent; color: #FAF8F4;
  border: 1px solid rgba(255,255,255,0.45); border-radius: 4px; padding: 6px 12px; cursor: pointer;
}
.nb-dl-btn:hover { border-color: #E39B6D; color: #E39B6D; }

.nb-body {
  flex: 1;
  overflow-y: auto;
  padding: 24px 36px 40px 36px;
  font-size: 17.5px;
  line-height: 1.5;
}
.nb-interactive-box {
  background: var(--paper);
  border: 1px solid var(--line);
  border-left: 4px solid var(--ocre);
  padding: 16px 20px;
  margin-bottom: 24px;
  border-radius: 4px;
}
.nb-interactive-box h3 { color: var(--ocre); font-size: 20px; margin: 0 0 8px 0; }
.nb-cell-md { margin: 18px 0 10px 0; }
.nb-cell-md h1 { font-size: 28px; color: var(--navy); border-bottom: 1.5px solid var(--line); padding-bottom: 6px; margin: 10px 0 12px 0; }
.nb-cell-md h2 { font-size: 22px; color: var(--navy); margin: 22px 0 8px 0; }
.nb-cell-md h3 { font-size: 19px; color: var(--ocre); margin: 14px 0 6px 0; }
.nb-cell-md ul, .nb-cell-md ol { padding-left: 24px; margin: 6px 0 10px 0; }
.nb-cell-md blockquote { border-left: 3px solid var(--ocre); margin: 10px 0; padding: 6px 14px; background: var(--soft-ocre); }

.nb-cell-code {
  margin: 12px 0 22px 0;
  border: 1px solid var(--line);
  border-radius: 4px;
  background: var(--paper);
  overflow: hidden;
}
.nb-code-hdr {
  background: var(--soft);
  padding: 5px 14px;
  font-size: 13px;
  color: var(--slate);
  font-family: var(--font-mono);
  border-bottom: 1px solid var(--line);
  display: flex;
  justify-content: space-between;
}
.nb-cell-code pre.nb-src {
  margin: 0;
  padding: 12px 16px;
  font-family: var(--font-mono);
  font-size: 13.5px;
  line-height: 1.42;
  overflow-x: auto;
  background: #FCFBFA;
  color: var(--ink);
}
.nb-stdout {
  margin: 0;
  padding: 10px 16px;
  font-family: var(--font-mono);
  font-size: 13px;
  line-height: 1.38;
  background: #F4F6F8;
  border-top: 1px solid var(--line);
  color: #1B3A5C;
  white-space: pre-wrap;
  max-height: 300px;
  overflow-y: auto;
}
.nb-figs {
  padding: 12px 16px;
  border-top: 1px solid var(--line);
  display: flex;
  flex-direction: column;
  gap: 12px;
  align-items: center;
  background: white;
}
.nb-figs img { max-width: 100%; max-height: 430px; object-fit: contain; }

/* Controles interativos dentro dos notebooks */
.widget-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 10px; }
.widget-card { background: var(--bg); padding: 12px 15px; border-radius: 4px; border: 1px solid var(--line); }
.widget-card h4 { margin: 0 0 8px 0; color: var(--navy); font-size: 17px; }
.slider-row { display: flex; align-items: center; gap: 10px; margin: 8px 0; font-size: 15.5px; }
.slider-row input[type="range"] { flex: 1; accent-color: var(--ocre); }
.svd-btns { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 10px; }
.svd-kbtn {
  font-family: var(--font-main); font-size: 14.5px; font-weight: 700;
  padding: 5px 11px; border: 1px solid var(--navy); background: white; color: var(--navy);
  border-radius: 4px; cursor: pointer;
}
.svd-kbtn.active { background: var(--ocre); border-color: var(--ocre); color: white; }
.rag-bars { display: flex; align-items: flex-end; gap: 2px; height: 110px; padding: 8px 4px 0 4px; position: relative; background: white; border: 1px solid var(--line); margin-top: 8px; }
.rag-bar { flex: 1; background: #C7CDD4; min-width: 3px; }
.rag-bar.hi-ok { background: var(--green); }
.rag-bar.hi-no { background: var(--ocre); }
.rag-tau-line { position: absolute; left: 0; right: 0; border-top: 2px dashed var(--ink); pointer-events: none; }
"""

    app_js = r"""
(function() {
  'use strict';

  // 1. Mapa lazy de vídeos Base64 -> Blob URLs (zero dependência externa, baixa memória)
  const VIDEO_B64 = window.__VIDEOS_B64__ || {};
  const videoBlobUrls = {};

  function getVideoUrl(id) {
    if (videoBlobUrls[id]) return videoBlobUrls[id];
    const b64 = VIDEO_B64[id];
    if (!b64) return null;
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    const blob = new Blob([bytes], { type: 'video/mp4' });
    videoBlobUrls[id] = URL.createObjectURL(blob);
    return videoBlobUrls[id];
  }

  function ensureVideoLoaded(videoEl) {
    if (!videoEl || videoEl.dataset.loaded === '1') return;
    const url = getVideoUrl(videoEl.dataset.vid);
    if (url) {
      videoEl.src = url;
      videoEl.dataset.loaded = '1';
      videoEl.load();
    }
  }

  function fmtTime(sec) {
    if (!isFinite(sec)) return '0:00';
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return m + ':' + (s < 10 ? '0' : '') + s;
  }

  function setupVideoControls() {
    document.querySelectorAll('.video-frame').forEach(frame => {
      const vid = frame.querySelector('video.slide-video');
      const btnToggle = frame.querySelector('.vid-toggle');
      const btnRestart = frame.querySelector('.vid-restart');
      const bar = frame.querySelector('.vid-bar');
      const fill = frame.querySelector('.vid-fill');
      const timeEl = frame.querySelector('.vid-time');
      if (!vid) return;

      vid.muted = true;
      vid.addEventListener('timeupdate', () => {
        if (vid.duration) {
          fill.style.width = (100 * vid.currentTime / vid.duration).toFixed(1) + '%';
          timeEl.textContent = fmtTime(vid.currentTime);
        }
      });
      vid.addEventListener('play', () => { btnToggle.textContent = '⏸'; });
      vid.addEventListener('pause', () => { btnToggle.textContent = '▶'; });
      vid.addEventListener('ended', () => { btnToggle.textContent = '▶'; });

      btnToggle.addEventListener('click', e => {
        e.stopPropagation();
        ensureVideoLoaded(vid);
        if (vid.paused || vid.ended) {
          if (vid.ended) vid.currentTime = 0;
          vid.play().catch(() => {});
        } else {
          vid.pause();
        }
      });
      btnRestart.addEventListener('click', e => {
        e.stopPropagation();
        ensureVideoLoaded(vid);
        vid.currentTime = 0;
        vid.play().catch(() => {});
      });
      bar.addEventListener('click', e => {
        e.stopPropagation();
        ensureVideoLoaded(vid);
        if (!vid.duration) return;
        const rect = bar.getBoundingClientRect();
        const ratio = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
        vid.currentTime = ratio * vid.duration;
      });
    });
  }

  function handleSlideVideos(currentSlide) {
    document.querySelectorAll('video.slide-video').forEach(v => {
      if (!currentSlide.contains(v)) {
        v.pause();
      }
    });
    currentSlide.querySelectorAll('video.slide-video').forEach(v => {
      ensureVideoLoaded(v);
      v.muted = true;
      v.currentTime = 0;
      v.play().catch(() => {});
    });
    // Pré-carrega vídeo do próximo slide para transição instantânea
    const nextSlide = currentSlide.nextElementSibling;
    if (nextSlide) {
      nextSlide.querySelectorAll('video.slide-video').forEach(ensureVideoLoaded);
    }
  }

  // 2. Renderização KaTeX offline em slides e notebooks
  function renderMath(root) {
    if (typeof renderMathInElement === 'function') {
      renderMathInElement(root, {
        delimiters: [
          { left: '$$', right: '$$', display: true },
          { left: '$', right: '$', display: false },
          { left: '\\[', right: '\\]', display: true },
          { left: '\\(', right: '\\)', display: false },
        ],
        throwOnError: false,
      });
    }
  }

  // 3. Buscador vetorial interativo em JS (validado contra src/vetores.py)
  const NB_DATA = window.__NB_DATA__;
  function tokenizarPt(texto) {
    return (texto.normalize('NFC').toLowerCase().match(/[\p{L}\p{N}]+/gu) || []);
  }
  function buscarLocalIudison(consulta) {
    const data = NB_DATA.interactive.buscador_iudison;
    const vocab = data.vocab;
    const idxMap = new Map(vocab.map((t, i) => [t, i]));
    const q = new Array(vocab.length).fill(0);
    const ativos = [];
    for (const tok of tokenizarPt(consulta)) {
      if (idxMap.has(tok)) q[idxMap.get(tok)] += 1;
    }
    let normQ = 0;
    for (let i = 0; i < q.length; i++) {
      if (q[i] > 0) ativos.push(vocab[i] + ' (' + q[i] + ')');
      normQ += q[i] * q[i];
    }
    normQ = Math.sqrt(normQ);
    const n = data.docs.length;
    const res = [];
    for (let j = 0; j < n; j++) {
      let dot = 0, normD = 0;
      for (let i = 0; i < vocab.length; i++) {
        const aij = data.A[i][j];
        dot += aij * q[i];
        normD += aij * aij;
      }
      normD = Math.sqrt(normD);
      const cos = (normQ > 0 && normD > 0) ? Math.min(1, Math.max(-1, dot / (normQ * normD))) : 0;
      const ang = Math.acos(cos) * 180 / Math.PI;
      res.push({ id: data.docs[j].id, texto: data.docs[j].texto, dot, cos, ang });
    }
    res.sort((a, b) => b.cos - a.cos);
    return { ativos, res };
  }

  function renderSlide15Search() {
    const inp = document.getElementById('slide15-query');
    const out = document.getElementById('slide15-results');
    if (!inp || !out) return;
    const { ativos, res } = buscarLocalIudison(inp.value);
    const positivos = res.filter(r => r.cos > 0).slice(0, 3);
    if (positivos.length === 0) {
      out.innerHTML = '<div class="res-row"><span>—</span><span>Nenhum documento compartilha termos com a consulta (vetor nulo).</span><span class="res-score">0,000</span></div>';
      return;
    }
    out.innerHTML = positivos.map((r, k) =>
      `<div class="res-row ${k === 0 ? 'top1' : ''}">` +
      `<strong>${r.id}</strong>` +
      `<span>${r.texto}</span>` +
      `<span class="res-score">${r.cos.toFixed(4).replace('.', ',')} (${r.ang.toFixed(0)}°)</span>` +
      `</div>`
    ).join('');
  }

  // 4. Renderização Markdown leve (preservando blocos matemáticos LaTeX intactos)
  function mdToHtml(src) {
    const mathSlots = [];
    let text = src.replace(/\$\$[\s\S]*?\$\$|\$[^$\n]+?\$/g, m => {
      mathSlots.push(m);
      return '@@MATH' + (mathSlots.length - 1) + '@@';
    });
    text = text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    const lines = text.split('\n');
    const out = [];
    let inUl = false, inOl = false;
    function closeLists() {
      if (inUl) { out.push('</ul>'); inUl = false; }
      if (inOl) { out.push('</ol>'); inOl = false; }
    }
    function inlineFmt(s) {
      return s
        .replace(/`([^`]+)`/g, '<code>$1</code>')
        .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
        .replace(/\*([^*]+)\*/g, '<em>$1</em>');
    }
    for (const raw of lines) {
      const ln = raw.trim();
      if (!ln) { closeLists(); continue; }
      if (ln === '---') { closeLists(); out.push('<hr>'); continue; }
      const hm = ln.match(/^(#{1,3})\s+(.*)$/);
      if (hm) {
        closeLists();
        const lvl = hm[1].length;
        out.push(`<h${lvl}>${inlineFmt(hm[2])}</h${lvl}>`);
        continue;
      }
      if (ln.startsWith('&gt; ')) {
        closeLists();
        out.push(`<blockquote>${inlineFmt(ln.slice(5))}</blockquote>`);
        continue;
      }
      const ulm = ln.match(/^[-*]\s+(.*)$/);
      if (ulm) {
        if (inOl) { out.push('</ol>'); inOl = false; }
        if (!inUl) { out.push('<ul>'); inUl = true; }
        out.push(`<li>${inlineFmt(ulm[1])}</li>`);
        continue;
      }
      const olm = ln.match(/^\d+\.\s+(.*)$/);
      if (olm) {
        if (inUl) { out.push('</ul>'); inUl = false; }
        if (!inOl) { out.push('<ol>'); inOl = true; }
        out.push(`<li>${inlineFmt(olm[1])}</li>`);
        continue;
      }
      closeLists();
      out.push(`<p>${inlineFmt(ln)}</p>`);
    }
    closeLists();
    let res = out.join('\n');
    res = res.replace(/@@MATH(\d+)@@/g, (_, i) => mathSlots[Number(i)]);
    return res;
  }

  // 5. Painel integrado de notebooks (com retorno imediato ao slide de origem!)
  const overlay = document.getElementById('nb-overlay');
  const nbBody = document.getElementById('nb-body');
  const nbBackBtn = document.getElementById('nb-back-btn');
  const nbDlBtn = document.getElementById('nb-dl-btn');
  let activeNbKey = 'nb1';
  let originSlideIndices = { h: 0, v: 0 };

  function buildInteractivePanel(key) {
    if (key === 'nb1') {
      return `
      <div class="nb-interactive-box">
        <h3>Exploração Interativa Local — Fundamentos Vetoriais (validada contra Python)</h3>
        <div class="widget-grid">
          <div class="widget-card">
            <h4>1. Buscador BoW + Cosseno</h4>
            <div class="search-row">
              <input id="nb1-q" type="text" value="vetores matrizes cosseno">
              <button type="button" id="nb1-run" class="btn-primary">Calcular</button>
            </div>
            <div id="nb1-out" class="mini-results"></div>
          </div>
          <div class="widget-card">
            <h4>2. Viés de escala: produto escalar vs. cosseno</h4>
            <p style="font-size:15px;margin:0 0 6px 0;">Multiplique o documento $\\mathbf{d}_1=(2,0,3)^T$ por um fator $\\alpha$ e observe $\\mathbf{q}=(1,0,1)^T$:</p>
            <div class="slider-row">
              <span>$\\alpha =$ <strong id="alpha-val">1,0</strong></span>
              <input id="alpha-slider" type="range" min="1" max="5" step="0.5" value="1">
            </div>
            <div id="alpha-out" style="font-family:var(--font-mono);font-size:14.5px;line-height:1.5;"></div>
          </div>
        </div>
      </div>`;
    }
    const cases = NB_DATA.interactive.rag_pedro.cases;
    const opts = cases.map((c, i) => `<option value="${i}">${c.label}</option>`).join('');
    return `
    <div class="nb-interactive-box">
      <h3>Exploração Interativa Local — SVD em Fotografia Real &amp; Limiar do RAG</h3>
      <p style="font-size:14.5px;color:var(--slate);margin:0 0 10px 0;">
        <em>Nota de transparência:</em> os vetores e similaridades abaixo são resultados reais previamente executados em Python (não fabricam novas saídas de LLM).
      </p>
      <div class="widget-grid">
        <div class="widget-card">
          <h4>1. Reconstrução SVD da fotografia real</h4>
          <div class="svd-btns" id="svd-k-btns"></div>
          <div style="display:flex;gap:14px;align-items:center;">
            <img id="svd-img-preview" style="width:210px;border-radius:3px;border:1px solid var(--line);" alt="Reconstrução SVD">
            <div id="svd-stats" style="font-size:15px;line-height:1.55;"></div>
          </div>
        </div>
        <div class="widget-card">
          <h4>2. Controle de evidência no RAG (48 trechos reais)</h4>
          <select id="rag-case-sel" style="width:100%;font-family:var(--font-main);font-size:15px;padding:5px 8px;margin-bottom:6px;">${opts}</select>
          <div class="slider-row">
            <span>Limiar $\\tau =$ <strong id="tau-val">0,45</strong></span>
            <input id="tau-slider" type="range" min="0.25" max="0.70" step="0.05" value="0.45">
          </div>
          <div id="rag-status-line" style="font-size:14.5px;font-weight:700;"></div>
          <div id="rag-bars" class="rag-bars"></div>
          <div id="rag-top1" style="font-size:13.5px;color:var(--slate);margin-top:6px;"></div>
        </div>
      </div>
    </div>`;
  }

  function wireNotebookWidgets(key) {
    if (key === 'nb1') {
      const inp = document.getElementById('nb1-q');
      const btn = document.getElementById('nb1-run');
      const out = document.getElementById('nb1-out');
      const runSearch = () => {
        const { res } = buscarLocalIudison(inp.value);
        const pos = res.filter(r => r.cos > 0).slice(0, 4);
        out.innerHTML = pos.length
          ? pos.map((r, k) => `<div class="res-row ${k===0?'top1':''}"><strong>${r.id}</strong><span style="font-size:14px">${r.texto}</span><span class="res-score">${r.cos.toFixed(4).replace('.',',')}</span></div>`).join('')
          : '<div class="res-row"><span>—</span><span>Sem termos em comum.</span><span class="res-score">0,0000</span></div>';
      };
      btn.addEventListener('click', runSearch);
      inp.addEventListener('keydown', e => { if (e.key === 'Enter') runSearch(); });
      runSearch();

      const sl = document.getElementById('alpha-slider');
      const av = document.getElementById('alpha-val');
      const ao = document.getElementById('alpha-out');
      const updAlpha = () => {
        const a = parseFloat(sl.value);
        av.textContent = a.toFixed(1).replace('.', ',');
        const dot = (5 * a).toFixed(1).replace('.', ',');
        const normD = (Math.sqrt(13) * a).toFixed(3).replace('.', ',');
        ao.innerHTML = `q^T (α·d1) = <strong>${dot}</strong>  |  ||α·d1||_2 = ${normD}<br>cos(q, α·d1) = <strong style="color:var(--green)">0,9806</strong> (θ = 11,3° — invariante!)`;
      };
      sl.addEventListener('input', updAlpha);
      updAlpha();
    } else {
      const svdList = NB_DATA.interactive.svd_flower;
      const btnsDiv = document.getElementById('svd-k-btns');
      const imgEl = document.getElementById('svd-img-preview');
      const stEl = document.getElementById('svd-stats');
      function selectSvd(idx) {
        const item = svdList[idx];
        imgEl.src = item.src;
        stEl.innerHTML = `<strong>${item.k}</strong><br>Parâmetros: <strong>${item.params}</strong> (${item.pct})<br>Erro Frobenius: <strong>${item.erro}</strong><br>Energia espectral: <strong>${item.energia}</strong>`;
        btnsDiv.querySelectorAll('.svd-kbtn').forEach((b, j) => b.classList.toggle('active', j === idx));
      }
      btnsDiv.innerHTML = svdList.map((it, i) => `<button type="button" class="svd-kbtn" data-i="${i}">${it.k}</button>`).join('');
      btnsDiv.querySelectorAll('.svd-kbtn').forEach(b => b.addEventListener('click', () => selectSvd(Number(b.dataset.i))));
      selectSvd(2); // k=20 em destaque inicial

      const sel = document.getElementById('rag-case-sel');
      const tauSl = document.getElementById('tau-slider');
      const tauVal = document.getElementById('tau-val');
      const stLine = document.getElementById('rag-status-line');
      const barsDiv = document.getElementById('rag-bars');
      const top1Div = document.getElementById('rag-top1');
      const cases = NB_DATA.interactive.rag_pedro.cases;

      function updRag() {
        const c = cases[Number(sel.value)];
        const tau = parseFloat(tauSl.value);
        tauVal.textContent = tau.toFixed(2).replace('.', ',');
        const ok = c.max_sim >= tau;
        stLine.style.color = ok ? 'var(--green)' : 'var(--ocre)';
        stLine.textContent = ok
          ? `ACEITA — máxima similaridade ${c.max_sim.toFixed(4).replace('.', ',')} ≥ ${tau.toFixed(2).replace('.', ',')} (gerador LLM inativo offline)`
          : `RECUSADA — máxima similaridade ${c.max_sim.toFixed(4).replace('.', ',')} < ${tau.toFixed(2).replace('.', ',')} (evidência insuficiente)`;
        const top3Idx = c.escores
          .map((v, i) => [v, i])
          .sort((a, b) => b[0] - a[0])
          .slice(0, 3)
          .map(p => p[1]);
        const topSet = new Set(top3Idx);
        const maxScale = 0.80;
        const barsHtml = c.escores.map((v, i) => {
          const h = Math.max(2, Math.min(100, (Math.max(0, v) / maxScale) * 100));
          const cls = topSet.has(i) ? (ok ? 'rag-bar hi-ok' : 'rag-bar hi-no') : 'rag-bar';
          return `<div class="${cls}" style="height:${h.toFixed(1)}%" title="Trecho ${i+1}: ${v.toFixed(3)}"></div>`;
        }).join('');
        const tauPct = Math.min(98, Math.max(2, (tau / maxScale) * 100));
        barsDiv.innerHTML = barsHtml + `<div class="rag-tau-line" style="bottom:${tauPct.toFixed(1)}%"></div>`;
        const t1 = c.top3[0];
        top1Div.innerHTML = `<strong>Fonte principal:</strong> ${t1.titulo} — <em>${t1.secao}</em> (${t1.similaridade.toFixed(4).replace('.', ',')}).`;
      }
      sel.addEventListener('change', updRag);
      tauSl.addEventListener('input', updRag);
      updRag();
    }
  }

  function renderNotebook(key) {
    activeNbKey = key;
    document.querySelectorAll('.nb-tab').forEach(t => t.classList.toggle('active', t.dataset.nb === key));
    const nb = NB_DATA[key];
    let htmlParts = [buildInteractivePanel(key)];
    let codeCount = 0;
    for (const cell of nb.cells) {
      if (cell.type === 'markdown') {
        htmlParts.push(`<div class="nb-cell-md">${mdToHtml(cell.source)}</div>`);
      } else {
        codeCount += 1;
        const escSrc = cell.source.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
        const outHtml = cell.stdout
          ? `<pre class="nb-stdout">${cell.stdout.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')}</pre>`
          : '';
        const imgsHtml = (cell.images && cell.images.length)
          ? `<div class="nb-figs">${cell.images.map(u => `<img src="${u}" alt="Saída gráfica executada em Python">`).join('')}</div>`
          : '';
        htmlParts.push(
          `<div class="nb-cell-code">` +
          `<div class="nb-code-hdr"><span>In [${codeCount}] — Python</span><span>Saída previamente executada em Python</span></div>` +
          `<pre class="nb-src">${escSrc}</pre>${outHtml}${imgsHtml}</div>`
        );
      }
    }
    nbBody.innerHTML = htmlParts.join('\n');
    nbBody.scrollTop = 0;
    renderMath(nbBody);
    wireNotebookWidgets(key);
  }

  function openNotebook(key) {
    originSlideIndices = Reveal.getIndices();
    const slideNum = originSlideIndices.h + 1;
    nbBackBtn.textContent = `← Voltar ao slide ${slideNum}`;
    // Pausa vídeos enquanto consulta o notebook
    document.querySelectorAll('video.slide-video').forEach(v => v.pause());
    renderNotebook(key);
    overlay.classList.add('open');
    Reveal.configure({ keyboard: false });
  }

  function closeNotebook() {
    overlay.classList.remove('open');
    Reveal.configure({ keyboard: true });
    Reveal.slide(originSlideIndices.h, originSlideIndices.v);
  }

  function downloadNotebook(key) {
    const nb = NB_DATA[key];
    const bin = atob(nb.raw_b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    const blob = new Blob([bytes], { type: 'application/x-ipynb+json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = nb.filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  }

  // 6. Inicialização geral
  window.addEventListener('DOMContentLoaded', () => {
    renderMath(document.querySelector('.reveal'));
    setupVideoControls();

    Reveal.initialize({
      width: 1280,
      height: 720,
      margin: 0.03,
      minScale: 0.2,
      maxScale: 2.0,
      center: false,
      hash: true,
      controls: true,
      progress: true,
      slideNumber: 'c / t',
      transition: 'fade',
      transitionSpeed: 'fast',
      navigationMode: 'linear',
    }).then(() => {
      handleSlideVideos(Reveal.getCurrentSlide());
      const openParam = new URLSearchParams(window.location.search).get('open');
      if (openParam === 'nb1' || openParam === 'nb2') {
        openNotebook(openParam);
      }
    });

    Reveal.on('slidechanged', ev => {
      handleSlideVideos(ev.currentSlide);
    });

    // Busca interativa no Slide 15
    const s15Run = document.getElementById('slide15-run');
    const s15Inp = document.getElementById('slide15-query');
    if (s15Run && s15Inp) {
      s15Run.addEventListener('click', renderSlide15Search);
      s15Inp.addEventListener('keydown', e => {
        e.stopPropagation();
        if (e.key === 'Enter') renderSlide15Search();
      });
      renderSlide15Search();
    }

    // Botões de notebook em slides e barra superior
    document.querySelectorAll('[data-open-nb]').forEach(btn => {
      btn.addEventListener('click', () => openNotebook(btn.dataset.openNb));
    });
    document.querySelectorAll('[data-download-nb]').forEach(btn => {
      btn.addEventListener('click', () => downloadNotebook(btn.dataset.downloadNb));
    });
    document.querySelectorAll('.nb-tab').forEach(tab => {
      tab.addEventListener('click', () => renderNotebook(tab.dataset.nb));
    });
    nbBackBtn.addEventListener('click', closeNotebook);
    nbDlBtn.addEventListener('click', () => downloadNotebook(activeNbKey));
    overlay.addEventListener('click', e => { if (e.target === overlay) closeNotebook(); });

    // Botão tela cheia
    const fsBtn = document.getElementById('btn-fullscreen');
    if (fsBtn) {
      fsBtn.addEventListener('click', () => {
        if (!document.fullscreenElement) {
          document.documentElement.requestFullscreen().catch(() => {});
        } else {
          document.exitFullscreen().catch(() => {});
        }
      });
    }

    // Atalhos: Esc fecha notebook; N abre notebook do apresentador atual
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && overlay.classList.contains('open')) {
        e.preventDefault();
        closeNotebook();
      } else if ((e.key === 'n' || e.key === 'N') && !overlay.classList.contains('open') && document.activeElement.tagName !== 'INPUT') {
        const cur = Reveal.getCurrentSlide();
        const key = (cur && cur.dataset.speaker === 'pedro') ? 'nb2' : 'nb1';
        openNotebook(key);
      }
    });
  });
})();
"""

    # Serializar payloads JSON com escape seguro de </script>
    videos_json = json.dumps(videos_b64).replace("</", "<\\/")
    nb_json = json.dumps(nb_data, ensure_ascii=False).replace("</", "<\\/")

    full_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Recuperação da Informação — Da Álgebra Linear à Inteligência Artificial Generativa</title>
  <style>
{cm_fonts_css}
{reveal_css}
{katex_css}
{custom_css}
  </style>
</head>
<body>
  <div class="top-toolbar" aria-label="Controles da apresentação">
    <button type="button" class="tb-btn" data-open-nb="nb1" title="Abrir Notebook do Iudison (atalho N)">Notebook · Iudison</button>
    <button type="button" class="tb-btn" data-open-nb="nb2" title="Abrir Notebook do Pedro (atalho N)">Notebook · Pedro</button>
    <button type="button" class="tb-btn" id="btn-fullscreen" title="Alternar tela cheia (F)">Tela cheia</button>
  </div>

  <div class="reveal">
    <div class="slides">
{slides_html}
    </div>
  </div>

  <div id="nb-overlay" class="nb-overlay" role="dialog" aria-modal="true" aria-label="Painel integrado de notebooks">
    <div class="nb-modal">
      <div class="nb-topbar">
        <div class="nb-tabs">
          <button type="button" class="nb-tab active" data-nb="nb1">01 · Fundamentos (Iudison)</button>
          <button type="button" class="nb-tab" data-nb="nb2">02 · Aplicações e RAG (Pedro)</button>
        </div>
        <div class="nb-top-actions">
          <button type="button" id="nb-dl-btn" class="nb-dl-btn">Baixar .ipynb original</button>
          <button type="button" id="nb-back-btn" class="nb-back-btn">← Voltar ao slide</button>
        </div>
      </div>
      <div id="nb-body" class="nb-body"></div>
    </div>
  </div>

  <script>
{reveal_js}
  </script>
  <script>
{katex_js}
  </script>
  <script>
{katex_auto_js}
  </script>
  <script>
window.__VIDEOS_B64__ = {videos_json};
window.__NB_DATA__ = {nb_json};
  </script>
  <script>
{app_js}
  </script>
</body>
</html>
"""

    OUT_HTML.write_text(full_html, encoding="utf-8")
    mb = OUT_HTML.stat().st_size / (1024 * 1024)
    print(f"[OK] Gerado entregável único autossuficiente: {OUT_HTML} ({mb:.2f} MB)")

    # Verificação de zero dependências externas http/https em src= ou href=
    ext_refs = re.findall(r'(?:src|href)=["\']https?://[^"\']+["\']', full_html)
    assert not ext_refs, f"Referências externas encontradas no HTML: {ext_refs[:5]}"
    print("[OK] Zero dependências externas (CDNs/URLs) em src/href!")


if __name__ == "__main__":
    main()
