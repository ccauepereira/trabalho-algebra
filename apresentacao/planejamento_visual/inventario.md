# Inventário Visual e Auditoria de Qualidade — Fases P0–P9 e Ativos Existentes

**Projeto:** Recuperação da Informação — Álgebra Linear aplicada à Computação (IFCE)  
**Etapa:** Pré-produção visual (Auditoria integral antes da reconstrução da apresentação)  
**Escopo inspecionado:** 41 figuras científicas em `figuras/p3/`–`figuras/p9/` (cada uma em `.png` e `.svg`), 6 capturas/documentos em `apresentacao/assets/capturas/`, 8 notebooks em `notebooks/` (0 imagens embutidas em células de saída) e a folha comparativa dos 18 protótipos reprovados (`apresentacao/validacao/folha_18_prototipos.png`).  
**Método:** Abertura e inspeção visual individual de todos os 47 arquivos raster existentes, somada à leitura de dimensões em pixels, modo de cor, legibilidade em projeção (16:9), rigor científico, composição e utilidade pedagógica.

---

## 1. Diagnóstico Executivo do Acervo Atual

| Métrica | Quantidade | Observação |
|---|---:|---|
| Figuras científicas existentes (P3–P9) | 41 | Todas possuem par `.png` + `.svg` em `figuras/p3`–`p9` |
| Capturas e documentos externos existentes | 6 | Em `apresentacao/assets/capturas/` (3 `.webp`, 3 `.png`, 2 `.pdf` fonte) |
| Figuras existentes nas fases P0, P1 e P2 | **0** | Lacuna crítica: nenhuma figura salva para BoW, vetores, produto escalar ou cosseno |
| **Classificação — Ótimo** | **3** | `p3/07`, `p6/06`, `p9/01` |
| **Classificação — Bom** | **26** | Reaproveitáveis ou necessitando apenas polimento editorial/tipográfico leve |
| **Classificação — Médio** | **11** | Problemas de composição, densidade, área desperdiçada ou recorte necessário |
| **Classificação — Ruim** | **6** | Erros gráficos severos, estética artificial, contraste inviável em projetor ou diagramas grosseiros |
| **Classificação — Horrível** | **1** | `p6/04_documentos_espaco_latente_lsi.png` (colisão total de rótulos — ilegível) |

### 1.1. Por que os 18 protótipos anteriores (`folha_18_prototipos.png`) foram reprovados
A inspeção visual de `apresentacao/validacao/folha_18_prototipos.png` confirma exatamente os problemas estruturais a corrigir nesta pré-produção:
1. **Capa sem identidade (A-1, B-1, C-1):** grade cartesiana genérica com duas setas decorativas, sem vínculo humano, editorial ou computacional.
2. **Imagens minúsculas e ilegíveis (A-2, B-2, C-2):** grade 3×2 espremendo 6 capturas heterogêneas (incluindo um retângulo preto da UI da NVIDIA e uma folha PDF do YouTube em letra miúda).
3. **SVD mal demonstrada (A-5, B-5, C-5):** os 4 blocos matriciais de `p6/01` são quadrados idênticos sem operadores (`=`, `×`) nem demarcação de truncamento $k$; a fotografia `p6/06` foi reduzida a uma tira estreita.
4. **RAG mal explicado (A-6, B-6, C-6):** caixas genéricas com `paper-rag.png` reduzido ao tamanho de um selo postal no canto inferior esquerdo, sem narrativa humana prévia.
5. **Notação crua herdada de scripts (`D_hat^T`, `||B - B_k||_F`, `d_a`, `O(n^2)`):** diversas figuras de P3–P9 misturam tipografia matemática LaTeX com texto ASCII bruto de Python.

