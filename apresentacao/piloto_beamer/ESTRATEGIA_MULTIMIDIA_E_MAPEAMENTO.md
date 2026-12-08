# Estratégia Multimídia, Mapeamento Slides $\leftrightarrow$ Notebooks e Instruções de Execução

Este documento acompanha a **Primeira Prova Visual (5 Slides-Piloto)** em `apresentacao/piloto_beamer/piloto_5_slides.pdf` e define a arquitetura segura de apresentação offline, os espaços reservados para as animações Manim (`MAN-01`–`MAN-07`) e o mapeamento integral dos 20 slides para os dois notebooks definitivos.

---

## 1. Estratégia Multimídia Confiável e Testada (Sem Supor Vídeo Embutido no PDF)

Vídeos embutidos via `media9` (Flash descontinuado) ou anotações `RichMedia` falham silenciosamente em boa parte dos leitores PDF (Evince, navegadores, Preview do macOS, Adobe Reader moderno). Por isso, adotamos uma **estratégia em 4 camadas**, testada neste ambiente Linux (`evince` + `vlc` + `pdflatex`):

1. **Camada 1 — PDF Estático Universal (`piloto_5_slides.pdf`):**
   - Cada slide funciona 100% de forma autônoma e impecável mesmo sem reproduzir nenhum vídeo (ex.: Slide 4 tem `GEN-04` em tamanho protagonista; Slide 11 tem `REC-04b` vetorial; Slide 15 tem as 5 reconstruções reais da fotografia `flower.jpg`).
2. **Camada 2 — Vídeos MP4 Locais Otimizados (H.264 Main, `yuv420p`, sem áudio):**
   - `apresentacao/assets/videos/otimizados/FLOW-01_apresentacao.mp4` (Slide 2)
   - `apresentacao/assets/videos/otimizados/FLOW-02_apresentacao.mp4` (Slide 4 — link direto `\href{run:../assets/videos/otimizados/FLOW-02_apresentacao.mp4}` já inserido no piloto)
   - `apresentacao/assets/videos/otimizados/FLOW-03_apresentacao.mp4` (Slide 3)
   - `apresentacao/assets/videos/otimizados/FLOW-04_apresentacao.mp4` (Slide 16)
3. **Camada 3 — Reprodução Offline Controlada (Linux / Windows):**
   - **Opção A (clique direto no PDF em modo apresentação):** leitores como **Okular**, **pdfpc**, **Pympress** ou **Adobe Acrobat** abrem o link relativo `run:` diretamente ou em janela externa.
   - **Opção B (fallback 100% garantido em qualquer projetor — recomendada para o dia da defesa):** manter o **VLC** aberto em segundo plano (`Alt+Tab`) com a playlist local dos clipes na ordem da apresentação (ou rodar `vlc --fullscreen --play-and-exit apresentacao/assets/videos/otimizados/FLOW-02_apresentacao.mp4`), evitando qualquer surpresa de leitor PDF no computador do auditório.
4. **Camada 4 — Quadros Estáticos de Contingência (Plano B instantâneo):**
   - `apresentacao/assets/videos/quadros/FLOW-01_f4.png`
   - `apresentacao/assets/videos/quadros/FLOW-02_f4.png` *(quadro limpo com apenas 2 mãos)*
   - `apresentacao/assets/videos/quadros/FLOW-03_f4.png`
   - `apresentacao/assets/videos/quadros/FLOW-04_f5.png`

---

## 2. Contrato de Integração para as Animações Manim (`MAN-01`–`MAN-07`)

> **Isolamento de responsabilidades:** As animações matemáticas em Manim são produzidas exclusivamente pela outra instância do AGY no diretório `animacoes/` (não modificado nesta fase). Os slides Beamer reservam os espaços exatos abaixo para integração imediata quando os `.mp4` e quadros-chave forem entregues.

| ID Manim | Slide Alvo | Conceito Animado | Especificação Esperada de Entrega | Contingência Estática Já Pronta |
|---|---|---|---|---|
| `MAN-01` | Slide 6 | *Bag of Words* $\to$ vetor $\mathbf{d}_1=(2,0,3)^T$ | MP4 H.264 `yuv420p`, `1920×1080`, fundo `#FAF8F4`/`#F7F6F1`, sem áudio | `GEN-06.png` + bloco LaTeX P1 |
| `MAN-02` | Slide 8 | Produto escalar e viés de escala ($\mathbf{d}_1 \to 2\mathbf{d}_1$) | MP4 H.264 `yuv420p`, `1920×1080`, fundo claro | Diagrama TikZ `LAT-04` |
| `MAN-03` | Slide 9 | Normalização no círculo unitário e $\cos\theta$ | MP4 H.264 `yuv420p`, `1920×1080`, fundo claro | Diagrama TikZ `LAT-05` + Notebook 01 |
| `MAN-04` | **Slide 11 (piloto)** | Deformação diagonal $D=\operatorname{diag}(1{,}0;\;2{,}5)$ | MP4 H.264 `yuv420p`, `1920×1080`, fundo claro | `REC-04_tfidf_vetores_diagonal.pdf` + `REC-04b` |
| `MAN-05` | Slide 13 | Iteração de potência $\mathbf{r}^{(k+1)} = M\mathbf{r}^{(k)}$ | MP4 H.264 `yuv420p`, `1920×1080`, fundo claro | `REC-06_pagerank_unificado.pdf` |
| `MAN-06` | Slide 14 | Geometria da SVD ($V^T \to \Sigma \to U$) e projeção | MP4 H.264 `yuv420p`, `1920×1080`, fundo claro | `REC-07_svd_proporcional.pdf` + `REC-08` |
| `MAN-07` | Slide 17 | Núcleo linear do RAG ($\mathbf{s}=\hat{D}^T\hat{\mathbf{q}}$, $\tau=0{,}45$) | MP4 H.264 `yuv420p`, `1920×1080`, fundo claro | `REC-12_rag_limiar_1x2.pdf` + `LAT-09` |

