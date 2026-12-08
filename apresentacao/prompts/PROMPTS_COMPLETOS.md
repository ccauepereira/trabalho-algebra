# Manual Consolidado de Prompts — ImageGen, Google Gemini e Google Flow

Este documento reúne o guia operacional e o índice completo de todos os prompts individuais da pré-produção visual. Cada prompt também existe como arquivo independente pronto para uso nas pastas `imagegen/`, `gemini/` e `google_flow/`.

---

## 1. Protocolo de Consistência Artística (Leia antes de gerar)

1. **Gere `GEN-01` (Capa) primeiro:** Teste o prompt de `GEN-01` no ChatGPT ImageGen e no Google Gemini. Escolha a variação que melhor atingir o equilíbrio **papel marfim claro (`#FAF8F4`) + nanquim arquitetônico fino + guache fosco + azul Prússia (`#1B3A5C`) + ocre terracota (`#C2591A`) + metade esquerda 100% limpa**.
2. **Trave o estilo com imagem de referência:** Ao gerar `GEN-02` a `GEN-08`, anexe a versão aprovada de `GEN-01` como referência de estilo (*"Match the exact warm ivory cotton-paper background `#FAF8F4`, fine ink linework, flat matte gouache washes, and Prussian blue / terracotta ochre palette of the attached reference illustration"*).
3. **Nunca gere slides prontos, texto ou fórmulas:** Se o gerador inserir letras distorcidas, números ou siglas (`RAG`, `SVD`, `BoW`), descarte a variação e gere novamente — toda tipografia e matemática será inserida deterministicamente em LaTeX.
4. **Organização dos arquivos produzidos:**
   - Salve candidatos gerados em `apresentacao/assets/gerar/<ID>_v1.png` (ou `.mp4` para Flow);
   - Somente após revisão visual de contraste, respiro e ausência de artefatos, copie o vencedor final para `apresentacao/assets/aprovados/<ID>.png` (ou `.mp4`).

---

## 2. Índice Geral de Prompts Individuais

### 2.1. Ilustrações Científicas e Conceituais (`D — GERAR`)

| ID | Slide | Prioridade | Proporção | ChatGPT ImageGen | Google Gemini |
|---|---:|---|---|---|---|
| `GEN-01` | 1 (Capa) | **Crítica** | `16:9` | [GEN-01.md](imagegen/GEN-01.md) | [GEN-01_gemini.md](gemini/GEN-01_gemini.md) |
| `GEN-02` | 2 (O que é RI?) | **Alta** | `3:2` | [GEN-02.md](imagegen/GEN-02.md) | [GEN-02_gemini.md](gemini/GEN-02_gemini.md) |
| `GEN-03` | 3 (Aplicações reais) | Média | `16:9` | [GEN-03.md](imagegen/GEN-03.md) | [GEN-03_gemini.md](gemini/GEN-03_gemini.md) |
| `GEN-04` | 4 (O que é RAG?) | **Crítica** | `16:9` | [GEN-04.md](imagegen/GEN-04.md) | [GEN-04_gemini.md](gemini/GEN-04_gemini.md) |
| `GEN-05` | 5 (Áreas da Matemática) | Baixa (opc.) | `2:3` | [GEN-05.md](imagegen/GEN-05.md) | [GEN-05_gemini.md](gemini/GEN-05_gemini.md) |
| `GEN-06` | 6 (Bag of Words) | **Alta** | `3:2` | [GEN-06.md](imagegen/GEN-06.md) | [GEN-06_gemini.md](gemini/GEN-06_gemini.md) |
| `GEN-07` | 15 (Aplicações da SVD) | Baixa (opc.) | `3:2` | [GEN-07.md](imagegen/GEN-07.md) | [GEN-07_gemini.md](gemini/GEN-07_gemini.md) |
| `GEN-08` | 16 (Espaço Semântico) | Média | `3:2` | [GEN-08.md](imagegen/GEN-08.md) | [GEN-08_gemini.md](gemini/GEN-08_gemini.md) |

### 2.2. Cenas Audiovisuais Ilustrativas (`E — ANIMAR / Google Flow`)

> **Fronteira metodológica:** Os clipes abaixo são estritamente narrativos e ilustrativos. Nenhuma demonstração matemática ou resultado experimental é simulado em vídeo generativo; toda geometria precisa será animada em **Manim** (`MAN-01` a `MAN-07`, especificados em [storyboard.md](../planejamento_visual/storyboard.md)).