### 1.2. Lacunas descobertas em P0–P2
Os diretórios `figuras/p0/`, `figuras/p1/` e `figuras/p2/` não existem, e `notebooks/01_busca_vetorial.ipynb` não contém saídas salvas embutidas. Consequentemente, **os slides 6, 7, 8, 9 e 10 não possuem figuras geométricas prontas no repositório** (apenas a matriz $3\times 3$ em `p4/01`). Esses recursos deverão ser criados com rigor determinístico em **LaTeX/TikZ**, **Python editorial** e **Manim**, complementados por ilustrações conceituais editoriais onde couber.

---

## 2. Auditoria Detalhada — Capturas e Documentos Existentes (`apresentacao/assets/capturas/`)

| ID | Arquivo | Resolução | Formato | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|---|
| EX-CAP-01 | `apresentacao/assets/capturas/google-search-explanation.webp` | 1200×1200 | WEBP | **Ruim** | Substituir (C — PESQUISAR) | Enorme margem branca vazia ao redor de um celular pequeno com consulta culinária em inglês (*"how to cook fish in the oven"*), sem aderência ao tema científico e sem licença aberta verificada. **Ação:** não usar; substituir por captura própria ou fotografia editorial limpa. |
| EX-CAP-02 | `apresentacao/assets/capturas/google-scholar-results.webp` | 687×858 | WEBP | **Médio** | Substituir (C — PESQUISAR) | Captura nítida, porém vertical estreita (687 px de largura), tema médico incidental (*"cancer"*), em inglês e sem licença aberta verificada. **Ação:** substituir por captura própria em alta resolução (16:9 ou 4:3) de busca acadêmica sobre *Information Retrieval* ou *Linear Algebra* no Google Scholar/arXiv. |
| EX-CAP-03 | `apresentacao/assets/capturas/google-lens-multisearch.webp` | 1600×902 | WEBP | **Médio** | Recortar ou Substituir (C — PESQUISAR) | Boa resolução 16:9 e sequência real de busca visual multimodal (foto do vestido → resultados visuais → refinamento `"green"`). Porém exibe 5 telas juntas (texto miúdo se reduzido) e não tem licença aberta verificada. **Ação:** se autorizado para uso acadêmico em sala, recortar apenas 3 telas (entrada visual, correspondência, refinamento) em tamanho grande; caso contrário, substituir por captura própria verificável ou foto CC0. |
| EX-CAP-04 | `apresentacao/assets/capturas/youtube-recommendations.png` | 1020×1320 | PNG | **Ruim** | Descartar / Substituir | Página inteira de folheto corporativo em PDF (muito texto pequeno em inglês, ilustração flat de marketing que conflita com estética europeia sóbria). Ilegível em projetor e sem licença aberta. **Ação:** descartar completamente. |
| EX-CAP-05 | `apresentacao/assets/capturas/nvidia-rag-ui.png` | 1902×1057 | PNG | **Ruim** | Descartar / Substituir | Interface quase totalmente preta com texto verde-oliva minúsculo (`NVIDIA RAG Blueprint`). Contraste péssimo em projetor claro, destoa frontalmente da direção artística clara/editorial, não representa o RAG do projeto e não tem licença aberta. **Ação:** descartar e substituir pela demonstração editorial do próprio pipeline RAG (P8). |
| EX-CAP-06 | `apresentacao/assets/capturas/paper-rag.png` | 816×1056 | PNG | **Bom** | A — REAPROVEITAR (com recorte) | Página 1 nítida do artigo fundador de Lewis et al. (2020), *arXiv:2005.11401*. Forte valor documental e histórico. Porém, se reduzido demais, o corpo fica ilegível e as caixas verdes do `hyperref` no rodapé poluem. **Ação:** recortar com elegância a metade superior (título, autores e *Abstract*), com atribuição explícita, em tamanho editorial generoso no Slide 4. |

---

## 3. Auditoria Detalhada — Figuras Científicas P3–P9 (`figuras/`)

### 3.1. Fase P3 — TF-IDF e Transformações Lineares (`figuras/p3/`)

