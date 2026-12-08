# Prompt ChatGPT ImageGen — `GEN-06` (Representação vetorial e Bag of Words)

- **Identificador da imagem:** `GEN-06`
- **Slide de destino:** Slide 6 — *Representação vetorial e Bag of Words*
- **Objetivo pedagógico:** Construir a intuição tátil do modelo *Bag of Words* ("saco de palavras") antes da fórmula vetorial: um texto perde a ordem sintática, suas palavras são agrupadas em fichas idênticas por categoria e empilhadas em colunas de contagem mensuráveis.
- **Assunto principal:** Sequência visual editorial da esquerda para a direita sobre papel marfim: uma página impressa de texto abstrato (linhas tipográficas estilizadas sem letras reais) desdobra-se em pequenos blocos/fichas retangulares de papel em três cores coordenadas (azul Prússia, ocre terracota e cinza-areia) que se empilham ordenadamente em três colunas de alturas distintas — preparando o olhar para um vetor de frequências em $\mathbb{R}^3$.
- **Composição:** Fluxo horizontal limpo em três estágios implícitos (página → dispersão ordenada de fichas → três pilhas alinhadas sobre uma linha-base), sem setas pesadas ou texto.
- **Enquadramento:** Vista isométrica muito suave ou plano frontal limpo de mesa editorial.
- **Estilo artístico:** Ilustração científica editorial (*Quanta Magazine* / *Scientific American*): nanquim preciso, guache fosco plano, estética de tipografia móvel/fichário europeu.
- **Iluminação:** Luz natural diurna clara e homogênea, sombras de papel sutis dando materialidade às fichas.
- **Paleta:** Marfim `#FAF8F4`, grafite `#1E242B`, azul Prússia `#1B3A5C` (termo 1 — pilha de altura 2), areia/ardósia `#64707D` (termo 2 — posição vazia/baixa), ocre terracota `#C2591A` (termo 3 — pilha de altura 3).
- **Fundo:** Papel marfim `#FAF8F4` completamente limpo.
- **Proporção:** `16:9` (ou `3:2` horizontal para compor com o bloco LaTeX `LAT-02` abaixo ou ao lado).
- **Elementos obrigatórios:** Página de texto abstrato sem letras legíveis à esquerda; fichas de papel soltas no centro (metáfora do *bag*); três colunas organizadas de fichas empilhadas à direita com alturas visualmente distintas (ex.: 2 blocos azuis, 0 ou espaço marcado, 3 blocos ocre).
- **Elementos proibidos:** Qualquer palavra escrita, letras reais, números, fórmulas, sacos de dinheiro/lixo literais cartunescos, neon, código binário, robôs, fundos escuros.
- **Área de respiro para integração com textos:** 25% na faixa inferior e 15% no topo completamente livres em `#FAF8F4` para alinhar rótulos de termos e o vetor-coluna $\mathbf{d}_1=(2,0,3)^T$ em LaTeX.
- **Resolução desejada:** Mínimo `2400 × 1600 px` (`3:2`).

---

## Prompt pronto para copiar (ChatGPT ImageGen)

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
