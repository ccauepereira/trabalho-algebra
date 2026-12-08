# Referências Visuais Acadêmicas e Direção Artística

Este documento consolida referências verificáveis de **apresentações acadêmicas de alto nível**, **guias editoriais científicos** e **sistemas de comunicação matemática**, traduzindo seus princípios em uma **direção artística autoral** para a apresentação do IFCE — sem copiar a identidade visual de nenhuma instituição externa.

---

## 1. Referências de Universidades e Apresentações Acadêmicas

### 1.1. ETH Zürich — Sistema de Design Corporativo e Apresentações
- **Links de referência:**
  - Portal de Corporate Design: <https://ethz.ch/staffnet/en/service/communication/corporate-design.html>
  - Diretrizes de cor e tipografia: <https://ethz.ch/staffnet/en/service/communication/corporate-design/colours.html>
- **Por que merece destaque:** Representa o padrão suíço de clareza editorial em engenharia e computação. Aplica grade rigorosa, amplo espaço em branco, tipografia limpa com uso predominantemente regular (negrito reservado apenas a destaque semântico) e a **"regra de ouro" cromática**: combinar no máximo duas cores estruturais por peça, evitando poluição arco-íris.
- **O que inspira nosso projeto:** Fundos claros com respiro generoso, disciplina de grade, máximo de 2 cores estruturais + 1 cor funcional semântica, proibição absoluta de gradientes decorativos ou elementos ornamentais vazios.

### 1.2. EPFL (École Polytechnique Fédérale de Lausanne) — Identidade e Slides Científicos
- **Links de referência:**
  - Identidade visual e apresentações: <https://www.epfl.ch/about/overview/visual-identity/>
  - Modelos LaTeX Beamer da comunidade no Overleaf: <https://www.overleaf.com/gallery/tagged/epfl>
- **Por que merece destaque:** Combina rigor tipográfico suíço com fotografias grandes, limpas e não poluídas, mantendo cabeçalhos mínimos para que o conteúdo científico e os gráficos dominem o quadro 16:9.
- **O que inspira nosso projeto:** Abolir cabeçalhos pesados e molduras desnecessárias; dar protagonismo total a uma imagem grande ou a uma figura científica central por slide.

### 1.3. TU Delft — Identidade Editorial e Modelos LaTeX
- **Links de referência:**
  - Corporate Design / Huisstijl: <https://www.tudelft.nl/en/corporate-design>
  - Modelos Beamer no Overleaf: <https://www.overleaf.com/gallery/tagged/tu-delft>
- **Por que merece destaque:** Mostra como uma escola técnica europeia equilibra sobriedade estrutural com contraste nítido entre uma cor fria institucional (azul técnico) e acentos quentes pontuais para guiar o olhar sem perder seriedade acadêmica.
- **O que inspira nosso projeto:** O diálogo funcional entre **Azul Prússia** (estrutura matemática/documentos) e **Ocre/Terracota** (consulta $q$, transformação ativa, destaque principal).

### 1.4. Universidades de Oxford e Cambridge — Defesas de Tese (*Viva*) e Tipografia Editorial
- **Links de referência:**
  - University of Oxford Brand Guidelines: <https://communications.admin.ox.ac.uk/communications-resources/visual-identity>
  - University of Cambridge Brand Resources: <https://www.cam.ac.uk/brand-resources>
  - Tema LaTeX Beamer *Metropolis* (referência em defesas minimalistas europeias): <https://github.com/matze/mtheme>
- **Por que merece destaque:** Combinam tradição editorial humanista (títulos serifados com autoridade de livro-texto ou tese impressa) com corpo sem serifa limpo e legível em auditório, além do princípio de *viva*: o slide nunca é um roteiro cheio de tópicos, mas a âncora visual de uma fala articulada, com revelação progressiva (`\pause` / overlays) e apêndice estruturado para arguição.
- **O que inspira nosso projeto:** Contraste tipográfico **serifa editorial nos títulos + sans-serif limpa nos rótulos + tipografia matemática tradicional em LaTeX**, progressão limpa e reserva de gráficos detalhados para apêndice de arguição.

### 1.5. Stanford CS276 & MIT 18.06 / 18.065 — Didática de Recuperação da Informação e Álgebra Linear
- **Links de referência:**
  - Stanford CS276 (*Information Retrieval and Web Search*, Manning & Nayak): <https://web.stanford.edu/class/cs276/>
  - Livro-texto aberto *Introduction to Information Retrieval*: <https://nlp.stanford.edu/IR-book/>
  - MIT OpenCourseWare 18.06 (*Linear Algebra*, Gilbert Strang): <https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/>
  - MIT OpenCourseWare 18.065 (*Matrix Methods in Data Analysis, Signal Processing, and Machine Learning*): <https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/>