| ID | Arquivo | Resolução | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|
| EX-P3-01 | `figuras/p3/01_matriz_frequencias.png` | 963×632 | **Bom** | B — RECONSTRUIR (unificação) | Matriz $5\times 4$ nítida e correta (`arquivo`, `dados`, `protocolo`, `rede`, `tabela` × `D1`–`D4`). Resolução modesta (963 px) e barra de cor lateral dispensável para inteiros pequenos. **Ação:** reconstruir em alta resolução (≥2400 px ou vetor PDF/SVG) integrada à tipografia editorial para Slide 7 ou apoio ao Slide 11. |
| EX-P3-02 | `figuras/p3/02_pesos_idf.png` | 1065×595 | **Bom** | A — REAPROVEITAR (apoio) | Gráfico de barras muito claro (`dados = 1.2231` em laranja vs. `1.9163` em azul; linha tracejada `w = 1`). Boa legibilidade em projetor. Excelente apoio didático, embora menos central que `p3/05` e `p3/07`. |
| EX-P3-03 | `figuras/p3/03_matriz_diagonal_idf.png` | 873×740 | **Bom** | A — REAPROVEITAR / F — LATEX | Diagonal $5\times 5$ clara e imediata. Para um slide europeu sóbrio, a matriz diagonal simbólica/numérica em LaTeX puro costuma ter ainda mais clareza que um heatmap matplotlib. |
| EX-P3-04 | `figuras/p3/04_matriz_tfidf.png` | 963×631 | **Bom** | A — REAPROVEITAR (apoio) | Heatmap limpo de $B = D_{\mathrm{IDF}} A$ (`3.67`, `1.92`, `1.22`). Legível, porém secundária frente ao efeito geométrico nos vetores e no ranking. |
| EX-P3-05 | `figuras/p3/05_vetores_antes_depois_diagonal.png` | 1330×920 | **Médio** | B — RECONSTRUIR (Prioridade Alta) | **Achado visual crítico:** excelente ideia pedagógica (deformação geométrica de $D = \operatorname{diag}(1{,}0;\; 2{,}5)$), mas há um **enorme vão branco ocioso (~40% da largura)** entre os dois subgráficos estreitos, e os rótulos usam underscore literal (`d_a`, `d_b`) em vez de $d_a, d_b$. **Ação:** reconstruir com proporção equilibrada, notação matemática correta, arcos dos ângulos desenhados diretamente nos vetores e seta central indicando $T(v) = Dv$. |
| EX-P3-06 | `figuras/p3/06_comparacao_angulos.png` | 1075×631 | **Bom** | B — RECONSTRUIR (polimento) | Barras limpas e diretas (`26.6° → 28.4°` vs. `31.0° → 16.1°`). Defeito leve: `d_a`, `d_b` com underscore literal no eixo X. Melhor ainda se acoplada à reconstrução de `p3/05`. |
| EX-P3-07 | `figuras/p3/07_comparacao_rankings_bow_tfidf.png` | 1209×666 | **Ótimo** | A — REAPROVEITAR (polimento opcional) | Uma das figuras mais didáticas do repositório. Mostra imediatamente `D2 (rede protocolo)` ultrapassar `D1 (dados dados dados)` após TF-IDF (`0.500 → 0.596` vs. `0.707 → 0.538`). Rótulos grandes, zero colisão. Pode ser usada diretamente (via `.svg` para máxima nitidez) ou reexportada na paleta editorial final. |

### 3.2. Fase P4 — Matrizes de Gram e Aplicações (`figuras/p4/`)