| ID | Slide | Prioridade | Duração | Arquivo de Prompt |
|---|---:|---|---:|---|
| `FLOW-01` | 2 (O que é RI?) | Média | 5–6 s | [FLOW-01.md](google_flow/FLOW-01.md) |
| `FLOW-02` | 4 (O que é RAG?) | **Alta** | 6–8 s | [FLOW-02.md](google_flow/FLOW-02.md) |
| `FLOW-03` | 3 (Aplicações reais) | Baixa | 5–6 s | [FLOW-03.md](google_flow/FLOW-03.md) |
| `FLOW-04` | 16 (Espaço Semântico) | Média | 6–7 s | [FLOW-04.md](google_flow/FLOW-04.md) |

---

## 3. Blocos Prontos para Copiar — Acesso Rápido (Prioridade Crítica e Alta)

### `GEN-01` — Capa (Slide 1) — ChatGPT ImageGen
```text
Create a refined contemporary scientific editorial illustration in 16:9 widescreen format, inspired by the understated elegance of European university press publications and Quanta Magazine editorial art.

SUBJECT AND COMPOSITION:
On the right half of the canvas only, depict a serene architectural perspective of a sunlit classical European university library with tall, minimalist wooden and stone bookshelves filled with neatly arranged volumes rendered in muted Prussian blue (#1B3A5C), warm stone grey (#64707D), and soft sand (#EAE6DF). Emerging gracefully from the shelves' natural vanishing lines are three delicate, ultra-clean geometric sightlines and subtle fine-ink directional arrows in burnt terracotta ochre (#C2591A), visually suggesting how linear structure organizes vast archives of knowledge. The architecture dissolves gently and naturally toward the center into completely empty, unblemished warm ivory cotton paper (#FAF8F4).

NEGATIVE SPACE FOR TYPOGRAPHY:
The entire left 50% of the image must remain completely open, empty, clean warm ivory paper (#FAF8F4) with only an imperceptibly subtle paper grain—strictly reserved as breathing space for LaTeX typography to be added later.

ARTISTIC STYLE & LIGHTING:
Fine architectural ink linework paired with matte flat gouache washes and subtle cotton-paper texture. Soft, natural morning daylight streaming from high unseen windows, casting gentle cool slate shadows. Calm, scholarly, museum-grade restraint.

STRICT PROHIBITIONS:
NO text, NO letters, NO numbers, NO titles, NO mathematical formulas, NO symbols, NO logos. NO neon colors, NO glowing effects, NO dark or black backgrounds, NO futuristic circuits, NO robots, NO glowing brains, NO floating binary code, NO decorative random triangles, NO generic corporate or sci-fi AI aesthetics.
```

### `GEN-04` — O que é RAG? (Slide 4) — ChatGPT ImageGen
```text
Create a crystal-clear, scholarly two-panel comparison editorial illustration in 16:9 widescreen format on warm ivory cotton paper (#FAF8F4), in the style of Scientific American and Quanta Magazine.

SUBJECT AND COMPOSITION:
Two balanced side-by-side overhead desk scenes separated by a clean vertical strip of empty ivory paper:
- LEFT PANEL (Answering from memory alone): A minimalist pale desk holding only a single blank writing sheet and a hand holding a graphite pencil. Abstract, faint, broken dotted ink lines and hesitant pale slate-grey (#64707D) wisps drift ambiguously on the page, with completely empty desk space around it—no books, no reference folders, subtly conveying uncertainty and missing grounding.
- RIGHT PANEL (Retrieval-Augmented Generation): The same minimalist desk illuminated in crisp, clear daylight, now surrounded by three open archival books and research dossiers in Prussian blue (#1B3A5C) with specific highlighted paragraphs marked in warm terracotta ochre (#C2591A). Delicate, precise fine-ink arcs in deep sage green (#2D6A4F) trace cleanly from those highlighted passages onto the central writing sheet, where a hand with a fountain pen writes crisp, well-ordered dark ink lines anchored to the open sources.

NEGATIVE SPACE:
Keep the top 18% and bottom 18% across the full 16:9 canvas completely open warm ivory paper (#FAF8F4) for clean LaTeX comparison titles and annotations.

ARTISTIC STYLE & LIGHTING:
Fine architectural ink drawing with flat matte gouache washes and delicate cotton-paper texture. Restrained, tactile, deeply human, museum-grade clarity.

STRICT PROHIBITIONS:
NO readable text, NO letters, NO acronyms like "RAG" or "LLM", NO numbers, NO formulas, NO cartoon lightbulbs, NO robots, NO glowing brains, NO futuristic interfaces, NO neon colors, NO dark backgrounds.
```