- **Por que merecem destaque:** São o padrão-ouro pedagógico exatamente na interseção do nosso trabalho. Stanford CS276 constrói exemplos numéricos pequenos e rastreáveis antes de generalizar para coleções reais; Gilbert Strang ensina matrizes e SVD por **visão geométrica e decomposição em blocos/postos**, não por manipulação cega de índices.
- **O que inspira nosso projeto:** Nunca apresentar uma fórmula ou sigla antes do problema concreto; usar sempre os mesmos exemplos pequenos verificáveis à mão (P1/P3/P4/P5) para construir a intuição antes dos experimentos em escala (P8/P9).

### 1.6. Abordagem *Assertion–Evidence* (Penn State / Michael Alley)
- **Link de referência:** <https://www.assertion-evidence.com/>
- **Por que merece destaque:** Baseada em evidência cognitiva para apresentações de engenharia e ciência: substitui títulos vagos (*"Resultados"*) e listas de marcadores por **títulos declarativos curtos** (a tese do slide) acompanhados de **evidência visual dominante** (gráfico, diagrama, fotografia ou equação estruturada).
- **O que inspira nosso projeto:** Todo slide do storyboard nasce com uma **mensagem principal clara** sustentada por um recurso visual protagonista de grande formato.

---

## 2. Referências de Ilustração Científica, Editorial e Visualização

### 2.1. *Nature Portfolio* e *Science* (AAAS) — Padrão de Figuras Científicas
- **Links de referência:**
  - Nature Guide to Preparing Final Artwork (PDF oficial): <https://www.nature.com/documents/NRJs-guide-to-preparing-final-artwork.pdf>
  - AAAS / Science Guidelines for Preparing Figures: <https://www.science.org/content/page/instructions-preparing-initial-manuscript>
- **Por que merecem destaque:** Estabelecem padrões rigorosos de eliminação de ruído visual (*chart junk*), hierarquia tipográfica, exportação vetorial (PDF/SVG/EPS), paletas seguras para daltonismo (evitando vermelho-verde puro como única codificação) e rotulagem consistente de painéis.
- **O que inspira nosso projeto:** A reconstrução das figuras P3–P9 em Python/Matplotlib e TikZ seguirá rigorosamente esses padrões: sem molduras pesadas, sem ASCII bruto, eixos discretos, números diretos e legibilidade testada para projeção.

### 2.2. *Scientific American* — Jen Christiansen (*Building Science Graphics*)
- **Link de referência:** <https://www.buildingsciencegraphics.com/>
- **Por que merece destaque:** Diferencia com precisão **gráficos de dados** (mensuração empírica) de **diagramas explicativos ilustrados** (como um mecanismo funciona), propondo uma hierarquia visual deliberada: ponto de entrada → foco principal → detalhes de suporte, respeitando a complexidade científica sem infantilizá-la.
- **O que inspira nosso projeto:** Separar estritamente o papel das ilustrações conceituais (ImageGen/Gemini, que criam contexto humano e intuição) do papel dos diagramas determinísticos (TikZ/LaTeX) e dos gráficos empíricos (Python/Matplotlib).

### 2.3. *Quanta Magazine* — Direção de Arte para Matemática e Ciência da Computação
- **Links de referência:**
  - Portal de Ciência da Computação e Matemática: <https://www.quantamagazine.org/computer-science/>
  - Exemplo de narrativa visual para multiplicação de matrizes (*AI Reveals New Possibilities in Matrix Multiplication*, il. Mahmet Emin Güzel): <https://www.quantamagazine.org/ai-reveals-new-possibilities-in-matrix-multiplication-20221123/>
  - Exemplo de narrativa visual para sistemas lineares (*New Algorithm Breaks Speed Limit for Solving Linear Equations*, il. Myriam Wares; gráficos de Samuel Velasco): <https://www.quantamagazine.org/new-algorithm-breaks-speed-limit-for-solving-linear-equations-20210308/>
- **Por que merece destaque:** Prova que Matemática abstrata e Computação podem ser ilustradas com sofisticação artística, metáforas táteis e humanas, papel claro/texturas suaves e composição editorial — **sem jamais recorrer a clichês de IA (robôs, cérebros neon ou circuitos cibernéticos)**.
- **O que inspira nosso projeto:** É a principal inspiração estilística para os prompts de geração de imagens (ImageGen/Gemini) e clipes conceituais (Google Flow).

### 2.4. *Distill.pub* e *3Blue1Brown / Manim* — Pedagogia Visual Matemática
- **Links de referência:**
  - Arquivo *Distill*: <https://distill.pub/>
  - *Essence of Linear Algebra* (Grant Sanderson): <https://www.3blue1brown.com/topics/linear-algebra>
  - Manim Community: <https://www.manim.community/>