| ID | Arquivo | Resolução | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|
| EX-P4-01 | `figuras/p4/01_matriz_termo_documento.png` | 891×629 | **Bom** | B — RECONSTRUIR (Slide 7) | Exemplo canônico da P1 (`computação`, `futebol`, `matemática` × `D1`–`D3`). Muito limpo, porém resolução modesta (891 px) e estilo padrão matplotlib. **Ação:** reconstruir em estilo editorial vetorial com vetor-consulta $q$ ao lado para o Slide 7. |
| EX-P4-02 | `figuras/p4/02_multiplicacao_AT_A.png` | 1962×675 | **Bom** | B — RECONSTRUIR (Slide 12) | Alta resolução, mostra $A^T$, $A$ e $G = A^T A$ lado a lado com o cálculo $G_{12}=7$ no título. Falta apenas inserir os símbolos operacionais ($\times$ e $=$) entre os painéis e destacar visualmente a linha de `D1`, a coluna de `D2` e a entrada simétrica `7`. |
| EX-P4-03 | `figuras/p4/03_mapa_calor_gram.png` | 846×701 | **Bom** | A — REAPROVEITAR (apoio) | Heatmap limpo $3\times 3$ de $G = A^T A$, redundante quando `p4/02` está presente. |
| EX-P4-04 | `figuras/p4/04_similaridade_normalizada.png` | 847×701 | **Bom** | A — REAPROVEITAR / B — RECONSTRUIR | Heatmap limpo de $C = \hat{A}^T \hat{A}$ (`0.8682` entre D1 e D2; `0.0000` com D3). Útil pareada com `p4/02` no Slide 12 (recomenda-se unificar paleta YlGnBu → Azul Prússia editorial). |
| EX-P4-05 | `figuras/p4/05_comparacao_bow_vs_tfidf_gram.png` | 1710×1463 | **Médio** | A — REAPROVEITAR (apêndice) | Grade $2\times 2$ tecnicamente correta, mas densa demais para projeção em 1 minuto (4 matrizes $4\times 4$ simultâneas). Melhor reservar para material de apoio/apêndice. |
| EX-P4-06 | `figuras/p4/06_dependencia_linear_redundancia.png` | 1136×879 | **Bom** | A — REAPROVEITAR (apoio) | Excelente ilustração de posto reduzido (`n=6, rank=3`) com documentos duplicados (`D2=D1`, `D3=2·D1`) e documento nulo (`D6`). Boa legibilidade. |
| EX-P4-07 | `figuras/p4/07_aplicacao_documentos_relacionados.png` | 1998×773 | **Médio** | B — RECONSTRUIR (opcional) | Painel esquerdo ótimo (blocos $2\times 2$ de Redes, BD e Álgebra), mas painel direito desperdiça espaço com 4 barras zeradas (`0.000`) e apenas 1 barra ativa (`R2: 0.473`). |
| EX-P4-08 | `figuras/p4/08_aplicacao_recuperacao_imagens.png` | 2206×1007 | **Ruim** | Descartar / Substituir | **Achado visual:** embora a resolução seja alta e a álgebra esteja correta, as "imagens" são **gradientes sintéticos artificiais e um tabuleiro xadrez preto-e-branco** rotulados como *"Pôr do sol"*, *"Floresta"* e *"Oceano"*. Esteticamente infantil para uma defesa universitária europeia. **Ação:** não usar nos slides; para recuperação visual, usar fotografias reais verificáveis (CC0/PD). |
| EX-P4-09 | `figuras/p4/09_aplicacao_recomendacao_itens.png` | 1990×809 | **Bom** | A — REAPROVEITAR (polimento opcional) | Excelente clareza e conexão imediata com sistemas de recomendação! Matriz usuário-item $R$ ($6\times 5$) à esquerda e similaridade item-item $C_R = \hat{R}^T\hat{R}$ à direita (`Álgebra/Cálc. Num. = 0.97`; `Redes/Segurança = 0.98`). Altíssima utilidade nos Slides 3 ou 12. |
| EX-P4-10 | `figuras/p4/10_complexidade_armazenamento_gram.png` | 1268×742 | **Bom** | B — RECONSTRUIR (ajuste leve) | Gráfico log-log muito claro contrastando $O(n^2)$ (`80.00 GB`) vs. $O(n)$ (`800.00 KB`). Pequeno defeito: o rótulo `80.00 GB` quase encosta na borda superior da caixa. Ajuste mínimo de margem resolve. |

### 3.3. Fase P5 — Análise Espectral e PageRank (`figuras/p5/`)

