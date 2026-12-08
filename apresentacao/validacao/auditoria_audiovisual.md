# Auditoria Visual das Imagens (GEN-01–GEN-08) e dos Vídeos (FLOW-01–FLOW-04)

**Data da inspeção visual:** 2026-12-08  
**Identidade artística de referência:** Aquarela editorial científica sobre papel marfim (`#F6F5F0`–`#FAF8F4`), azul Prússia acinzentado (`#1B3A5C`), ocre/laranja queimado (`#C2591A`) e verde sálvia discreto (`#2D6A4F`).  
**Regra fundamental:** Nenhuma imagem gerada por IA é apresentada como dado ou resultado experimental.

---

## 1. Auditoria das Oito Ilustrações Editoriais (`GEN-01`–`GEN-08`)

Originais preservados integralmente em `apresentacao/assets/gerar/` (extensões originais `.webp` e `.jpeg`); versões PNG sem perda para compatibilidade direta com LaTeX (`pdflatex`) em `apresentacao/assets/aprovados/imagens/`.

| ID | Arquivo Original | Resolução / Razão | Identidade & Composição | Veredito | Restrição / Tratamento Aplicado |
|---|---|---|---|---|---|
| **GEN-01** | `gerar/GEN-01.webp` (`380 KB`) | `2048×1152` (`16:9`) | Aquarela arquitetônica excelente de biblioteca europeia clássica à direita sobre fundo marfim `#F6F5F0`. | **Aprovada com tratamento** | **Restrição confirmada:** 3 setas laranja estendem-se até `x ≈ 39%`, podendo invadir a área de título. Criada versão tratada `aprovados/imagens/GEN-01_capa_tratada.png` (`1024×1152`) recortando a biblioteca a partir de `x = 50%` com transição suave para `#F6F5F0` na borda esquerda, preservando o original intacto. Zero interferência no título do Slide 1. |
| **GEN-02** | `gerar/GEN-02.webp` (`503 KB`) | `2048×1152` (`16:9`) | Pesquisador diante de estantes claras em azul-ardósia com 3 pastas laranja queimado em destaque. | **Aprovada** | Pronta para Slide 2 e Seção 1 do Notebook 01. |
| **GEN-03** | `gerar/GEN-03.webp` (`214 KB`) | `2048×1152` (`16:9`) | Tríptico horizontal limpo: busca acadêmica, busca visual botânica/arquitetônica e recomendação em prateleira. Amplo espaço superior/inferior para legendas em LaTeX. | **Aprovada** | Pronta para Slide 3 e Seção 3 do Notebook 01. |
| **GEN-04** | `gerar/GEN-04.webp` (`247 KB`) | `2048×1152` (`16:9`) | Díptico horizontal impecável: mão escrevendo de memória à esquerda vs. consulta a 4 fontes abertas com grifos ocre e setas verdes à direita. | **Aprovada** | Integrada em tamanho protagonista no **Slide 4 piloto** e na Seção 2 do Notebook 01. |
| **GEN-05** | `gerar/GEN-05.webp` (`206 KB`) | `2048×1152` (`16:9`) | **Versão corrigida verificada:** documentos $\to$ matriz $\to$ vetores 3D no centro (Álgebra Linear), ligados a Probabilidade (sup. esq.), Grafos (inf. esq.), Geometria Vetorial (sup. dir.) e Otimização (inf. dir.). | **Aprovada** | Integrada no **Slide 5 piloto** com rótulos explícitos em LaTeX ao redor de cada área. |
| **GEN-06** | `gerar/GEN-06.jpeg` (`399 KB`) | `2048×1152` (`16:9`) | Fluxo tátil: 3 documentos $\to$ cartões agrupados por cor $\to$ pilhas verticais de contagem. | **Aprovada com restrição** | **Restrição confirmada visualmente:** a quantidade de cartões no centro (ex.: ~5 verdes, ~6 laranja, ~8 azuis) **não** coincide com as pilhas da direita (2, 4, 6). Uso **estritamente conceitual/metafórico**; exemplo numérico real calculado separadamente em LaTeX e código (Notebook 01, Seção 4). |
| **GEN-07** | `gerar/GEN-07.webp` (`209 KB`) | `2048×1152` (`16:9`) | Flor dália em escala de cinza com recorte laranja $\to$ grade de pixels ampliada (`~9×9`) $\to$ matriz entre colchetes azuis (`8×8`). | **Aprovada com restrição** | **Restrição confirmada visualmente:** dimensões e níveis de cinza entre grade e matriz não coincidem numericamente. Uso **estritamente como introdução conceitual** no **Slide 15 piloto** e Notebook 02, priorizando as reconstruções reais da P6 (`flower.jpg` CC0). |
| **GEN-08** | `gerar/GEN-08.webp` (`227 KB`) | `2048×1152` (`16:9`) | Cartografia topográfica em aquarela com 3 agrupamentos multimodais (botânica verde + pino de consulta ocre, arquitetura azul, mar cinza). | **Aprovada com restrição** | Metáfora visual de espaço semântico contínuo, **não** embeddings calculados reais (que são mostrados via `REC-10` e `REC-11`). |