### `GEN-02` — O que é Recuperação da Informação? (Slide 2) — ChatGPT ImageGen
```text
Create a serene, intelligent scientific editorial illustration in 3:2 landscape format, styled like Quanta Magazine and European academic book illustrations.

SUBJECT AND COMPOSITION:
In a sunlit contemporary European archive room, a solitary researcher (seen calmly from a three-quarter rear view, dressed in simple dark slate attire, holding a small terracotta-ochre notebook) stands in the lower-left third looking toward a vast, towering wall of neatly ordered archival boxes, folders, and library volumes rendered in muted slate grey (#64707D), pale sand (#EAE6DF), and soft Prussian blue (#1B3A5C). Across this enormous sea of uniform neutral documents, exactly three relevant folders are pulled slightly forward from the shelves and colored in warm burnt terracotta ochre (#C2591A), standing out immediately with quiet visual clarity—illustrating the human challenge of finding a few relevant documents inside an overwhelming collection.

NEGATIVE SPACE:
Keep the upper 20% and outer edges clean, soft warm ivory paper (#FAF8F4) so the artwork integrates seamlessly onto a light academic presentation slide.

ARTISTIC STYLE & LIGHTING:
Clean fine-ink architectural drawing combined with flat matte gouache color blocks and delicate cotton-paper grain. Natural diffused daylight from above—NO glowing rays, NO magical sparkles. Refined, human, understated, scholarly.

STRICT PROHIBITIONS:
NO text, NO letters, NO numbers, NO book titles, NO formulas, NO cartoon magnifying glasses, NO neon glow, NO holograms, NO futuristic screens, NO robots, NO glowing brains, NO dark backgrounds, NO generic corporate flat-vector clip art.
```

### `GEN-06` — Bag of Words (Slide 6) — ChatGPT ImageGen
```text
Create a clean, tactile scientific editorial illustration in 3:2 landscape format on warm ivory cotton paper (#FAF8F4), in the refined style of Quanta Magazine and Scientific American explanatory art.

SUBJECT AND COMPOSITION:
Illustrate the intuition of turning written text into countable frequency stacks, flowing smoothly from left to right without any text or formulas:
- On the left, an open sheet of editorial paper shows neat horizontal bars of abstract printed lines (purely visual strokes, no real letters) in Prussian blue (#1B3A5C) and terracotta ochre (#C2591A).
- In the center, those colored strips detach gracefully into small uniform rectangular paper tiles—like classic letterpress sorting slips—drifting out of sentence order through open air.
- On the right, the tiles settle neatly onto a crisp minimalist baseline into three aligned slots: a neat stack of 2 Prussian-blue tiles in the first slot, an empty outlined slot in the middle, and a neat stack of 3 terracotta-ochre tiles in the third slot—visually foreshadowing a frequency count vector.

NEGATIVE SPACE:
Keep the top 15% and bottom 25% of the canvas completely clear warm ivory paper (#FAF8F4) so LaTeX labels and mathematical vector notation can be aligned seamlessly below the stacks.

ARTISTIC STYLE & LIGHTING:
Crisp fine-ink contours, matte flat gouache colors, subtle tactile paper-shadow depth, soft diffused daylight. Minimalist, intellectual, publication-grade.

STRICT PROHIBITIONS:
NO readable words, NO letters, NO numbers, NO mathematical formulas, NO literal cartoon cloth bags, NO neon glow, NO binary digits, NO futuristic interfaces, NO robots, NO dark backgrounds.
```

### `FLOW-02` — RAG em Cena Humana (Slide 4) — Google Flow
```text
Calm high-angle overhead shot of a sunlit minimalist pale-oak research desk covered with warm ivory cotton paper in a quiet European library studio. In the center lies an open blank ivory notebook beside three closed Prussian-blue cloth-bound archival dossiers. With a very subtle, steady slow push-in, a pair of researcher hands calmly places a small blank terracotta-ochre index card at the top of the notebook, then reaches out to open two of the Prussian-blue dossiers directly to bookmarked pages marked with ochre tabs. A finger gently points to a specific passage in the open source document before the right hand smoothly writes neat, orderly dark-ink lines into the central notebook using a classic fountain pen. Final frame settles serenely on the open reference dossiers framing the freshly written notebook. Soft natural window daylight, realistic tactile paper textures, restrained editorial documentary cinematography, warm ivory, Prussian blue, and terracotta ochre palette, 7 seconds, 16:9 widescreen. No readable distorted text, no acronyms, no computer screens, no glowing overlays, no holograms, no robots, no dark backgrounds.
```

> Para os demais prompts completos (`GEN-03`, `GEN-05`, `GEN-07`, `GEN-08`, versões adaptadas ao **Google Gemini** e `FLOW-01`, `FLOW-03`, `FLOW-04`), consulte diretamente os arquivos individuais nas subpastas [imagegen/](imagegen/), [gemini/](gemini/) e [google_flow/](google_flow/).