| ID | Arquivo | Resolução | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|
| EX-P5-01 | `figuras/p5/01_espectro_gram_p1.png` | 2058×631 | **Bom** | A — REAPROVEITAR (apoio) | 3 painéis nítidos ($\lambda_i \ge 0$, matriz $Q$, verificação $Q^T Q = I$). Pequena imperfeição numérica cosmética: `-0.00` na célula `(D3, q1)`. Bom material de apoio para Teorema Espectral. |
| EX-P5-02 | `figuras/p5/02_grafo_paginas_pagerank.png` | 1460×848 | **Ruim** | B — RECONSTRUIR (Prioridade Crítica) | **Erro visual grave detectado na inspeção:** as pontas das setas que entram em `P3` (`P1→P3`, `P2→P3`, `P4→P3`, `P5→P3`) estão **encobertas atrás do círculo laranja grande de `P3`**! O espectador não consegue ver a direção das arestas que justificam por que `P3` vence! Além disso, o título escreve `*P6` enquanto o nó escreve `P6*`. **Ação:** reconstrução obrigatória em TikZ/LaTeX ou Python vetorial com `shrinkB` proporcional ao raio do nó. |
| EX-P5-03 | `figuras/p5/03_matrizes_adjacencia_transicao_google.png` | 2179×753 | **Bom** | A — REAPROVEITAR (apoio) | Progressão muito correta de $W \to P \to M$ ($\alpha = 0{,}85$), evidenciando a coluna uniforme `0.17` do *dangling node* `P6*`. Em um único slide, 3 matrizes $6\times 6$ ficam densas; melhor usar como apêndice ou destacar apenas $P \to M$. |
| EX-P5-04 | `figuras/p5/04_evolucao_e_ranking_pagerank.png` | 2039×739 | **Bom** | B — RECONSTRUIR (unificação cromática) | Alta legibilidade e excelente narrativa (convergência à esquerda + ranking estacionário à direita). **Inconsistência cromática detectada:** à esquerda, `P3` é **verde**; à direita, `P3` é **laranja**! **Ação:** reconstruir harmonizando a cor de `P3` em ocre editorial em ambos os painéis e no grafo. |
| EX-P5-05 | `figuras/p5/05_efeito_link_e_fator_alpha.png` | 2038×739 | **Bom** | A — REAPROVEITAR (apêndice) | Muito limpo e rigoroso (impacto de adicionar `P3 → P6` e decaimento logarítmico do erro para $\alpha \in \{0{,}50; 0{,}85; 0{,}95\}$). Ótimo para perguntas da banca. |

### 3.4. Fase P6 — SVD, Projeções e LSI (`figuras/p6/`)