---

## 3. Mapeamento Completo: 20 Slides $\leftrightarrow$ 2 Notebooks Definitivos

### Parte I — Iudison Marllow Lourenço Rodrigues (Slides 1–10 | ~10 min)
**Notebook correspondente:** [`notebooks/01_iudison_fundamentos.ipynb`](../../notebooks/01_iudison_fundamentos.ipynb)

| Slide | Título no Roteiro | Seção no Notebook 01 | Recurso Visual Principal | Piloto? |
|---:|---|---|---|---|
| **1** | Capa | Cabeçalho | `GEN-01_capa_tratada.png` | **Sim (Validado)** |
| 2 | O que é Recuperação da Informação? | Seção 1 | `GEN-02.png` (+ `FLOW-01` opcional) | — |
| 3 | Aplicações reais | Seção 3 | `GEN-03.png` (+ `FLOW-03` opcional) | — |
| **4** | O que é RAG? | Seção 2 | `GEN-04.png` (+ `FLOW-02` opcional) | **Sim (Validado)** |
| **5** | Áreas da Matemática envolvidas | Ponte conceitual (Seções 1–5) | `GEN-05.png` (corrigida) | **Sim (Validado)** |
| 6 | Representação vetorial e Bag of Words | Seções 4 e 5 | `GEN-06.png` (conceitual) + `MAN-01` | — |
| 7 | Matrizes termo-documento | Seção 6 `[DEMO 2 MIN]` | `REC-02_matriz_termo_documento.pdf` | — |
| 8 | Produto escalar | Seção 7 `[DEMO 2 MIN]` | Diagrama TikZ + `MAN-02` | — |
| 9 | Similaridade do cosseno | Seções 8 e 9 `[DEMO 2 MIN]` | Círculo unitário + `MAN-03` | — |
| 10 | Demonstração computacional | Seção 10 `[DEMO 2 MIN]` | Execução ao vivo de `buscar_demonstracao()` | — |

### Parte II — Pedro Victor Holanda Cajazeiras (Slides 11–20 | ~10 min)
**Notebook correspondente:** [`notebooks/02_pedro_aplicacoes.ipynb`](../../notebooks/02_pedro_aplicacoes.ipynb)

| Slide | Título no Roteiro | Seção no Notebook 02 | Recurso Visual Principal | Piloto? |
|---:|---|---|---|---|
| **11** | TF-IDF e transformações lineares | Seções 1–4 `[DEMO 2 MIN]` | `REC-04b` + `REC-04` (+ `MAN-04`) | **Sim (Validado)** |
| 12 | Matrizes de Gram | Seções 5–7 | `REC-05_gram_multiplicacao.pdf` + `p4/09` | — |
| 13 | Autovalores, autovetores e PageRank | Seções 8–9 `[DEMO 2 MIN]` | `REC-06_pagerank_unificado.pdf` (+ `MAN-05`) | — |
| 14 | Decomposição SVD | Seções 10 e 12 | `REC-07_svd_proporcional.pdf` + `REC-08` (+ `MAN-06`) | — |
| **15** | Aplicações computacionais da SVD | Seção 11 `[DEMO 2 MIN]` | `GEN-07.png` (conceitual) + `SVD_flower_*.png` (P6 reais) | **Sim (Validado)** |
| 16 | LSI, embeddings e busca semântica | Seções 13–15 | `REC-10_pca_embeddings.pdf`, `REC-11`, `GEN-08`, `FLOW-04` | — |
| 17 | Matemática por trás do RAG | Seção 16 | Diagrama arquitetural TikZ + `MAN-07` | — |
| 18 | Demonstração do RAG | Seção 16 `[DEMO 2 MIN]` | `REC-12_rag_limiar_1x2.pdf` + execução `demonstrar_rag()` | — |
| 19 | Resultados e conclusão | Seção 17 | `figuras/p9/01`, `REC-14`, `REC-15`, `REC-16` | — |
| 20 | Referências | Síntese e referências | Bibliografia em 2 colunas + link do repositório | — |

---

## 4. Instruções Reproduzíveis de Execução

### 4.1. Executar a suíte completa de testes
```bash
.venv/bin/python -m unittest discover -s tests -v
```

### 4.2. Executar os dois notebooks definitivos no JupyterLab
```bash
.venv/bin/jupyter lab notebooks/01_iudison_fundamentos.ipynb notebooks/02_pedro_aplicacoes.ipynb
```
*(Ambos os notebooks funcionam tanto a partir da raiz do repositório quanto de dentro da pasta `notebooks/`. Para demonstração ao vivo com sliders interativos, opcionalmente instale `pip install ipywidgets`.)*

### 4.3. Regenerar todas as figuras científicas reconstruídas (`REC-*`)
```bash
.venv/bin/python apresentacao/ferramentas/reconstruir_figuras.py
```

### 4.4. Recompilar os 5 slides-piloto em LaTeX Beamer e renderizar prévias PNG
```bash
cd apresentacao/piloto_beamer
pdflatex -interaction=nonstopmode piloto_5_slides.tex
pdflatex -interaction=nonstopmode piloto_5_slides.tex
pdftoppm -png -r 220 piloto_5_slides.pdf renderizados/slide
```
*(São necessárias duas passadas de `pdflatex` para resolver as posições absolutas `remember picture` do TikZ.)*