---

## 2. Auditoria Técnica e Visual dos Quatro Vídeos (`FLOW-01`–`FLOW-04`)

Inspeção conduzida via `ffprobe`, análise de áudio `ffmpeg -af volumedetect`, extração de 5 quadros por vídeo (`apresentacao/assets/videos/quadros/`), folha de contato (`apresentacao/assets/videos/folha_contato_videos.png`) e inspeção visual direta dos quadros em alta resolução.

### 2.1. Metadados Técnicos (Originais vs. Otimizados)

| ID | Original (`videos/`) | Res. / FPS / Duração | Codec / Áudio Original | Versão Otimizada (`videos/otimizados/`) | Veredito |
|---|---|---|---|---|---|
| **FLOW-01** | `FLOW-01.mp4` (`2,10 MB`) | `1920×1080` (`16:9`), `24 fps`, `4,96 s` | H.264 High `yuv420p` + AAC 48 kHz (`max -26,0 dB`) | `FLOW-01_apresentacao.mp4` (`1,90 MB`, H.264 Main `yuv420p`, **sem áudio**) | **APROVADO** |
| **FLOW-02** | `FLOW-02.mp4` (`3,47 MB`) | `1920×1080` (`16:9`), `24 fps`, `4,96 s` | H.264 High `yuv420p` + AAC 48 kHz (`max -21,3 dB`) | `FLOW-02_apresentacao.mp4` (`3,12 MB`, H.264 Main `yuv420p`, **sem áudio**) | **APROVADO COM RESSALVA** |
| **FLOW-03** | `FLOW-03.mp4` (`2,73 MB`) | `1920×1080` (`16:9`), `24 fps`, `4,96 s` | H.264 High `yuv420p` + AAC 48 kHz (`max -13,1 dB`) | `FLOW-03_apresentacao.mp4` (`2,33 MB`, H.264 Main `yuv420p`, **sem áudio**) | **APROVADO** |
| **FLOW-04** | `FLOW-04.mp4` (`2,27 MB`) | `1280×720` (`16:9`), `24 fps`, `5,03 s` | H.264 High `yuv420p` + AAC 48 kHz (`max -11,6 dB`) | `FLOW-04_apresentacao.mp4` (`0,91 MB`, H.264 Main `yuv420p`, **sem áudio**) | **APROVADO (720p)** |

### 2.2. Achados Qualitativos da Inspeção Quadro a Quadro

1. **Remoção de áudio nas versões otimizadas:** todos os 4 originais possuem trilha de áudio ambiente AAC gerada pelo Google Flow (picos entre `-26 dB` e `-11,6 dB`), que interferiria na fala dos apresentadores. As versões em `otimizados/` preservam integralmente o conteúdo visual em H.264 Main Profile `yuv420p` **sem trilha de áudio**, mantendo os 4 arquivos originais intactos.
2. **FLOW-01 (Slide 2 — Biblioteca / RI):** continuidade visual excelente; três caixas-arquivo terracota deslizam para fora da estante azul-acinzentada sob luz natural. Zero artefatos perceptíveis. **Quadro de contingência:** `quadros/FLOW-01_f4.png`.
3. **FLOW-02 (Slide 4 — Consulta a fontes / RAG):** metáfora coerente com a paleta, porém **artefato visual identificado na inspeção**: entre `t ≈ 1,3 s` e `t ≈ 2,5 s`, aparecem **quatro mãos simultâneas** (duas mãos superiores abrindo os livros de referência e duas inferiores apontando/escrevendo), além de caligrafia sintética pseudolegível. A partir de `t ≈ 3,5 s` (`FLOW-02_f4.png` e `f5.png`), permanecem apenas duas mãos naturais consultando a fonte e escrevendo. **Recomendação:** usar apenas como vídeo complementar opcional no Slide 4 (mantendo `GEN-04` como protagonista estático) ou, caso o usuário deseje na próxima fase, recortar a segunda metade limpa (`2,8 s–4,96 s`) ou regenerar. **Quadro de contingência:** `quadros/FLOW-02_f4.png` (apenas 2 mãos).
4. **FLOW-03 (Slide 3 — Seleção de imagens semelhantes):** excelente continuidade visual; 4 fotografias de flores alinham-se ao centro enquanto fotografias de arquitetura e litoral se afastam para as bordas. **Quadro de contingência:** `quadros/FLOW-03_f4.png`.
5. **FLOW-04 (Slide 16 — Agrupamento semântico):** narrativa visual muito clara (cartões verdes, azuis e cinzas com fotografias formam 3 vizinhanças temáticas, e no quadro final um cartão ocre de consulta aproxima-se do grupo verde). Observação técnica: resolução nativa `1280×720` (HD 720p), menor que os 1080p dos demais, mas perfeitamente legível em projetor. **Quadro de contingência:** `quadros/FLOW-04_f5.png`.

### 2.3. Folha de Contato
- Localização: `apresentacao/assets/videos/folha_contato_videos.png` (4 linhas × 5 quadros temporais, inspecionada visualmente).