| ID | Arquivo | Resolução | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|
| EX-P6-01 | `figuras/p6/01_decomposicao_svd_visual.png` | 2324×744 | **Médio** | B — RECONSTRUIR (Prioridade Crítica) | **Problema didático central:** as quatro matrizes $B (m\times n)$, $U (m\times r)$, $\Sigma (r\times r)$ e $V^T (r\times n)$ são exibidas em **caixas quadradas de tamanho idêntico**, destruindo a intuição geométrica das dimensões retangulares! Não há símbolos `=`, `×`, nem linha pontilhada marcando o truncamento $k$, nem legenda de cor. **Ação:** reconstruir em diagrama editorial proporcional com truncamento $k$ destacado. |
| EX-P6-02 | `figuras/p6/02_valores_singulares_energia_erro.png` | 2253×630 | **Bom** | A — REAPROVEITAR / B — RECONSTRUIR | 3 painéis claros ($\sigma_i$, energia acumulada $R_k$, erro de Frobenius). Para projetor, a versão de 2 painéis (espectro $\sigma_i$ + curva dupla $R_k$ / erro) terá fontes maiores e mais respiro. |
| EX-P6-03 | `figuras/p6/03_projecao_3d_para_2d.png` | 1945×810 | **Ruim** | B — RECONSTRUIR (Prioridade Alta) | **Problemas graves no painel 3D à esquerda:** os círculos azuis ($x \in \mathbb{R}^3$) e os triângulos laranja ($P_2 x$) estão praticamente sobrepostos, tornando as *"linhas = erro descartado"* **invisíveis**; o plano 2D de projeção não está desenhado; e os números do eixo $x_1$ (`-2.0 -1.5 -1.0 -0.5 0.0`) estão colidindo entre si! **Ação:** reconstruir com plano translúcido explícito, vetores de resíduo visíveis e ângulo de câmera otimizado (ou animar em Manim). |
| EX-P6-04 | `figuras/p6/04_documentos_espaco_latente_lsi.png` | 1965×775 | **Horrível** | B — RECONSTRUIR (Prioridade Crítica) | **Inutilizável no estado atual:** colisão severa e total de rótulos nos dois painéis (`D4(Red)`, `D5(Int)` e `D6(Lat)` empilhados no mesmo texto; `D7(BD)` e `D8(Fin)` sobrepostos; `D1(Car)` e `D3(Ofi)` ilegíveis no canto inferior direito e no círculo unitário). **Ação:** não utilizar sob nenhuma hipótese; reconstruir com deslocamento inteligente de rótulos/chamadas ou priorizar a projeção reconstruída de embeddings (`p7/01`) + diagrama limpo de LSI. |
| EX-P6-05 | `figuras/p6/05_comparacao_rankings_bow_tfidf_lsi.png` | 1677×684 | **Médio** | B — RECONSTRUIR (Prioridade Média) | A história é excelente (`'automóvel'` recupera `D1 ('carro...')` apenas via LSI), mas 5 dos 8 documentos no eixo X (`D4`–`D8`) são zero absoluto, deixando **mais de 60% do gráfico completamente vazio**. **Ação:** reconstruir exibindo os 3 documentos automotivos em destaque + resumo compacto *"D4–D8: similaridade = 0,00"*, com rótulos numéricos nas barras. |
| EX-P6-06 | `figuras/p6/06_compressao_imagem_svd.png` | 2414×526 | **Ótimo** | A — REAPROVEITAR | **Melhor recurso fotográfico-científico do repositório.** Fotografia real CC0 (`flower.jpg`), alta resolução, comparação imediata de `Original`, `k=5`, `k=20`, `k=50` e `k=100` com percentual de parâmetros e erro de Frobenius exatos. **Ação:** reaproveitar integralmente em largura generosa no Slide 15 (eventualmente refinando apenas a tipografia dos subtítulos em LaTeX acima das imagens recortadas, sem alterar nenhum pixel dos resultados). |

### 3.5. Fase P7 — Embeddings e Busca Semântica (`figuras/p7/`)

| ID | Arquivo | Resolução | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|
| EX-P7-01 | `figuras/p7/01_geometria_embeddings_pca_2d.png` | 1710×972 | **Médio** | B — RECONSTRUIR (Prioridade Alta) | Excelente base científica, mas apresenta **colisão visual** (`D08 (Fin-Banco)` encosta na estrela azul de `Q2`; `Q1` quase invade a caixa da legenda) e **notação ASCII bruta** (`R^384 -> R^2`). **Ação:** reconstruir com `adjustText`/posicionamento manual limpo, legenda fora da área de dados e tipografia $\mathbb{R}^{384} \to \mathbb{R}^2$. |
| EX-P7-02 | `figuras/p7/02_matriz_similaridade_embeddings.png` | 1659×867 | **Bom** | B — RECONSTRUIR (polimento editorial) | Visualização de fortíssimo impacto didático: revela os blocos temáticos diagonais invisíveis no TF-IDF! Pequenos defeitos: título usa ASCII `D_hat^T D_hat` em vez de $\hat{D}^T\hat{D}$ e faltam rótulos dos 4 blocos temáticos (*Álgebra Linear*, *Mobilidade*, *Dados/Finanças*, *IA/Protocolos*). Com esses ajustes, torna-se **Ótimo**. |
| EX-P7-03 | `figuras/p7/03_comparacao_metodos_sucessos_falhas.png` | 2165×795 | **Bom** | A — REAPROVEITAR (polimento opcional) | Muito clara, legível e cientificamente honesta (mostra vitória de embeddings em paráfrase `0.89`, desempenho em código técnico `ISO27001` e falha real em negação `'não invertíveis'` apontando `Top-1: D02`). Pode ser reutilizada diretamente ou alinhada à paleta editorial final. |
| EX-P7-04 | `figuras/p7/04_recuperacao_visual_e_espaco_compartilhado.png` | 2194×660 | **Médio** | B — RECONSTRUIR (opcional) | Usa fotografias reais em domínio público/CC0 (Flor, Templo China, Grace Hopper — U.S. Navy PD), mas tem proporções desiguais (retrato alto ao lado de duas paisagens), ASCII `P4 -> P7` / `R^512`, e a matriz RGB (`I1–I3 = 0.56 > I1–I2 = 0.39`) exige explicação explícita de que histogramas RGB capturam cor, não semântica (motivando CLIP). **Ação:** reconstruir apenas se usada como apoio, com recorte uniforme 1:1 e legenda didática explícita. |