- **Por que merecem destaque:** Demonstram que transformações lineares, produto escalar, autovetores e SVD tornam-se intuitivos quando o espectador vê o espaço deformar-se continuamente em movimento preciso controlado por código.
- **O que inspira nosso projeto:** Define a fronteira clara entre o que vai para **Google Flow** (metáforas narrativas humanas/arquivísticas) e o que vai para **Manim** (geometria exata controlada pelas mesmas equações de `src/`).

---

## 3. Direção Artística Autoral da Nossa Apresentação

> **Identidade proposta:** *"Atlas Científico Editorial — Defesa Europeia Contemporânea"*  
> Elegante, clara, humana, matematicamente rigorosa e totalmente original (sem copiar brasões, barras ou marcas de outras universidades).

### 3.1. Paleta Cromática Unificada (Acessível e Consistente)
| Papel | Nome Editorial | Hex | Uso semântico estrito |
|---|---|---|---|
| Fundo de ilustrações / papel | **Marfim Editorial** | `#FAF8F4` | Fundo predominante das ilustrações conceituais e integração orgânica com slides claros |
| Fundo de gráficos vetoriais | **Branco Papel** | `#FFFFFF` | Gráficos científicos Python/Matplotlib e diagramas TikZ |
| Tinta principal | **Grafite Profundo** | `#1E242B` | Tipografia principal, traços de nanquim, eixos |
| Cor primária estrutural | **Azul Prússia Acadêmico** | `#1B3A5C` | Documentos, matrizes, vetores de coleção, estrutura institucional |
| Cor funcional de destaque | **Ocre Terracota** | `#C2591A` | Consulta $q$, transformação TF-IDF, nó dominante PageRank (`P3`), truncamento $k$ na SVD |
| Cor semântica terciária | **Verde Sálvia Profundo** | `#2D6A4F` | Embeddings neurais, evidência validada acima do limiar no RAG, ganhos experimentais P9 |
| Neutros auxiliares | **Cinza Ardósia / Areia** | `#64707D` / `#EAE6DF` | Grades sutis, anotações secundárias, planos de fundo de apoio |

### 3.2. Linguagem Visual por Camada de Recurso
1. **Ilustrações geradas (ImageGen / Gemini):** Estética editorial contemporânea (referência *Quanta Magazine* / *Scientific American*): traço de nanquim arquitetônico fino combinado a guache fosco minimalista e textura sutil de papel algodão marfim, iluminação natural diurna difusa, enquadramentos limpos com **zona de respiro explícita** para posterior composição tipográfica em LaTeX. **Zero texto ou fórmulas dentro da arte.**
2. **Fotografias reais (Pesquisar / CC0 / PD):** Grandes, nítidas, luz natural ou enquadramento documental limpo, com atribuição verificável. Nunca espremidas em grades 3×2.
3. **Gráficos e matrizes (Python / Reconstruir):** Sem caixa superior/direita desnecessária (*despine*), fontes legíveis em projetor, notação LaTeX verdadeira ($\mathbb{R}^{384}$, $\hat{D}^T\hat{\mathbf{q}}$, $\|B - B_k\|_F$), zero `snake_case`, zero colisão de rótulos.
4. **Diagramas e fórmulas (LaTeX / TikZ):** Precisão determinística total, alinhamento rigoroso, uso intencional da cor funcional (azul = documentos, ocre = consulta/operador, verde = espaço semântico/evidência).
5. **Clipes ilustrativos (Google Flow):** Estética cinematográfica editorial clara, movimentos lentos de câmera (*dolly* suave ou *top-down* controlado), paleta coerente com marfim/azul/ocre, duração curta (5–7 s), sem jamais tentar renderizar matemática exata.
6. **Animações matemáticas (Manim):** Fundo claro editorial (`#FAF8F4` ou `#FFFFFF`), precisão algébrica fiel aos scripts em `src/`, reservadas aos 7 conceitos onde o movimento contínuo multiplica a compreensão geométrica.

### 3.3. Lista Absoluta de Elementos Proibidos
- Neon, brilhos ciano/magenta, efeitos *glow* ou fundos pretos cyberpunk;
- Robôs, androides, mãos mecânicas, cabeças futuristas ou "cérebros luminosos";
- Circuitos eletrônicos decorativos, códigos binários flutuando no ar (`010101`), hologramas sci-fi;
- Triângulos ou polígonos abstratos puramente decorativos sem significado matemático;
- Estética genérica de banco de imagens corporativo ou templates de startup;
- Títulos, nomes de apresentadores, rodapés ou equações embutidos dentro de imagens geradas por IA.