### 3.6. Fase P8 — Arquitetura e Pipeline RAG (`figuras/p8/`)

| ID | Arquivo | Resolução | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|
| EX-P8-01 | `figuras/p8/01_arquitetura_pipeline_rag.png` | 2196×720 | **Ruim** | Substituir por F — LATEX (TikZ) | Caixas arredondadas grosseiras de matplotlib com bordas grossas coloridas, setas minúsculas e texto técnico em ASCII cru (`E: X -> R^384`, `s = D_hat^T q_hat`, `!=`, `rag_completo=False`). Destrói a elegância editorial europeia. **Ação:** substituir integralmente por diagrama vetorial determinístico em TikZ/LaTeX no Slide 17. |
| EX-P8-02 | `figuras/p8/02_distribuicao_chunks_corpus.png` | 2035×779 | **Médio** | A — REAPROVEITAR (apêndice) / B — RECONSTRUIR | Barras da esquerda boas, mas o histograma da direita cria uma **ilusão visual enganosa**: como os bins são `[55, 60)`, os trechos de 55 palavras aparecem *à direita* da linha tracejada *"Limite configurado (55 palavras)"*, sugerindo violação do teto! Reservar ao apêndice corrigindo as bordas do histograma se for exibido. |
| EX-P8-03 | `figuras/p8/03_similaridades_e_limiar_rag.png` | 2142×1243 | **Bom** | B — RECONSTRUIR (Prioridade Alta) | Excelente evidência empírica do RAG! Separa visualmente consultas válidas (`0.657`, `0.651`, `0.696`) da consulta fora da base `Q4` (`0.402 < 0.45`). Defeitos para projetor: 4 painéis simultâneos ficam densos e há ASCII (`D_hat^T q_hat`, `->`, `D_hat`). **Ação:** reconstruir em versão limpa 1×2 para o Slide 18 contrastando **Q3 (aceita: 0,696)** vs. **Q4 (recusada: 0,402)** com tipografia $\mathbf{s} = \hat{D}^T\hat{\mathbf{q}}$. |
| EX-P8-04 | `figuras/p8/04_comparacao_recuperadores_rag.png` | 2016×828 | **Bom** | A — REAPROVEITAR (apoio) | Barras muito legíveis demonstrando o risco de falso positivo alto do LSI (`0.94` em `Q4 Fora Base`) frente à contenção de Embeddings (`0.40`). Ótimo apoio para o Slide 18 ou apêndice. |

### 3.7. Fase P9 — Avaliação Experimental Reprodutível (`figuras/p9/`)

| ID | Arquivo | Resolução | Nota | Categoria | Avaliação Visual e Ação Recomendada |
|---|---|---|---|---|---|
| EX-P9-01 | `figuras/p9/01_comparacao_metricas_p9.png` | 2016×846 | **Ótimo** | A — REAPROVEITAR | Gráfico principal da conclusão (Slide 19): altíssima legibilidade em projetor, progressão monotônica e limpa (`NDCG@5: 0.79 → 0.84 → 0.85 → 0.90`; `P@1: 0.78 → 0.94`), zero colisões, dados auditados (`test`, $n=18$). Pode entrar diretamente (via `.svg` ou exportação de alta nitidez). |
| EX-P9-02 | `figuras/p9/02_desempenho_por_categoria.png` | 1728×936 | **Bom** | B — RECONSTRUIR (polimento textual) | Mapa de calor fortíssimo para análise crítica honesta (`parafrase: 0.211 → 0.635`, mas `lexical_simples: BoW 0.968 > Emb 0.853`). **Defeito editorial:** rótulos do eixo Y em `snake_case` sem acento (`ambigua`, `lexical_simples`, `oov_e_negacao`, `parafrase`, `sinonimo`, `termo_raro`). **Ação:** reconstruir substituindo por rótulos em português acadêmico correto. |
| EX-P9-03 | `figuras/p9/03_curva_erro_vs_qualidade_lsi.png` | 1836×846 | **Bom** | B — RECONSTRUIR (polimento leve) | Excelente gráfico de eixo duplo demonstrando que erro de reconstrução $\|B - B_k\|_F$ mínimo ($k=30$) não maximiza qualidade de busca ($k^*=16$). Apenas substituir ASCII `||B - B_k||_F` por notação LaTeX limpa. |
| EX-P9-04 | `figuras/p9/04_tempos_e_custo_computacional.png` | 2160×810 | **Bom** | B — RECONSTRUIR (polimento leve) | Achado de engenharia brilhante: codificação neural `11.25 ms` vs. busca vetorial linear `0.053 ms` (212× mais rápida!). Defeitos leves: ASCII `D_hat^T q_hat`, `s = M^T q` e título do painel direito próximo à borda. Polimento rápido transforma em **Ótimo**. |
| EX-P9-05 | `figuras/p9/05_estudo_casos_sucesso_e_falha.png` | 2214×814 | **Bom** | A — REAPROVEITAR (apêndice) | 3 casos qualitativos claros e transparentes (`Prompt injection`, ambiguidade `LSI > Emb`, e falha geral em `Memória O(n^2)`). Pequeno ASCII `O(n^2)` no 3º subtítulo. Excelente slide de backup para a defesa. |

---

## 4. Resumo das Decisões de Curadoria sobre o Acervo Existente

- **Reaproveitar diretamente (ou apenas exportar em SVG/paleta unificada):** `p3/07`, `p4/09`, `p6/06`, `p7/03`, `p8/04`, `p9/01`, `paper-rag.png` (recortado).
- **Reconstruir obrigatoriamente antes de entrar em qualquer slide:**
  1. `p6/04` (Horrível — colisão total de texto);
  2. `p5/02` (Ruim — pontas de seta escondidas atrás do nó `P3`);
  3. `p6/03` (Ruim — resíduos invisíveis e ticks 3D sobrepostos);
  4. `p6/01` (Médio — matrizes quadradas desproporcionais sem corte $k$);
  5. `p3/05` (Médio — 40% de vão branco ocioso e underscores literais);
  6. `p7/01` (Médio — colisão `D08/Q2` e ASCII `R^384`);
  7. `p8/03` (Bom — condensar 4 painéis em 1×2 de alto impacto + tipografia LaTeX);
  8. `p4/01`, `p4/02`, `p5/04`, `p6/05`, `p7/02`, `p9/02`, `p9/03`, `p9/04` (polimento editorial, notação matemática LaTeX e remoção de `snake_case`/ASCII).
- **Descartar / Substituir completamente:** `p4/08` (gradientes sintéticos), `p8/01` (substituir por TikZ), `google-search-explanation.webp`, `youtube-recommendations.png`, `nvidia-rag-ui.png`, `google-scholar-results.webp` (trocar por captura própria aderente ao tema).
