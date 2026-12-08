# Storyboard Visual Completo (20 Slides) e Plano de Pré-Produção

**Projeto:** Recuperação da Informação — Álgebra Linear aplicada à Computação (IFCE)  
**Apresentadores:** Pedro Victor Holanda Cajazeiras e Iudison Marllow Lourenço Rodrigues  
**Duração-alvo:** 20 minutos (~1 minuto por slide)  
**Direção artística:** Atlas Científico Editorial — Defesa Europeia Contemporânea (ver [referencias_visuais.md](referencias_visuais.md))  
**Regra pedagógica inegociável:** *Nenhuma fórmula ou sigla (BoW, TF-IDF, SVD, LSI, RAG, NDCG) é introduzida antes de explicar, em linguagem humana e visual, qual problema concreto ela resolve.*

---

## 1. Arquitetura Narrativa da Apresentação (4 Atos)

1. **Ato I — Problema humano e motivação (Slides 1–5):** Do acervo documental real ao desafio de encontrar evidência útil; por que a IA moderna (RAG) depende de busca; onde a Álgebra Linear entra no mapa da Matemática.
2. **Ato II — Fundamentos geométricos e busca lexical (Slides 6–11):** Transformar texto em vetores, organizar coleções em matrizes, medir proximidade pelo ângulo (cosseno), executar em código real e corrigir palavras banais com transformações lineares (TF-IDF).
3. **Ato III — Estrutura global, redes e subespaços latentes (Slides 12–16):** Comparar todos os pares de uma vez (Gram), descobrir autoridade em grafos (autovetores e PageRank), comprimir e revelar estrutura oculta (SVD e LSI) e cruzar para o espaço semântico denso (embeddings).
4. **Ato IV — Síntese em IA moderna e evidência empírica (Slides 17–20):** Abrir a caixa-preta matemática do RAG, demonstrar o pipeline real com controle de evidência, apresentar resultados reprodutíveis da P9 (com vitórias, derrotas e custos) e fechar com referências verificáveis.

---

## 2. Planejamento Visual Detalhado dos 20 Slides

---

### Slide 1 — Capa
- **Problema anterior resolvido:** *1. Capa sem identidade* (substitui grade vazia com duas setas por peça autoral de peso editorial europeu).
- **Mensagem principal:** A Álgebra Linear é a arquitetura invisível que conecta bibliotecas clássicas, motores de busca e sistemas modernos de Inteligência Artificial.
- **Aplicação computacional:** Panorama completo: busca textual, recomendação, busca visual e sistemas RAG.
- **Conceito matemático:** Nenhum formalismo ainda — apenas sugestão visual sutil de ordenação vetorial e estrutura geométrica disciplinada.
- **Explicação necessária:** Abertura oral em 20–30 segundos situando a questão central do trabalho: *como transformar linguagem e conhecimento em geometria computável?*
- **Imagem principal:** `GEN-01` — Ilustração editorial autoral (estilo *Quanta Magazine* / gravura arquitetônica limpa sobre papel marfim `#FAF8F4`): arquitetura serena de estantes de biblioteca europeia convertendo-se sutilmente em linhas de perspectiva e vetores calibrados em azul Prússia e ocre, com ampla metade esquerda livre para tipografia em LaTeX.
- **Imagens secundárias:** Alternativa fotográfica real `PES-01` (fotografia arquitetônica de grande formato de biblioteca universitária europeia histórica em domínio público / CC-BY, caso se opte por fotografia real na capa em vez de ilustração).
- **Figuras científicas:** Nenhuma.
- **Diagramas:** Nenhum.
- **Possíveis animações:** Nenhuma (capa estática e sóbria, padrão defesa europeia).
- **Recursos já existentes:** Nenhum aproveitável (capas A-1/B-1/C-1 reprovadas).
- **Recursos faltantes:** `GEN-01` (**D — GERAR**, Prioridade Crítica) e opção alternativa `PES-01` (**C — PESQUISAR**, Prioridade Média).

---

### Slide 2 — O que é Recuperação da Informação?
- **Problema anterior resolvido:** *4. Ausência de contextualização* e *9. Ausência de narrativa visual*.
- **Mensagem principal:** Recuperação da Informação é o problema de selecionar e ordenar, em meio a uma coleção vasta e desestruturada, os poucos itens verdadeiramente úteis para uma necessidade humana.
- **Aplicação computacional:** Busca em acervos documentais, artigos científicos, bibliotecas digitais e repositórios corporativos.
- **Conceito matemático:** Nenhum símbolo ainda; prepara o terreno para a noção de *relevância* e *ordenação (ranking)*.
- **Explicação necessária:** Explicar a diferença entre *armazenar dados* (banco de dados exato por chave) e *recuperar informação relevante* (consulta ambígua, linguagem natural, resposta ordenada por grau de pertinência).
- **Imagem principal:** `GEN-02` — Ilustração editorial diurna mostrando um pesquisador diante de um grande acervo arquivístico claro em azul-ardósia, do qual apenas três documentos relevantes emergem destacados em ocre quente.
- **Imagens secundárias:** Nenhuma (evitar poluição).
- **Figuras científicas:** Nenhuma.
- **Diagramas:** Pequeno fluxo conceitual minimalista em LaTeX (`LAT-00` incorporado ao layout: *Necessidade de informação → Consulta → Coleção → Lista ordenada*).
- **Possíveis animações:** `FLOW-01` (**E — ANIMAR / Google Flow**): clipe curto de 5–6 s acompanhando um feixe de atenção que atravessa estantes/fichas claras enquanto poucos documentos relevantes se iluminam em ocre.
- **Recursos já existentes:** Nenhum.
- **Recursos faltantes:** `GEN-02` (**D — GERAR**, Alta), `FLOW-01` (**E — ANIMAR**, Média).

---

### Slide 3 — Aplicações reais
- **Problema anterior resolvido:** *2. Imagens pequenas* e *3. Aplicações superficiais* (substitui a grade 3×2 ilegível de 6 miniaturas por **3 casos reais grandes e nítidos**, cada um ligado a uma tarefa computacional observável).
- **Mensagem principal:** Do artigo acadêmico à fotografia semelhante e à recomendação de conteúdo, diferentes produtos digitais resolvem variações do mesmo problema de comparação e ordenação.
- **Aplicação computacional:** (1) Busca científica (Google Scholar / arXiv); (2) Busca visual multimodal (busca por fotografia refinada por texto); (3) Sistemas de recomendação (catálogo item-item).
- **Conceito matemático:** Nenhum formalismo pesado ainda — apenas o elo intuitivo de que todos esses sistemas precisam *medir semelhança* entre consulta/usuário e itens.
- **Explicação necessária:** Deixar transparente que produtos reais combinam múltiplos sinais (texto, cliques, redes neurais), mas compartilham a espinha dorsal geométrica que será demonstrada ao longo da apresentação.
- **Imagem principal:** Composição editorial limpa de **3 grandes evidências visuais** (em vez de 6 minúsculas):
  1. `PES-02` — Captura própria em alta resolução de busca acadêmica sobre *"Information Retrieval Linear Algebra"* no Google Scholar ou arXiv (substitui `google-scholar-results.webp` sobre "cancer" e resolve direitos);
  2. `PES-03` — Recorte curatorial em 3 telas de busca visual multimodal (ou captura própria verificável / conjunto fotográfico CC0, substituindo o uso bruto de `google-lens-multisearch.webp` sem licença aberta);
  3. `REU-P4-09` (`figuras/p4/09_aplicacao_recomendacao_itens.png`, **A — REAPROVEITAR** ou versão polida) — ou `GEN-03` (ilustração editorial humana integrando os três usos cotidianos de busca se se preferir zero capturas de marcas proprietárias).
- **Imagens secundárias:** `GEN-03` como opção editorial livre de marcas comerciais.
- **Figuras científicas:** `REU-P4-09` (opcionalmente reservada ao Slide 12 para não repetir).
- **Diagramas:** Nenhum.
- **Possíveis animações:** `FLOW-03` (**E — ANIMAR / Google Flow**): seleção fluida de fotografias reais semelhantes sobre uma mesa luminosa (5–6 s).
- **Recursos já existentes:** `EX-CAP-02`, `EX-CAP-03` (médios, sem licença aberta); `EX-CAP-01`, `EX-CAP-04`, `EX-CAP-05` (**descartados**).
- **Recursos faltantes:** `PES-02` (**C — PESQUISAR**, Alta), `PES-03` (**C — PESQUISAR**, Alta), `GEN-03` (**D — GERAR**, Média), `FLOW-03` (**E — ANIMAR**, Baixa).

---

### Slide 4 — O que é RAG?
- **Problema anterior resolvido:** *5. RAG mal explicado* e *7. Fórmulas sem motivação* (explica o propósito humano do RAG no início da palestra, *antes* da álgebra linear pesada, para dar destino narrativo a toda a apresentação!).
- **Mensagem principal:** Geração Aumentada por Recuperação (**RAG**) significa fazer o modelo de linguagem *consultar fontes confiáveis antes de responder*, em vez de depender apenas da memória treinada.
- **Aplicação computacional:** Assistentes documentais auditáveis sobre regulamentos, artigos técnicos e bases privadas.
- **Conceito matemático:** Nenhum ainda — explica-se primeiro o significado da sigla (*Retrieval-Augmented Generation*) e o papel da etapa de **Recuperação** (onde vive a Álgebra Linear).
- **Explicação necessária:** Contrastar diretamente *responder só de memória* (risco de informação desatualizada ou alucinação) com *buscar trechos relevantes na base → ler a evidência → redigir resposta fundamentada com citação*.
- **Imagem principal:** `GEN-04` — Ilustração editorial em díptico horizontal sobre papel marfim: à esquerda, resposta isolada "de memória" com traços incompletos/nebulosos; à direita, mesa clara de pesquisa onde páginas exatas de dossiês abertos são consultadas com marcadores ocre para compor uma resposta precisa e ligada às fontes.
- **Imagens secundárias:** `REU-CAP-02` (`apresentacao/assets/capturas/paper-rag.png`, **A — REAPROVEITAR com recorte editorial limpo** da metade superior: título, autores e *Abstract* de Lewis et al., 2020 — *arXiv:2005.11401* — em tamanho legível, com crédito completo).
- **Figuras científicas:** Nenhuma ainda (o pipeline técnico fica para os Slides 17 e 18).
- **Diagramas:** Nenhum.
- **Possíveis animações:** `FLOW-02` (**E — ANIMAR / Google Flow**): assistente/pesquisador recebe pergunta, consulta páginas grifadas em ocre de um arquivo aberto e redige resposta ancorada nas fontes (6–8 s).
- **Recursos já existentes:** `EX-CAP-06` (`paper-rag.png` — Bom, precisa apenas de recorte limpo).
- **Recursos faltantes:** `GEN-04` (**D — GERAR**, Crítica), `FLOW-02` (**E — ANIMAR**, Alta).

---

### Slide 5 — Áreas da Matemática envolvidas
- **Problema anterior resolvido:** *4. Ausência de contextualização* e *9. Ausência de narrativa visual*.
- **Mensagem principal:** A Recuperação da Informação integra várias áreas da Matemática, mas a **Álgebra Linear** funciona como a linguagem estrutural que representa, compara e transforma os dados.
- **Aplicação computacional:** Visão sistêmica de um motor de busca / sistema RAG completo.
- **Conceito matemático:** Conexão explícita entre **Álgebra Linear** (vetores, matrizes, projeções, autovalores, SVD), **Estatística e Probabilidade** (frequências, TF-IDF, cadeias de Markov no PageRank), **Teoria dos Grafos** (links da Web), **Teoria da Informação** (entropia/IDF) e **Cálculo/Otimização** (treino de embeddings neurais e avaliação).
- **Explicação necessária:** Explicar por que escolhemos seguir o fio condutor da Álgebra Linear do início ao fim da apresentação (mapa de navegação dos próximos 14 slides).
- **Imagem principal:** `LAT-01` — Diagrama estrutural vetorial em **TikZ/LaTeX**: mapa limpo e hierárquico com a Álgebra Linear como eixo central articulando as 4 áreas irmãs e indicando em qual etapa da busca cada uma atua (sem ruído visual).
- **Imagens secundárias:** `GEN-05` (opcional — vinheta editorial discreta em margem lateral representando instrumentos clássicos de geometria e caderno de pesquisa sobre papel claro, apenas se houver espaço confortável).
- **Figuras científicas:** Nenhuma.
- **Diagramas:** `LAT-01` (**F — LATEX / TikZ**, Alta).
- **Possíveis animações:** Revelação progressiva em overlays Beamer (`\pause`) destacando primeiro as 4 áreas periféricas e depois acendendo o núcleo de Álgebra Linear.
- **Recursos já existentes:** Nenhum.
- **Recursos faltantes:** `LAT-01` (**F — LATEX**, Alta), `GEN-05` (**D — GERAR**, Baixa / opcional).

---

### Slide 6 — Representação vetorial e Bag of Words
- **Problema anterior resolvido:** *7. Fórmulas sem motivação* e lacuna visual de P1/P2.
- **Mensagem principal:** Para que o computador compare textos com geometria, traduzimos cada documento em um vetor numérico contando quantas vezes cada palavra do vocabulário aparece (*Bag of Words* — "saco de palavras").
- **Aplicação computacional:** Indexação lexical inicial de documentos e consultas.
- **Conceito matemático:** Vocabulário ordenado de $m$ termos; cada documento vira um vetor-coluna $\mathbf{d}_j \in \mathbb{R}^m$ (com entradas não negativas) e a consulta vira $\mathbf{q} \in \mathbb{R}^m$ na mesma base. Explicar explicitamente a convenção: a ordem das palavras é descartada no modelo *Bag of Words*.
- **Explicação necessária:** Mostrar primeiro os 3 documentos reais da P1 (`D1: matemática×3, computação×2`; `D2: matemática×1, computação×2`; `D3: futebol×4`) e a consulta `q: "matemática computação"`, motivando o nome *Bag of Words* antes de escrever $\mathbf{d}_1 = (2, 0, 3)^T$.
- **Imagem principal:** `GEN-06` — Ilustração editorial didática sobre papel marfim: frases impressas em tiras de papel sendo decompostas em fichas de palavras organizadas por gavetas/colunas de contagem (metáfora visual tátil de *Bag of Words*, sem fórmulas na arte).
- **Imagens secundárias:** Nenhuma.
- **Figuras científicas:** Nenhuma.
- **Diagramas:** `LAT-02` (**F — LATEX**) — Bloco determinístico exibindo a passagem exata texto → vocabulário `[computação, futebol, matemática]` → vetores $\mathbf{d}_1=(2,0,3)^T$, $\mathbf{d}_2=(2,0,1)^T$, $\mathbf{d}_3=(0,4,0)^T$, $\mathbf{q}=(1,0,1)^T$.
- **Possíveis animações:** `MAN-01` (**E — ANIMAR / Manim**): palavras saindo das frases, caindo nas posições do vocabulário e erguendo o vetor $\mathbf{d}_1$ em $\mathbb{R}^3$.
- **Recursos já existentes:** Nenhum salvo em `figuras/` (dados exatos em `notebooks/01_busca_vetorial.ipynb`).
- **Recursos faltantes:** `GEN-06` (**D — GERAR**, Alta), `LAT-02` (**F — LATEX**, Crítica), `MAN-01` (**E — ANIMAR**, Média).

---

### Slide 7 — Matrizes termo-documento
- **Problema anterior resolvido:** *7. Fórmulas sem motivação* e *8. Gráficos ilegíveis*.
- **Mensagem principal:** Empilhar todos os vetores de documentos lado a lado produz a **matriz termo-documento** $A \in \mathbb{R}^{m \times n}$, onde toda a coleção passa a existir como um único objeto algébrico.
- **Aplicação computacional:** Representação matricial de índices invertidos e corpora de larga escala (esparsidade real: quase todas as entradas são zero).
- **Conceito matemático:** Matriz $A \in \mathbb{R}^{m\times n}$ (linhas = $m$ termos; colunas = $n$ documentos), entrada $A_{ij}$ = frequência do termo $i$ no documento $j$; consulta $\mathbf{q} \in \mathbb{R}^m$ alinhada às mesmas linhas.
- **Explicação necessária:** Esclarecer a convenção adotada em todo o projeto (documentos nas colunas) e destacar por que matrizes reais têm dezenas de milhares de termos e mais de 99% de zeros.
- **Imagem principal:** `REC-02` (**B — RECONSTRUIR** a partir de `figuras/p4/01_matriz_termo_documento.png` e `figuras/p3/01_matriz_frequencias.png`): matriz termo-documento $A$ em alta resolução vetorial com paleta editorial Azul Prússia, mostrando o vetor-consulta $\mathbf{q}$ em ocre ao lado na mesma ordem de linhas.
- **Imagens secundárias:** Nenhuma.
- **Figuras científicas:** `REC-02`.
- **Diagramas:** `LAT-03` (**F — LATEX**): anotação algébrica $A = [\mathbf{d}_1 \;\; \mathbf{d}_2 \;\; \mathbf{d}_3] \in \mathbb{R}^{m\times n}$ com chaves identificando dimensões e significado de $A_{ij}$.
- **Possíveis animações:** Destaque sequencial (overlays LaTeX) de uma linha (distribuição de um termo) vs. uma coluna (perfil de um documento).
- **Recursos já existentes:** `EX-P4-01` (`figuras/p4/01_matriz_termo_documento.png` — Bom, 891×629, precisa unificação/ampliação) e `EX-P3-01`.
- **Recursos faltantes:** `REC-02` (**B — RECONSTRUIR**, Alta), `LAT-03` (**F — LATEX**, Alta).

---

### Slide 8 — Produto escalar
- **Problema anterior resolvido:** *7. Fórmulas sem motivação* (mostra primeiro *por que* o produto escalar mede coincidência de termos e *onde ele falha* com documentos longos!).
- **Mensagem principal:** O produto escalar soma as coincidências ponderadas entre consulta e documento — mas favorece injustamente documentos mais longos que apenas repetem palavras.
- **Aplicação computacional:** Pontuação bruta de correspondência (*matching*) entre consulta e coleção via $A^T\mathbf{q}$ em uma única operação matricial.
- **Conceito matemático:** $\mathbf{q}^T \mathbf{d} = \sum_{i=1}^{m} q_i d_i = \|\mathbf{q}\|_2 \|\mathbf{d}\|_2 \cos\theta$. Exemplo exato da P1: $\mathbf{q}^T\mathbf{d}_1 = 1\cdot 2 + 0\cdot 0 + 1\cdot 3 = 5$, enquanto duplicar o documento ($2\mathbf{d}_1$) dobra o escore para $10$ sem alterar o assunto!
- **Explicação necessária:** Conectar o cálculo termo a termo (álgebra) à projeção geométrica e usar o contraexemplo $2\mathbf{d}_1$ para criar a necessidade natural da normalização no Slide 9.
- **Imagem principal:** `LAT-04` (**F — LATEX / TikZ**): figura geométrica de alta precisão no plano $x_1\text{–}x_3$ mostrando $\mathbf{q}=(1,0,1)^T$, $\mathbf{d}_1=(2,0,3)^T$, a projeção ortogonal sobre $\mathbf{q}$, e o vetor duplicado $2\mathbf{d}_1$ dobrando o produto escalar ($5 \to 10$) na mesma direção.
- **Imagens secundárias:** Nenhuma.
- **Figuras científicas:** `LAT-04`.
- **Diagramas:** `LAT-04` (mesmo objeto geométrico-algébrico integrado).
- **Possíveis animações:** `MAN-02` (**E — ANIMAR / Manim**): projeção de $\mathbf{d}_1$ sobre $\mathbf{q}$ e estiramento $\mathbf{d}_1 \to 2\mathbf{d}_1$ fazendo o escore saltar de 5 para 10 enquanto o ângulo permanece imóvel.
- **Recursos já existentes:** Nenhum em `figuras/` (cálculo verificado em `notebooks/01_busca_vetorial.ipynb`).
- **Recursos faltantes:** `LAT-04` (**F — LATEX**, Crítica), `MAN-02` (**E — ANIMAR**, Alta).

---

### Slide 9 — Similaridade do cosseno
- **Problema anterior resolvido:** *7. Fórmulas sem motivação* e *8. Gráficos ilegíveis*.
- **Mensagem principal:** Ao dividir cada vetor pela sua norma euclidiana, comparamos apenas a **direção temática** ($\cos\theta$), eliminando o viés de tamanho do documento.
- **Aplicação computacional:** Medida-padrão de similaridade em busca vetorial clássica, bancos vetoriais modernos e recuperação em RAG.
- **Conceito matemático:** Norma $\|\mathbf{d}\|_2 = \sqrt{\mathbf{d}^T\mathbf{d}}$; vetores unitários $\hat{\mathbf{q}}=\mathbf{q}/\|\mathbf{q}\|_2$ e $\hat{\mathbf{d}}=\mathbf{d}/\|\mathbf{d}\|_2$; $\operatorname{sim}(\mathbf{q},\mathbf{d}) = \hat{\mathbf{q}}^T\hat{\mathbf{d}} = \cos\theta$. Valores exatos da P1: $\operatorname{sim}(\mathbf{q},\mathbf{d}_1) = 5/\sqrt{26} \approx 0{,}9806$ ($\theta \approx 11{,}3^\circ$); $\operatorname{sim}(\mathbf{q},\mathbf{d}_2) = 3/\sqrt{10} \approx 0{,}9487$; $\operatorname{sim}(\mathbf{q},\mathbf{d}_3) = 0$ ($\theta = 90^\circ$). Observação rigorosa: para frequências não negativas, $\theta \in [0^\circ, 90^\circ]$ e $\cos\theta \in [0,1]$; valores negativos só surgem em vetores reais genéricos (como embeddings).
- **Explicação necessária:** Explicar o significado geométrico de $1$ (mesma direção), $0$ (ortogonais, nenhum termo em comum) e por que $\mathbf{d}_1$ e $2\mathbf{d}_1$ colapsam no mesmo ponto da circunferência unitária.
- **Imagem principal:** `LAT-05` (**F — LATEX / TikZ**): diagrama geométrico claro no primeiro quadrante com arco de circunferência unitária, mostrando $\mathbf{d}_1$ e $2\mathbf{d}_1$ convergindo para o mesmo $\hat{\mathbf{d}}_1$, o ângulo nítido $\theta \approx 11{,}3^\circ$ até $\hat{\mathbf{q}}$, e o eixo ortogonal de $\mathbf{d}_3$ ($90^\circ$).
- **Imagens secundárias:** Nenhuma (o slide A-3 anterior poluía o canto com uma miniatura ilegível do Google Lens; removida!).
- **Figuras científicas:** `LAT-05`.
- **Diagramas:** `LAT-05`.
- **Possíveis animações:** `MAN-03` (**E — ANIMAR / Manim**): vetores $\mathbf{q}$, $\mathbf{d}_1$ e $2\mathbf{d}_1$ deslizando suavemente sobre seus raios até tocar o círculo unitário, congelando o ângulo $\theta$.
- **Recursos já existentes:** Nenhum em `figuras/` (fórmula/geometria conferida em `notebooks/01_busca_vetorial.ipynb`).
- **Recursos faltantes:** `LAT-05` (**F — LATEX**, Crítica), `MAN-03` (**E — ANIMAR**, Alta).

---

### Slide 10 — Demonstração computacional
- **Problema anterior resolvido:** *3. Aplicações superficiais* e *8. Gráficos ilegíveis*.
- **Mensagem principal:** Com apenas operações matriciais elementares em NumPy — sem bibliotecas prontas de busca — saímos de texto bruto até um ranking auditável em frações de milissegundo.
- **Aplicação computacional:** Motor de busca vetorial autoral implementado em `src/vetores.py` e executado em `notebooks/01_busca_vetorial.ipynb`.
- **Conceito matemático:** Consolidação computacional de $A$, normas das colunas, produto matriz-vetor $\hat{A}^T \hat{\mathbf{q}}$ e ordenação decrescente dos escores.
- **Explicação necessária:** Mostrar o código essencial (6–8 linhas limpas de NumPy) em paralelo com a saída real verificada: consulta `"matemática computação"` → `#1 D1 (0,9806)`, `#2 D2 (0,9487)`, `#3 D3 (0,0000 — excluído)`.
- **Imagem principal:** `REC-03` (**B — RECONSTRUIR / Python editorial**): painel visual limpo de duas colunas em fundo claro — à esquerda, fluxo real de entrada/saída de `notebooks/01_busca_vetorial.ipynb`; à direita, gráfico de barras limpo do ranking final (`D1: 0,9806`, `D2: 0,9487`, `D3: 0,0000`) com destaque da ortogonalidade de D3.
- **Imagens secundárias:** `PES-04` (opcional: captura direta em alta resolução do notebook real rodando em tema claro no momento da produção, como prova de execução reprodutível).
- **Figuras científicas:** `REC-03`.
- **Diagramas:** Bloco de código sintaticamente limpo em LaTeX (`listings`/`minted`) com 6 linhas exatas de `src/vetores.py`.
- **Possíveis animações:** Revelação passo a passo (entrada → matriz → vetor de escores → ranking).
- **Recursos já existentes:** Código real auditado e testado em `src/vetores.py` e `notebooks/01_busca_vetorial.ipynb` (sem figura salva).
- **Recursos faltantes:** `REC-03` (**B — RECONSTRUIR**, Alta), `PES-04` (**C — PESQUISAR / Captura própria**, Baixa).

---

### Slide 11 — TF-IDF e transformações lineares
- **Problema anterior resolvido:** *7. Fórmulas sem motivação* e *8. Gráficos ilegíveis* (`p3/05` tinha 40% de espaço vazio desperdiçado).
- **Mensagem principal:** Nem toda palavra tem o mesmo valor informativo; ponderar termos raros (**TF-IDF**) equivale a aplicar uma **transformação linear diagonal** que estica os eixos discriminativos e muda os ângulos entre vetores.
- **Aplicação computacional:** Correção de dominância de palavras genéricas em motores de busca (ex.: na consulta `"dados rede"`, o documento focado em `"rede protocolo"` ultrapassa o documento que apenas repete `"dados dados dados"`).
- **Conceito matemático:** Explicar primeiro o significado da sigla (*Term Frequency – Inverse Document Frequency*), depois a álgebra: matriz diagonal $D_{\mathrm{IDF}} = \operatorname{diag}(w_1,\dots,w_m)$ com $w_i = 1 + \ln\!\left(\frac{n+1}{\mathrm{df}_i+1}\right) \ge 1$; transformação $B = D_{\mathrm{IDF}} A$ e $T(\mathbf{q}) = D_{\mathrm{IDF}}\mathbf{q}$. Propriedades lineares: invertível ($\det D_{\mathrm{IDF}} > 0$), $\ker(D_{\mathrm{IDF}}) = \{\mathbf{0}\}$, preserva posto, mas **não preserva ângulos** — é exatamente isso que corrige o ranking!
- **Explicação necessária:** Ligar visualmente o estiramento do eixo do termo raro ($w_2 = 2{,}5$) à queda do ângulo de $d_b$ ($31{,}0^\circ \to 16{,}1^\circ$) e à inversão real do ranking (`D2` sobe de 2º para 1º lugar).
- **Imagem principal:** `REC-04` (**B — RECONSTRUIR** a partir de `figuras/p3/05_vetores_antes_depois_diagonal.png`): versão editorial equilibrada lado a lado sem o vão branco ocioso, com notação $d_a, d_b$, arcos de ângulo desenhados e seta central $D = \operatorname{diag}(1{,}0;\; 2{,}5)$.
- **Imagens secundárias:** `REU-P3-07` (`figuras/p3/07_comparacao_rankings_bow_tfidf.png`, **A — REAPROVEITAR** — Ótimo, via `.svg` ou paleta unificada) provando a inversão prática `D2 (0,596) > D1 (0,538)`.
- **Figuras científicas:** `REC-04` + `REU-P3-07`.
- **Diagramas:** `LAT-06` (**F — LATEX**): equação enxuta $B = D_{\mathrm{IDF}} A$ e propriedades de $D_{\mathrm{IDF}}$.
- **Possíveis animações:** `MAN-04` (**E — ANIMAR / Manim**): malha 2D esticando verticalmente por fator $2{,}5$ enquanto o vetor de consulta $\mathbf{q}$ "fecha" o ângulo sobre $d_b$ e "abre" sobre $d_a$.
- **Recursos já existentes:** `EX-P3-05` (Médio — reconstruir), `EX-P3-07` (Ótimo — reaproveitar), `EX-P3-02`/`03`/`04`/`06` (apoio/apêndice).
- **Recursos faltantes:** `REC-04` (**B — RECONSTRUIR**, Crítica), `LAT-06` (**F — LATEX**, Média), `MAN-04` (**E — ANIMAR**, Alta).

---

### Slide 12 — Matrizes de Gram
- **Problema anterior resolvido:** *3. Aplicações superficiais* e *7. Fórmulas sem motivação*.
- **Mensagem principal:** Multiplicar $A^T A$ calcula **todos os produtos internos entre todos os pares de documentos de uma só vez** — a base matemática para "documentos relacionados" e sistemas de recomendação item-item.
- **Aplicação computacional:** Recomendação colaborativa item-item (*"quem gostou de Álgebra também estudou Cálculo Numérico"*) e detecção de documentos duplicados/redundantes.
- **Conceito matemático:** Matriz de Gram $G = A^T A \in \mathbb{R}^{n\times n}$ ($G_{ij} = \mathbf{d}_i^T \mathbf{d}_j$): simétrica ($G^T=G$), semidefinida positiva ($\mathbf{x}^T G \mathbf{x} = \|A\mathbf{x}\|_2^2 \ge 0$), $\operatorname{posto}(G)=\operatorname{posto}(A)$. Versão normalizada $C = \hat{A}^T\hat{A}$ contém diretamente todos os cossenos! Nota honesta de engenharia: custo $O(n^2)$ em memória (ex.: 80 GB para $n=100\,000$), razão pela qual consultas individuais usam $A^T\mathbf{q}$ em $O(n)$.
- **Explicação necessária:** Explicar primeiro o problema de recomendar itens parecidos entre si sem rodar $n$ buscas separadas, depois revelar $G = A^T A$ e $C = \hat{A}^T\hat{A}$.
- **Imagem principal:** `REC-05` (**B — RECONSTRUIR** a partir de `figuras/p4/02_multiplicacao_AT_A.png` + `figuras/p4/04_similaridade_normalizada.png`): multiplicação visual com símbolos $\times$ e $=$ nítidos destacando $G_{12} = G_{21} = 7$ e a matriz de cossenos $C = \hat{A}^T\hat{A}$.
- **Imagens secundárias:** `REU-P4-09` (`figuras/p4/09_aplicacao_recomendacao_itens.png`, **A — REAPROVEITAR** — recomendação item-item $C_R = \hat{R}^T\hat{R}$: `Álgebra/Cálc. Num. = 0,97`, `Redes/Segurança = 0,98`).
- **Figuras científicas:** `REC-05` + `REU-P4-09` (e `EX-P4-10` / `EX-P4-06` no apêndice para perguntas sobre escalabilidade e dependência linear).
- **Diagramas:** Equação em LaTeX destacando simetria e semidefinição positiva.
- **Possíveis animações:** Overlays destacando a linha $i$ de $A^T$, a coluna $j$ de $A$ e o bloco simétrico em $G$.
- **Recursos já existentes:** `EX-P4-02` (Bom — reconstruir com operadores), `EX-P4-09` (Bom — reaproveitar), `EX-P4-04`/`06`/`10` (apoio).
- **Recursos faltantes:** `REC-05` (**B — RECONSTRUIR**, Alta).

---

### Slide 13 — Autovalores, autovetores e PageRank
- **Problema anterior resolvido:** *8. Gráficos ilegíveis* (`p5/02` escondia as pontas das setas atrás do nó `P3` e `p5/04` trocava a cor de `P3` de verde para laranja!).
- **Mensagem principal:** Na Web, relevância não depende só das palavras de uma página, mas de **quem aponta para ela**; o ranking de autoridade (PageRank) é o **autovetor dominante** ($\lambda = 1$) da matriz de transição do grafo.
- **Aplicação computacional:** Ordenação de páginas Web por autoridade estrutural (algoritmo clássico de Brin & Page, 1998) e redes de citações acadêmicas.
- **Conceito matemático:** Explicar primeiro o "navegador aleatório" clicando em links com probabilidade $\alpha = 0{,}85$ e saltando aleatoriamente com $1-\alpha = 0{,}15$ (resolvendo páginas sem saída — *dangling nodes* como `P6*`). Só então apresentar a matriz Google $M = \alpha P + (1-\alpha)\mathbf{v}\mathbf{1}^T$, o problema de autovetor $M\mathbf{r} = 1\cdot\mathbf{r}$ e a iteração de potência $\mathbf{r}^{(k+1)} = M\mathbf{r}^{(k)}$ convergindo em 34 iterações para `P3 = 0,3356`.
- **Explicação necessária:** Deixar claro que autovetores representam direções estáveis sob uma transformação linear — aqui, a distribuição de probabilidade que não muda mais após um novo clique.
- **Imagem principal:** `REC-06` (**B — RECONSTRUIR**, Prioridade Crítica — reconstrução unificada de `figuras/p5/02_grafo_paginas_pagerank.png` + `figuras/p5/04_evolucao_e_ranking_pagerank.png`): grafo de 6 páginas com **todas as pontas de seta perfeitamente visíveis fora da borda de `P3`** + painel de convergência e ranking com **`P3` consistentemente em ocre** nos dois painéis!
- **Imagens secundárias:** Nenhuma no slide principal (`EX-P5-01`, `EX-P5-03` e `EX-P5-05` ficam como apêndice de arguição para Teorema Espectral, matriz $M$ completa e efeito de $\alpha$).
- **Figuras científicas:** `REC-06`.
- **Diagramas:** `LAT-07` (**F — LATEX**): equação enxuta $M\mathbf{r} = \mathbf{r}$ e definição de $M = \alpha P + (1-\alpha)\mathbf{v}\mathbf{1}^T$.
- **Possíveis animações:** `MAN-05` (**E — ANIMAR / Manim**): pulsos de probabilidade circulando pelas arestas do grafo de 6 nós a cada passo $k=0,1,2,\dots$, fazendo os raios dos nós pulsarem e convergirem até `P3 = 0,336`.
- **Recursos já existentes:** `EX-P5-02` (Ruim — reconstrução obrigatória), `EX-P5-04` (Bom — harmonizar cor de `P3`), `EX-P5-01`/`03`/`05` (Bom — apêndice).
- **Recursos faltantes:** `REC-06` (**B — RECONSTRUIR**, Crítica), `LAT-07` (**F — LATEX**, Média), `MAN-05` (**E — ANIMAR**, Alta).

---

### Slide 14 — Decomposição SVD
- **Problema anterior resolvido:** *6. SVD mal demonstrada* (`p6/01` desenhava matrizes retangulares como 4 quadrados iguais sem corte $k$, e `p6/03` tinha resíduos invisíveis!).
- **Mensagem principal:** A Decomposição em Valores Singulares (**SVD**) fatora qualquer matriz retangular em três peças ortogonais e ordenadas por importância, revelando a **melhor aproximação possível de baixa dimensão**.
- **Aplicação computacional:** Redução de dimensionalidade, filtragem de ruído, compressão de dados e descoberta de fatores latentes em coleções textuais e visuais.
- **Conceito matemático:** Explicar antes da sigla (*Singular Value Decomposition*) a pergunta intuitiva: *"como resumir uma matriz grande preservando o essencial?"*. Fatoração $A = U\Sigma V^T$ ($U$ ortonormal de termos/linhas, $\Sigma$ diagonal com $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, $V^T$ ortonormal de documentos/colunas) e truncamento ótimo de posto $k$: $A_k = U_k \Sigma_k V_k^T$ (Teorema de Eckart–Young–Mirsky minimizando $\|A - A_k\|_F$).
- **Explicação necessária:** Conectar o tamanho dos valores singulares $\sigma_i$ à energia preservada e explicar por que descartar valores pequenos remove ruído sem destruir a estrutura dominante (lembrando com rigor que energia espectral $R_k$ não garante automaticamente "porcentagem de significado").
- **Imagem principal:** `REC-07` (**B — RECONSTRUIR**, Prioridade Crítica — reconstrução de `figuras/p6/01_decomposicao_svd_visual.png`): diagrama matricial **proporcional às dimensões reais** ($m\times n = m\times r \cdot r\times r \cdot r\times n$), com operadores `=`, `×`, faixa destacada em ocre indicando o truncamento $U_k, \Sigma_k, V_k^T$ e área descartada acinzentada.
- **Imagens secundárias:** `REC-08` (**B — RECONSTRUIR** a partir de `figuras/p6/02_valores_singulares_energia_erro.png` — versão limpa 1×2 com barras $\sigma_i$ + curva de energia/erro Frobenius; e correção opcional de `p6/03_projecao_3d_para_2d.png` com plano 2D translúcido e segmentos ortogonais visíveis para o apêndice ou complemento).
- **Figuras científicas:** `REC-07` + `REC-08`.
- **Diagramas:** `LAT-08` (**F — LATEX**): $A = U\Sigma V^T \approx U_k\Sigma_k V_k^T$ com anotações coloridas por bloco.
- **Possíveis animações:** `MAN-06` (**E — ANIMAR / Manim**): círculo unitário/esfera sofrendo $V^T$ (rotação), $\Sigma$ (alongamento pelos eixos principais $\sigma_1, \sigma_2, \sigma_3$) e $U$ (rotação final), seguido pelo colapso ortogonal da dimensão menor.
- **Recursos já existentes:** `EX-P6-01` (Médio — reconstrução crítica), `EX-P6-02` (Bom — condensar), `EX-P6-03` (Ruim — reconstruir para apêndice/suporte).
- **Recursos faltantes:** `REC-07` (**B — RECONSTRUIR**, Crítica), `REC-08` (**B — RECONSTRUIR**, Alta), `LAT-08` (**F — LATEX**, Alta), `MAN-06` (**E — ANIMAR**, Crítica).

---

### Slide 15 — Aplicações computacionais da SVD
- **Problema anterior resolvido:** *6. SVD mal demonstrada* e *2. Imagens pequenas* (dá largura protagonista real à fotografia da dália em `p6/06`!).
- **Mensagem principal:** O mesmo truncamento $A_k = U_k \Sigma_k V_k^T$ comprime fotografias preservando formas com uma fração dos parâmetros e revela conexões ocultas entre sinônimos em coleções de texto.
- **Aplicação computacional:** (1) Aproximação de posto baixo em fotografia real (CC0 `flower.jpg`, $214\times 320 = 68\,480$ parâmetros); (2) Recuperação por tópicos latentes quando consulta e documento usam sinônimos diferentes (`"automóvel"` recuperando documento com `"carro motor estrada"`).
- **Conceito matemático:** Economia de parâmetros $k(h + w + 1)$ vs. erro relativo de Frobenius $\|A - A_k\|_F / \|A\|_F$ (ex.: $k=20$ usa $15{,}6\%$ dos parâmetros teóricos com erro $12{,}4\%$; $k=50$ usa $39{,}1\%$ com erro $6{,}1\%$), deixando claro que redução teórica de parâmetros não equivale diretamente a JPEG/PNG.
- **Explicação necessária:** Usar a fotografia da dália como prova visual irrefutável de como os primeiros valores singulares capturam a estrutura global, enquanto os últimos carregam textura fina/ruído; fazer a ponte direta para documentos no painel inferior/lateral.
- **Imagem principal:** `REU-P6-06` (`figuras/p6/06_compressao_imagem_svd.png`, **A — REAPROVEITAR** — Ótimo! Exibir em largura quase total do slide para que o auditório veja cada pétala se formando de $k=5$ até $k=100$).
- **Imagens secundárias:** `REC-09` (**B — RECONSTRUIR** a partir de `figuras/p6/05_comparacao_rankings_bow_tfidf_lsi.png`, eliminando os 60% vazios à direita para destacar nitidamente `"automóvel"` → `D1 ('carro...')` recuperado apenas via LSI!) e `GEN-07` (**D — GERAR**, opcional/apoio editorial: ilustração estilo atlas científico conectando decomposição em camadas visuais e tópicos latentes).
- **Figuras científicas:** `REU-P6-06` + `REC-09`.
- **Diagramas:** Nenhum.
- **Possíveis animações:** Transição progressiva $k=5 \to 20 \to 50 \to 100$ (em overlays Beamer usando quadros individuais recortados da mesma execução real da P6).
- **Recursos já existentes:** `EX-P6-06` (Ótimo — reaproveitar!), `EX-P6-05` (Médio — reconstruir focado).
- **Recursos faltantes:** `REC-09` (**B — RECONSTRUIR**, Média), `GEN-07` (**D — GERAR**, Baixa / opcional).

---

### Slide 16 — LSI, embeddings e busca semântica
- **Problema anterior resolvido:** *8. Gráficos ilegíveis* (substitui `p6/04` Horrível e corrige `p7/01` e `p7/02`) e *3. Aplicações superficiais* (traz honestidade científica sobre limites de embeddings).
- **Mensagem principal:** Projetar textos em espaços densos — primeiro via **LSI** (linear, por coocorrência na coleção) e depois via **embeddings neurais** (pré-treinados em $\mathbb{R}^{384}$) — permite recuperar por significado, mas continua usando **o mesmo produto interno/cosseno**.
- **Aplicação computacional:** Busca semântica multilíngue (`paraphrase-multilingual-MiniLM-L12-v2` em $\mathbb{R}^{384}$) e ponte para busca multimodal (imagem + texto no mesmo espaço, como CLIP).
- **Conceito matemático:** Explicar primeiro a sigla **LSI** (*Latent Semantic Indexing*, projeção linear $Z = U_k^T B$, $\mathbf{z}_q = U_k^T \mathbf{q}_{\text{TF-IDF}}$) e seus limites (falha em palavras fora do vocabulário — OOV). Depois introduzir o codificador neural não linear $E: \mathcal{X} \to \mathbb{R}^{384}$, seguido pela mesma busca linear $\mathbf{s} = \hat{D}^T\hat{\mathbf{q}}$. Transparência: PCA 2D retém $40{,}4\%$ da variância e serve apenas para visualização; além disso, embeddings falham em negação (`"não invertíveis"` → `Top-1: D02`).
- **Explicação necessária:** Mostrar o contraste dramático entre a matriz de similaridade esparsa (TF-IDF, quase só diagonal) e os blocos temáticos nítidos no espaço denso de embeddings.
- **Imagem principal:** `REC-11` (**B — RECONSTRUIR / polimento editorial** de `figuras/p7/02_matriz_similaridade_embeddings.png`): corrigir `D_hat^T D_hat` para $\hat{D}^T\hat{D}$ e rotular os 4 blocos temáticos (*Álgebra Linear*, *Mobilidade*, *Dados/Finanças*, *IA/Protocolos*).
- **Imagens secundárias:** `REC-10` (**B — RECONSTRUIR** de `figuras/p7/01_geometria_embeddings_pca_2d.png`, corrigindo colisão `D08/Q2` e ASCII `R^384 -> R^2` — substitui definitivamente o horrível `p6/04`!) + `REU-P7-03` (`figuras/p7/03_comparacao_metodos_sucessos_falhas.png`, **A — REAPROVEITAR** como apoio/apêndice para paráfrase vs. negação) + `GEN-08` (**D — GERAR**: ilustração editorial conceitual do espaço semântico compartilhado entre paráfrases e imagens).
- **Figuras científicas:** `REC-11` + `REC-10` (ou `REU-P7-03` conforme equilíbrio de densidade do slide).
- **Diagramas:** Nenhum.
- **Possíveis animações:** `FLOW-04` (**E — ANIMAR / Google Flow**): coleção dispersa de fichas textuais e fotografias sobre superfície marfim organizando-se suavemente em agrupamentos temáticos (6–7 s).
- **Recursos já existentes:** `EX-P6-04` (**Horrível — descartar/substituir**), `EX-P7-01` (Médio — reconstruir), `EX-P7-02` (Bom — polir), `EX-P7-03` (Bom — reaproveitar), `EX-P7-04` (Médio — apoio).
- **Recursos faltantes:** `REC-11` (**B — RECONSTRUIR**, Alta), `REC-10` (**B — RECONSTRUIR**, Alta), `GEN-08` (**D — GERAR**, Média), `FLOW-04` (**E — ANIMAR**, Média).

---

### Slide 17 — Matemática por trás do RAG
- **Problema anterior resolvido:** *5. RAG mal explicado*, *7. Fórmulas sem motivação* e *8. Gráficos ilegíveis* (substitui o diagrama grosseiro `p8/01`!).
- **Mensagem principal:** Dentro de um sistema RAG moderno, a etapa que encontra a evidência correta em milissegundos é **uma única multiplicação matriz-vetor com colunas normalizadas**: $\mathbf{s} = \hat{D}^T \hat{\mathbf{q}}$.
- **Aplicação computacional:** Arquitetura modular de RAG implementada em `src/rag/` (segmentação em 48 trechos rastreáveis → embeddings $\mathbb{R}^{384}$ → busca vetorial linear → corte por limiar de evidência $\tau = 0{,}45$ → proteção anti-*prompt injection* → gerador LLM opcional).
- **Conceito matemático:** Separação rigorosa entre o que **é Álgebra Linear** ($\hat{D} \in \mathbb{R}^{384 \times n}$ com $\|\hat{\mathbf{d}}_j\|_2=1$, $\hat{\mathbf{q}} = E(q)/\|E(q)\|_2$, vetor de cossenos $\mathbf{s} = \hat{D}^T\hat{\mathbf{q}}$) e o que **não é linear** (codificador neural $E$, seleção $\operatorname{Top-}K(\mathbf{s})$, filtro por limiar $\max_j s_j \ge \tau$, montagem de contexto e decodificação probabilística da LLM).
- **Explicação necessária:** Deixar cristalino para a banca o rigor conceitual: a Álgebra Linear não "escreve" a resposta, mas governa matematicamente **quais evidências chegam (ou não chegam) ao modelo gerador**.
- **Imagem principal:** `LAT-09` (**F — LATEX / TikZ**, Prioridade Crítica — substitui totalmente `figuras/p8/01_arquitetura_pipeline_rag.png`): diagrama arquitetural horizontal editorial e limpo, separando visualmente duas faixas — **Indexação (offline)** e **Consulta (online)** — e destacando em destaque ocre/verde o núcleo estritamente linear $\mathbf{s} = \hat{D}^T\hat{\mathbf{q}}$, com notação matemática impecável.
- **Imagens secundárias:** Nenhuma (o diagrama determinístico é protagonista absoluto).
- **Figuras científicas:** Nenhuma (o gráfico empírico entra no Slide 18).
- **Diagramas:** `LAT-09` (**F — LATEX / TikZ**, Crítica).
- **Possíveis animações:** `MAN-07` (**E — ANIMAR / Manim**): vetor $\hat{\mathbf{q}}$ multiplicando as linhas de $\hat{D}^T$ para gerar o espectro de barras $\mathbf{s}$, linha tracejada do limiar $\tau=0{,}45$ descendo sobre as barras e destacando os Top-3 trechos.
- **Recursos já existentes:** `EX-P8-01` (**Ruim — substituir por TikZ**), `EX-P8-02` (Médio — apêndice).
- **Recursos faltantes:** `LAT-09` (**F — LATEX / TikZ**, Crítica), `MAN-07` (**E — ANIMAR**, Alta).

---

### Slide 18 — Demonstração funcional do RAG
- **Problema anterior resolvido:** *5. RAG mal explicado* e *3. Aplicações superficiais* (descarta a captura escura de marketing da NVIDIA e demonstra o **sistema real desenvolvido no repositório** com transparência total!).
- **Mensagem principal:** Na nossa base técnica de 48 trechos, o limiar de similaridade ($\tau = 0{,}45$) separa perguntas respondíveis (`0,65–0,70`) de perguntas fora da coleção (`0,402`), evitando respostas fabricadas.
- **Aplicação computacional:** Execução real do pipeline `src/rag/` (`notebooks/07_rag.ipynb`) sobre `datasets/rag_computacao/` (6 documentos → 48 chunks rastreáveis).
- **Conceito matemático:** Distribuição empírica dos 48 cossenos $s_j = \hat{\mathbf{d}}_j^T \hat{\mathbf{q}}$ e regra de decisão por limiar $\max_j s_j < 0{,}45 \implies \text{recusa por evidência insuficiente}$.
- **Explicação necessária:** Apresentar os dois cenários reais lado a lado: (1) Consulta válida **Q3 (Segurança RAG / prompt injection)** alcançando `0,696` e montando contexto citado `[Fonte 1]..[Fonte 3]`; (2) Consulta fora da base **Q4** ficando em `0,402 < 0,45` e acionando recusa segura. Registrar com rigor científico que a validação offline auditou 100% da recuperação, rastreabilidade e proteção de contexto (geração LLM permanece acoplável via Ollama/API, sem inventar saída offline).
- **Imagem principal:** `REC-12` (**B — RECONSTRUIR**, Prioridade Crítica — versão focada **1×2** de `figuras/p8/03_similaridades_e_limiar_rag.png`): contrasta lado a lado apenas **Q3 (Na base — máx. 0,696, barras verdes acima de 0,45)** vs. **Q4 (Fora da base — máx. 0,402, barras terracota abaixo de 0,45)**, com tipografia $\mathbf{s} = \hat{D}^T\hat{\mathbf{q}}$ e fonte grande legível de longe.
- **Imagens secundárias:** `REC-13` (**B — RECONSTRUIR / F — LATEX**): cartão editorial claro exibindo o trecho real recuperado (`[Fonte 1]`, escore `0,696`, documento e seção exatos) vs. aviso de recusa segura para Q4 — substituindo a tela preta da NVIDIA (`nvidia-rag-ui.png`).
- **Figuras científicas:** `REC-12` (+ `REU-P8-04` no apêndice mostrando que LSI inflou Q4 para `0,94`!).
- **Diagramas:** `REC-13`.
- **Possíveis animações:** Overlays revelando primeiro Q3 (sucesso + fonte) e depois Q4 (abaixo do limiar → recusa).
- **Recursos já existentes:** `EX-P8-03` (Bom — reconstruir 4 painéis → 2 painéis focados), `EX-P8-04` (Bom — apêndice), `EX-CAP-05` (`nvidia-rag-ui.png` — **descartado**).
- **Recursos faltantes:** `REC-12` (**B — RECONSTRUIR**, Crítica), `REC-13` (**F — LATEX / Painel editorial**, Alta).

---

### Slide 19 — Resultados e conclusão
- **Problema anterior resolvido:** *3. Aplicações superficiais*, *8. Gráficos ilegíveis* e *9. Ausência de narrativa visual*.
- **Mensagem principal:** No protocolo experimental reprodutível (P9, conjunto *test* $n=18$), embeddings lideram em qualidade média (`NDCG@5 = 0,90`), mas **nenhum método vence em todas as categorias** — e a busca linear $\hat{D}^T\hat{\mathbf{q}}$ leva apenas `0,053 ms` (212× mais rápida que a codificação neural).
- **Aplicação computacional:** Avaliação experimental completa comparando M1 (BoW), M2 (TF-IDF), M3 (LSI, $k^*=16$ selecionado em *dev* sem vazamento) e M4 (Embeddings MiniLM-L12-v2).
- **Conceito matemático:** Métricas de ranking (`P@1`, `MRR@5`, `NDCG@5`, explicadas brevemente antes da leitura do gráfico: acerto no topo e qualidade da ordem) + separação entre custo de codificação neural $E(q)$ (`11,25 ms`) e custo da multiplicação linear (`0,053 ms`).
- **Explicação necessária:** Sintetizar três conclusões maduras: (1) Álgebra Linear permeia toda a jornada, do BoW ao RAG; (2) cada método tem nicho real (TF-IDF/BoW brilham em consultas lexicais simples `0,968`, LSI supera embeddings em consultas ambíguas `0,889 vs 0,870`, embeddings dominam paráfrases `0,635 vs 0,211`); (3) a coleção é controlada ($30$ documentos, $18$ consultas de teste), não um benchmark universal.
- **Imagem principal:** `REU-P9-01` (`figuras/p9/01_comparacao_metricas_p9.png`, **A — REAPROVEITAR** — Ótimo! Progressão limpa `0,79 → 0,84 → 0,85 → 0,90`).
- **Imagens secundárias:** `REC-14` (**B — RECONSTRUIR** polimento textual de `figuras/p9/02_desempenho_por_categoria.png`, removendo `snake_case` sem acento) **OU** `REC-15` (**B — RECONSTRUIR** polimento matemático de `figuras/p9/04_tempos_e_custo_computacional.png`, destacando `11,25 ms` vs. `0,053 ms`) — escolher 1 gráfico secundário no slide principal e manter o outro + `REC-16` (`p9/03_curva_erro_vs_qualidade_lsi.png`) e `EX-P9-05` no apêndice para não sobrecarregar o slide!
- **Figuras científicas:** `REU-P9-01` + `REC-14` (e `REC-15`, `REC-16`, `EX-P9-05` no apêndice).
- **Diagramas:** Nenhum.
- **Possíveis animações:** Overlays destacando primeiro a barra de evolução geral (`0,79 → 0,90`) e depois a nuance por categoria/tempo.
- **Recursos já existentes:** `EX-P9-01` (Ótimo — reaproveitar), `EX-P9-02`/`03`/`04` (Bom — polir rótulos/LaTeX), `EX-P9-05` (Bom — apêndice).
- **Recursos faltantes:** `REC-14` (**B — RECONSTRUIR**, Alta), `REC-15` (**B — RECONSTRUIR**, Média), `REC-16` (**B — RECONSTRUIR**, Baixa / apêndice).

---

### Slide 20 — Referências
- **Problema anterior resolvido:** *9. Ausência de narrativa visual* e encerramento acadêmico sóbrio.
- **Mensagem principal:** Rigor bibliográfico e reprodutibilidade integral (código, notebooks, testes e figuras abertos no repositório GitHub).
- **Aplicação computacional:** Acesso verificável ao repositório `github.com/ccauepereira/trabalho-algebra` e artefatos P0–P9.
- **Conceito matemático:** Nenhum novo conceito.
- **Explicação necessária:** Agradecimento sóbrio, abertura para perguntas da banca e indicação dos slides de apêndice (espectro, matriz Google, curva LSI $k$, tempos computacionais e análise qualitativa de erros).
- **Imagem principal:** `LAT-10` (**F — LATEX**) — Composição tipográfica limpa em duas colunas agrupando referências essenciais (Strang; Steinbruch & Winterle; Salton et al.; Manning, Raghavan & Schütze; Deerwester et al.; Brin & Page; Lewis et al.; Reimers & Gurevych; Radford et al.) + QR Code vetorial determinístico gerado em Python/LaTeX apontando para o repositório.
- **Imagens secundárias:** Nenhuma (sobriedade máxima no encerramento).
- **Figuras científicas:** Nenhuma.
- **Diagramas:** `LAT-10` + QR Code determinístico.
- **Possíveis animações:** Nenhuma.
- **Recursos já existentes:** Repositório e referências documentadas nos notebooks e em `apresentacao/referencias/catalogo_recursos.md`.
- **Recursos faltantes:** `LAT-10` (**F — LATEX**, Média).

---

## 3. Lista Consolidada de Recursos Faltantes e Figuras a Reconstruir

### 3.1. Imagens a GERAR (D — ChatGPT ImageGen / Gemini) — 8 peças curadas
1. **`GEN-01` (Slide 1 — Crítica):** Ilustração editorial da capa (biblioteca europeia clássica em diálogo com linhas geométricas/vetoriais sutis sobre marfim claro, com área de respiro à esquerda).
2. **`GEN-02` (Slide 2 — Alta):** Ilustração editorial de Recuperação da Informação (pesquisador diante de grande acervo enquanto poucos documentos relevantes emergem iluminados em ocre).
3. **`GEN-03` (Slide 3 — Média / Alternativa limpa):** Ilustração editorial humana integrando três contextos reais de busca (pesquisa acadêmica, fotografia/curadoria visual e recomendação editorial) sem logotipos proprietários.
4. **`GEN-04` (Slide 4 — Crítica):** Ilustração editorial de RAG em díptico horizontal (responder "de memória" vs. consultar dossiês abertos com trechos grifados em ocre antes de redigir).
5. **`GEN-05` (Slide 5 — Baixa / Opcional):** Vinheta editorial lateral discreta (instrumentos clássicos de geometria, caderno de matrizes e grafo sobre papel marfim) para acompanhar o mapa TikZ.
6. **`GEN-06` (Slide 6 — Alta):** Ilustração editorial de *Bag of Words* (tiras de texto impresso sendo organizadas em fichas/colunas de contagem de palavras sobre mesa clara, sem fórmulas).
7. **`GEN-07` (Slide 15 — Baixa / Opcional):** Ilustração editorial estilo atlas científico conectando camadas estruturais de uma imagem e tópicos latentes em documentos (ponte conceitual da SVD).
8. **`GEN-08` (Slide 16 — Média):** Ilustração editorial de espaço semântico contínuo e busca multimodal (conceitos/paráfrases e fotografias próximos em constelação clara sobre papel marfim).

### 3.2. Fotografias e Capturas a PESQUISAR / CAPTURAR (C — Fontes verificáveis) — 4 peças
1. **`PES-01` (Slide 1 — Média / Alternativa à capa ilustrada):** Fotografia arquitetônica real de alta resolução de biblioteca universitária europeia histórica com licença CC0/CC-BY/PD verificável (ex.: Wikimedia Commons — *Bibliothèque Sainte-Geneviève*, *Trinity College Long Room* ou *ETH-Bibliothek*).
2. **`PES-02` (Slide 3 — Alta):** Captura própria em alta resolução (≥1920 px, tema claro) de busca acadêmica sobre *"Information Retrieval Linear Algebra"* no Google Scholar ou arXiv (substitui `google-scholar-results.webp` sobre "cancer").
3. **`PES-03` (Slide 3 — Alta):** Evidência visual limpa de busca por imagem/multimodal: ou recorte autorizado em 3 quadros de busca visual real, ou captura própria verificável de busca visual sobre fotografias CC0 (evitando direitos autorais incertos de `google-lens-multisearch.webp`).
4. **`PES-04` (Slide 10 — Baixa / Opcional):** Captura própria em alta resolução (tema claro) da execução real de `notebooks/01_busca_vetorial.ipynb`, caso se deseje complementar o painel gráfico `REC-03`.

### 3.3. Figuras Científicas Existentes a RECONSTRUIR (B — Python/Matplotlib editorial) — 15 peças
| ID | Slide | Origem a corrigir | Problema visual identificado | Especificação da reconstrução |
|---|---|---|---|---|
| `REC-01` | 3 / 12 | `figuras/p4/09_aplicacao_recomendacao_itens.png` | Paleta YlGnBu padrão matplotlib (opcional) | Opcional: harmonizar fonte/paleta com Azul Prússia + Ocre (o original já é **Bom** e pode ser reaproveitado diretamente como `REU-P4-09`). |
| `REC-02` | 7 | `figuras/p4/01_matriz_termo_documento.png` | Resolução modesta (891×629), sem vetor-consulta $q$ | Exportar vetorial (PDF/SVG + PNG 300 DPI) com paleta Azul Prússia e vetor $\mathbf{q}$ em ocre ao lado. |
| `REC-03` | 10 | `notebooks/01_busca_vetorial.ipynb` (sem figura salva) | Ausência de gráfico/saída limpa para o Slide 10 | Criar painel limpo em Python com ranking `D1 (0,9806)`, `D2 (0,9487)`, `D3 (0,0000)` + vetores da P1. |
| `REC-04` | 11 | `figuras/p3/05_vetores_antes_depois_diagonal.png` | **40% de vão branco ocioso**, underscores `d_a`, `d_b` | Refazer proporção 16:9 equilibrada, `$d_a$`, `$d_b$`, arcos de ângulo $26{,}6^\circ\to 28{,}4^\circ$ e $31{,}0^\circ\to 16{,}1^\circ$ e seta $D=\operatorname{diag}(1{,}0;\;2{,}5)$. |
| `REC-05` | 12 | `figuras/p4/02_multiplicacao_AT_A.png` + `p4/04` | Faltam símbolos $\times$ e $=$ entre matrizes | Adicionar operadores visuais claros, realçar linha `D1` × coluna `D2` → `7`, e integrar $C=\hat{A}^T\hat{A}$. |
| `REC-06` | 13 | `figuras/p5/02_grafo_paginas_pagerank.png` + `p5/04` | **Pontas de seta escondidas sob `P3`!** Cor de `P3` muda de verde para laranja | Reconstruir grafo com pontas de seta 100% visíveis fora do raio de `P3`, corrigir `P6*` no título e unificar `P3` em ocre nos dois painéis. |
| `REC-07` | 14 | `figuras/p6/01_decomposicao_svd_visual.png` | **4 quadrados iguais**, sem proporções $m\times n$, sem `=`, `×` nem corte $k$ | Reconstruir com blocos geometricamente proporcionais ($m\times n$, $m\times r$, $r\times r$, $r\times n$), operadores e faixa de truncamento $k$ destacada. |
| `REC-08` | 14 | `figuras/p6/02_valores_singulares_energia_erro.png` (+ `p6/03`) | 3 painéis estreitos; `p6/03` tem resíduos invisíveis e ticks 3D sobrepostos | Condensar `p6/02` em 1×2 legível em projetor; reconstruir `p6/03` com plano 2D translúcido e segmentos ortogonais visíveis para apoio/apêndice. |
| `REC-09` | 15 | `figuras/p6/05_comparacao_rankings_bow_tfidf_lsi.png` | 60% do gráfico vazio (`D4`–`D8` zerados) | Focar em `D1`–`D3` com valores diretos nas barras + nota limpa `"D4–D8: similaridade = 0,00"`. |
| `REC-10` | 16 | `figuras/p7/01_geometria_embeddings_pca_2d.png` (substitui `p6/04` **Horrível**) | Colisão `D08/Q2`, ASCII `R^384 -> R^2`, legenda apertada | Posicionar rótulos sem colisões, legenda fora da área de dados, notação $\mathbb{R}^{384}\to\mathbb{R}^2$ e nota de variância $40{,}4\%$. |
| `REC-11` | 16 | `figuras/p7/02_matriz_similaridade_embeddings.png` | ASCII `D_hat^T D_hat`, faltam nomes dos 4 grupos temáticos | Corrigir para $\hat{D}^T\hat{D}$ e adicionar colchetes/nomes dos 4 blocos temáticos nas margens. |
| `REC-12` | 18 | `figuras/p8/03_similaridades_e_limiar_rag.png` | 4 painéis densos para projetor + ASCII `D_hat^T q_hat` | Versão limpa **1×2** (Q3 aceita `0,696` vs. Q4 recusada `0,402`) com tipografia $\mathbf{s}=\hat{D}^T\hat{\mathbf{q}}$ e fonte grande. |
| `REC-13` | 18 | Saída real de `src/rag/pipeline.py` (substitui `nvidia-rag-ui.png`) | Captura NVIDIA escura/ilegível e não é o nosso RAG | Montar painel editorial claro em LaTeX/Python com os trechos reais recuperados (`[Fonte 1]`, escore `0,696`) vs. recusa de Q4. |
| `REC-14` | 19 | `figuras/p9/02_desempenho_por_categoria.png` | Rótulos do eixo Y em `snake_case` sem acento | Substituir por rótulos editoriais (*Ambígua*, *Lexical simples*, *OOV e negação*, *Paráfrase*, *Polissemia*, *Sinônimo*, *Termo raro*). |
| `REC-15` | 19 | `figuras/p9/04_tempos_e_custo_computacional.png` | ASCII `D_hat^T q_hat`, `s = M^T q`, título próximo à borda | Corrigir tipografia matemática LaTeX e margens; destacar razão `212×` (`11,25 ms` vs. `0,053 ms`). |
| `REC-16` | 19 (Ap.) | `figuras/p9/03_curva_erro_vs_qualidade_lsi.png` | ASCII `||B - B_k||_F` | Polir tipografia matemática $\|B - B_k\|_F$ para uso no apêndice de defesa. |

---

## 4. Especificação das Futuras Animações Matemáticas (Manim — Fase P10)

Todas as animações Manim usarão **fundo claro editorial (`#FAF8F4` ou `#FFFFFF`)**, tinta grafite (`#1E242B`), vetores de documentos em **Azul Prússia (`#1B3A5C`)**, consulta/operador em **Ocre (`#C2591A`)**, espaço semântico/evidência em **Verde Sálvia (`#2D6A4F`)**, exportadas em **1920×1080 @ 60 fps (`.mp4`)** e com **quadro-chave estático (`.pdf`/`.png`)** de contingência caso o projetor não reproduza vídeo.

| ID | Slide | Conceito Matemático | Roteiro Técnico Preciso (dados reais do repositório) | Duração | Prioridade |
|---|---|---|---|---:|---|
| `MAN-01` | 6 | Vetorização *Bag of Words* | Frase `"matemática matemática matemática computação computação"` (`D1`) divide-se em tokens; cada ocorrência desliza até seu eixo `[computação, futebol, matemática]`, fazendo crescer o vetor $\mathbf{d}_1=(2,0,3)^T$ em $\mathbb{R}^3$. | 8–10 s | Média |
| `MAN-02` | 8 | Produto escalar e viés de norma | No plano $x_1\text{–}x_3$, desenha $\mathbf{q}=(1,0,1)^T$ e $\mathbf{d}_1=(2,0,3)^T$; baixa a projeção ortogonal e exibe $\mathbf{q}^T\mathbf{d}_1=5$. Em seguida, dobra suavemente $\mathbf{d}_1 \to 2\mathbf{d}_1=(4,0,6)^T$: o ângulo não muda, mas o produto salta para $10$. | 10–12 s | Alta |
| `MAN-03` | 9 | Normalização e similaridade do cosseno | Continuação direta de `MAN-02`: surge o arco do círculo unitário; $\mathbf{q}$, $\mathbf{d}_1$ e $2\mathbf{d}_1$ contraem-se ao longo de suas retas até o raio $1$ ($\mathbf{d}_1$ e $2\mathbf{d}_1$ fundem-se no mesmo $\hat{\mathbf{d}}_1$); acende-se o arco $\theta \approx 11{,}3^\circ$ e $\cos\theta \approx 0{,}9806$. | 10–12 s | Alta |
| `MAN-04` | 11 | Transformação linear diagonal (TF-IDF) | Malha cartesiana 2D com $\mathbf{q}=(1,1)$, $d_a=(3,1)$ e $d_b=(1,4)$ (exatamente `src/tfidf.py`); aplica continuamente $D=\operatorname{diag}(1{,}0;\;2{,}5)$, esticando o eixo vertical; os arcos de ângulo atualizam em tempo real ($26{,}6^\circ\to 28{,}4^\circ$ vs. $31{,}0^\circ\to 16{,}1^\circ$), invertendo o vencedor. | 12–15 s | Alta |
| `MAN-05` | 13 | Iteração de potência no PageRank | Grafo exato de 6 páginas (`src/pagerank.py`) com raios inicialmente iguais ($1/6$); a cada iteração $k=1,2,\dots,15$, pulsos percorrem as arestas direcionadas (com setas visíveis!) e os raios ajustam-se até convergir para `P3 = 0,336` em ocre. | 12–15 s | Alta |
| `MAN-06` | 14 | Geometria da SVD e truncamento $k$ | Parte 1 (2D/3D): círculo/esfera unitária transformada sequencialmente por $V^T$ (rotação), $\Sigma$ (alongamento nos eixos $\sigma_i$) e $U$ (rotação). Parte 2: nuvem de pontos em $\mathbb{R}^3$ projeta-se ortogonalmente sobre o plano $U_2 U_2^T$, exibindo claramente os segmentos de resíduo descartados. | 15–18 s | Crítica |
| `MAN-07` | 17 | Coração linear do RAG ($\mathbf{s}=\hat{D}^T\hat{\mathbf{q}}$) | Vetor unitário $\hat{\mathbf{q}}$ percorre as 48 linhas de $\hat{D}^T$ (`src/rag/recuperacao.py`), erguendo o gráfico de barras de similaridade em tempo real; linha tracejada $\tau=0{,}45$ desce, colore de verde os Top-3 trechos acima do limiar e cinza os descartados; em seguida troca para `Q4` e todas as barras ficam abaixo de $0{,}45$. | 12–15 s | Alta |

---

## 5. Ordem Recomendada de Produção dos Recursos

Para maximizar o impacto pedagógico e fechar primeiro as falhas críticas dos protótipos reprovados, recomenda-se executar a produção em **4 ondas sequenciais**:

### Onda 1 — Identidade, Narrativa Humana e Correções Críticas (Semana 1 / Prioridade Crítica)
1. **Gerar ilustrações-âncora:** `GEN-01` (Capa), `GEN-04` (O que é RAG?), `GEN-02` (O que é RI?) e `GEN-06` (*Bag of Words*). Validar coerência de paleta e papel marfim antes de seguir.
2. **Reconstruir figuras cientificamente quebradas:** `REC-06` (grafo PageRank sem setas ocultas), `REC-07` (SVD proporcional com corte $k$), `REC-10` (PCA embeddings substituindo `p6/04` Horrível), `REC-04` (vetores TF-IDF sem vão branco) e `REC-12` (limiar RAG 1×2).
3. **Produzir diagramas LaTeX/TikZ estruturais críticos:** `LAT-02`, `LAT-04`, `LAT-05` (trio geométrico BoW → produto escalar → cosseno) e `LAT-09` (pipeline RAG determinístico substituindo `p8/01`).

### Onda 2 — Evidência Real, Capturas Verificáveis e Polimento Científico (Prioridade Alta)
4. **Pesquisar/capturar evidências reais com licença limpa:** `PES-02` (busca acadêmica própria), `PES-03` (busca visual limpa) e recorte editorial de `paper-rag.png` (`REU-CAP-02`).
5. **Reconstruir/polir demais figuras empíricas:** `REC-02` (matriz termo-documento + $q$), `REC-03` (demo computacional P1), `REC-05` (Gram $A^T A$ com operadores), `REC-08` (espectro SVD), `REC-11` (blocos semânticos $\hat{D}^T\hat{D}$), `REC-13` (saída real RAG), `REC-14` (heatmap P9 sem `snake_case`) e `REC-15` (tempos P9 com LaTeX).
6. **Finalizar demais blocos LaTeX:** `LAT-01`, `LAT-03`, `LAT-06`, `LAT-07`, `LAT-08`, `LAT-10`.

### Onda 3 — Ilustrações Complementares e Clipes Audiovisuais (Prioridade Média)
7. **Gerar ilustrações de apoio (se aprovadas na curadoria visual):** `GEN-08` (espaço semântico), `GEN-03` (tríptico humano sem marcas), `PES-01` (alternativa fotográfica de capa), e opcionalmente `GEN-05` / `GEN-07`.
8. **Gerar clipes curtos Google Flow (apenas ilustrativos):** `FLOW-02` (RAG — maior ganho narrativo), `FLOW-01` (RI), `FLOW-04` (organização semântica), `FLOW-03` (seleção de fotografias).

### Onda 4 — Animações Matemáticas Determinísticas (Manim — Fase P10)
9. **Codificar e renderizar em Manim com fundo claro:** primeiro `MAN-06` (SVD), `MAN-04` (TF-IDF), `MAN-02` + `MAN-03` (produto escalar → cosseno), `MAN-05` (PageRank), `MAN-07` (RAG linear) e por fim `MAN-01` (BoW). Sempre gerar quadro-chave estático de fallback.

---

## 6. Relatório de Limitações e Riscos Transparentes

1. **Direitos autorais das capturas existentes (`apresentacao/assets/capturas/`):** Conforme documentado em `apresentacao/referencias/catalogo_recursos.md`, as capturas de Google Search, Google Scholar, Google Lens, YouTube e NVIDIA **não possuem licença aberta (CC/PD) verificada**. Três delas foram descartadas também por baixa qualidade visual (`google-search-explanation.webp`, `youtube-recommendations.png`, `nvidia-rag-ui.png`). Para distribuição pública/repositório aberto, todas as capturas proprietárias devem ser substituídas por capturas próprias autorizadas ou material CC0/CC-BY/PD.
2. **Ausência de LLM ativa offline na P8 (`rag_completo=False`):** A arquitetura RAG em `src/rag/` é modular e validou integralmente chunking, embeddings, recuperação linear $\hat{D}^T\hat{\mathbf{q}}$, limiar de evidência ($\tau=0{,}45$) e defesa contra *prompt injection*, mas a camada de geração LLM não foi executada offline. Portanto, nenhum recurso visual do Slide 18 pode simular ou fabricar uma resposta gerada por LLM como se fosse saída real da validação P8.
3. **Pesos CLIP offline na P7:** Como os pesos ONNX do CLIP (~590 MB) não foram baixados no ambiente offline, a figura `p7/04` utiliza descritores RGB 48D sobre fotos reais CC0/PD como ponte algébrica. Isso deve ser mantido transparente — não apresentar o resultado RGB como embedding CLIP real.
4. **Escala experimental da P9 ($n=30$ documentos, $18$ consultas de teste):** Embora o protocolo seja rigoroso e sem vazamento (*dev*/*test* separados), a coleção é didática e controlada. Os gráficos do Slide 19 devem preservar a indicação explícita de tamanho da amostra e evitar afirmações de superioridade universal.
5. **Consistência entre geradores de imagem (ImageGen vs. Gemini):** Modelos generativos podem variar ligeiramente na tonalidade do papel marfim (`#FAF8F4`) e na espessura do traço entre execuções. Recomenda-se gerar `GEN-01` primeiro, aprovar o estilo e usar a imagem aprovada como **referência visual direta (*style reference*)** nas gerações seguintes, além de padronizar a cor de fundo em pós-processamento simples antes da inserção nos slides.
6. **Dependência de reprodução de vídeo no auditório (Google Flow e Manim):** Projetores e leitores PDF frequentemente falham ao reproduzir `.mp4` embutidos em Beamer. Todo recurso `E — ANIMAR` deve possuir obrigatoriamente um **quadro estático principal de alta resolução** (ou ilustração correspondente `GEN-*`/`REC-*`) como plano B impecável.
7. **Nenhuma imagem foi gerada ou modificada nesta etapa:** Conforme instrução expressa, nenhum arquivo foi gerado, editado ou promovido para `assets/aprovados/` nesta pré-produção; todos os novos ativos entram na tabela abaixo com status honesto (`A gerar`, `A pesquisar`, `A reconstruir`, `A produzir (LaTeX)` ou `A animar`).

---

## 7. Tabela Consolidada de Recursos (20 Slides)

| ID | Slide | Recurso | Finalidade | Origem | Ferramenta | Prioridade | Status |
|---|---|---|---|---|---|---|---|
| `GEN-01` | 1 | Ilustração editorial da capa (biblioteca + geometria vetorial sutil) | Dar identidade acadêmica europeia à capa com respiro para título em LaTeX | D — GERAR | ChatGPT ImageGen / Gemini | Crítica | A gerar |
| `PES-01` | 1 | Fotografia arquitetônica de biblioteca universitária europeia (CC0/PD) | Alternativa fotográfica de grande formato para a capa | C — PESQUISAR | Wikimedia Commons / Pesquisa verificável | Média | A pesquisar |
| `GEN-02` | 2 | Ilustração editorial de acervo documental e seleção por relevância | Contextualizar visualmente o problema humano da Recuperação da Informação | D — GERAR | ChatGPT ImageGen / Gemini | Alta | A gerar |
| `FLOW-01` | 2 | Cena audiovisual atravessando acervo onde poucos documentos se destacam | Ilustrar o ato de busca em coleção vasta (5–6 s) | E — ANIMAR | Google Flow | Média | A animar |
| `PES-02` | 3 | Captura própria em alta resolução de busca acadêmica (Scholar/arXiv) | Mostrar aplicação real em busca científica (substitui consulta "cancer") | C — PESQUISAR | Captura própria verificável | Alta | A pesquisar |
| `PES-03` | 3 | Evidência visual limpa de busca multimodal / por fotografia (3 telas ou CC0) | Mostrar busca visual sem poluição de 6 miniaturas e com direitos claros | C — PESQUISAR | Captura própria / Recorte verificado | Alta | A pesquisar |
| `GEN-03` | 3 | Ilustração editorial humana de busca textual, visual e recomendação | Alternativa/apoio livre de marcas comerciais para unificar os 3 casos | D — GERAR | ChatGPT ImageGen / Gemini | Média | A gerar |
| `FLOW-03` | 3 | Sequência de seleção de fotografias semelhantes sobre mesa luminosa | Ilustrar recuperação visual em movimento (5–6 s) | E — ANIMAR | Google Flow | Baixa | A animar |
| `GEN-04` | 4 | Ilustração editorial em díptico: responder "de memória" vs. consultar fontes (RAG) | Explicar RAG em linguagem humana antes de qualquer equação | D — GERAR | ChatGPT ImageGen / Gemini | Crítica | A gerar |
| `REU-CAP-02` | 4 | Recorte editorial de `apresentacao/assets/capturas/paper-rag.png` (Lewis et al., 2020) | Artefato documental histórico autêntico que batizou o termo RAG | A — REAPROVEITAR | Recorte curatorial (Python/LaTeX) | Alta | Existente (recortar) |
| `FLOW-02` | 4 | Cena audiovisual de pesquisador consultando páginas grifadas antes de responder | Materializar a dinâmica do RAG em cena humana clara (6–8 s) | E — ANIMAR | Google Flow | Alta | A animar |
| `LAT-01` | 5 | Mapa estrutural das áreas da Matemática com Álgebra Linear no núcleo | Situar a Álgebra Linear junto a Probabilidade, Grafos, Otimização e Teoria da Informação | F — LATEX | LaTeX / TikZ | Alta | A produzir (LaTeX) |
| `GEN-05` | 5 | Vinheta editorial lateral (instrumentos geométricos e caderno científico) | Apoio estético discreto opcional na margem do mapa matemático | D — GERAR | ChatGPT ImageGen / Gemini | Baixa | A gerar (opcional) |
| `GEN-06` | 6 | Ilustração editorial de *Bag of Words* (tiras de texto em fichas de contagem) | Criar intuição visual de vetorização textual sem fórmulas na arte | D — GERAR | ChatGPT ImageGen / Gemini | Alta | A gerar |
| `LAT-02` | 6 | Bloco algébrico dos 3 documentos da P1 e consulta `q` em $\mathbb{R}^3$ | Formalizar a passagem texto → vocabulário → vetores-coluna | F — LATEX | LaTeX | Crítica | A produzir (LaTeX) |
| `MAN-01` | 6 | Animação: tokens da frase D1 formando o vetor $(2,0,3)^T$ em $\mathbb{R}^3$ | Conectar dinamicamente palavras a coordenadas geométricas | E — ANIMAR | Manim | Média | A animar |
| `REC-02` | 7 | Reconstrução vetorial de `figuras/p4/01_matriz_termo_documento.png` + vetor `q` | Mostrar matriz termo-documento $A \in \mathbb{R}^{m\times n}$ alinhada à consulta | B — RECONSTRUIR | Python / Matplotlib | Alta | A reconstruir |
| `LAT-03` | 7 | Estrutura simbólica $A = [\mathbf{d}_1\;\mathbf{d}_2\;\mathbf{d}_3] \in \mathbb{R}^{m\times n}$ anotada | Explicar dimensões (linhas = termos, colunas = documentos) e esparsidade | F — LATEX | LaTeX / TikZ | Alta | A produzir (LaTeX) |
| `LAT-04` | 8 | Diagrama geométrico do produto escalar e efeito de escala $2\mathbf{d}_1$ | Provar visualmente o viés de comprimento do produto escalar ($5 \to 10$) | F — LATEX | LaTeX / TikZ | Crítica | A produzir (LaTeX) |
| `MAN-02` | 8 | Animação da projeção ortogonal e duplicação $\mathbf{d}_1 \to 2\mathbf{d}_1$ | Motivar geometricamente a necessidade de normalização | E — ANIMAR | Manim | Alta | A animar |
| `LAT-05` | 9 | Diagrama geométrico da normalização no círculo unitário e $\cos(11{,}3^\circ)$ | Provar que o cosseno mede direção pura e elimina o viés de tamanho | F — LATEX | LaTeX / TikZ | Crítica | A produzir (LaTeX) |
| `MAN-03` | 9 | Animação de $\mathbf{d}_1$ e $2\mathbf{d}_1$ colapsando no mesmo $\hat{\mathbf{d}}_1$ unitário | Demonstrar invariância à escala em movimento contínuo | E — ANIMAR | Manim | Alta | A animar |
| `REC-03` | 10 | Painel computacional limpo da execução P1 (`D1: 0,9806`, `D2: 0,9487`, `D3: 0`) | Mostrar demonstração computacional real com código NumPy enxuto + ranking | B — RECONSTRUIR | Python / Matplotlib + LaTeX | Alta | A reconstruir |
| `PES-04` | 10 | Captura própria em tema claro de `notebooks/01_busca_vetorial.ipynb` | Prova visual opcional de execução real do notebook | C — PESQUISAR | Captura própria verificável | Baixa | A pesquisar (opcional) |
| `REC-04` | 11 | Reconstrução de `figuras/p3/05_vetores_antes_depois_diagonal.png` | Mostrar deformação diagonal $D=\operatorname{diag}(1{,}0;\;2{,}5)$ sem vão branco e com ângulos | B — RECONSTRUIR | Python / Matplotlib | Crítica | A reconstruir |
| `REU-P3-07` | 11 | `figuras/p3/07_comparacao_rankings_bow_tfidf.png` (e `.svg`) | Provar inversão prática do ranking (`D2` ultrapassa `D1` em `"dados rede"`) | A — REAPROVEITAR | Existente (SVG / polimento leve) | Alta | Existente (Ótimo) |
| `LAT-06` | 11 | Equação da transformação linear diagonal $B = D_{\mathrm{IDF}} A$ e invertibilidade | Explicar formalmente por que TF-IDF preserva posto mas altera ângulos | F — LATEX | LaTeX | Média | A produzir (LaTeX) |
| `MAN-04` | 11 | Animação da malha 2D deformada por $D_{\mathrm{IDF}}$ invertendo ângulos | Evidenciar TF-IDF como transformação linear geométrica | E — ANIMAR | Manim | Alta | A animar |
| `REC-05` | 12 | Reconstrução de `figuras/p4/02_multiplicacao_AT_A.png` + `p4/04` | Mostrar cálculo em bloco $G = A^T A$ e cossenos $C = \hat{A}^T\hat{A}$ com operadores $\times$, $=$ | B — RECONSTRUIR | Python / Matplotlib | Alta | A reconstruir |
| `REU-P4-09` | 12 | `figuras/p4/09_aplicacao_recomendacao_itens.png` (e `.svg`) | Demonstrar recomendação item-item ($C_R=\hat{R}^T\hat{R}$) com dados concretos | A — REAPROVEITAR | Existente (SVG / polimento leve) | Alta | Existente (Bom) |
| `REC-06` | 13 | Reconstrução unificada de `figuras/p5/02` (grafo) + `p5/04` (convergência/ranking) | Corrigir pontas de seta escondidas sob `P3` e unificar cor ocre de `P3` | B — RECONSTRUIR | Python / TikZ | Crítica | A reconstruir |
| `LAT-07` | 13 | Equação do autovetor estacionário $M\mathbf{r}=\mathbf{r}$ e matriz Google $M$ | Formalizar PageRank como problema de autovalor $\lambda=1$ com teleporte $\alpha$ | F — LATEX | LaTeX | Média | A produzir (LaTeX) |
| `MAN-05` | 13 | Animação da iteração de potência $r^{(k+1)}=M r^{(k)}$ no grafo de 6 páginas | Mostrar convergência de autoridade para `P3 = 0,336` | E — ANIMAR | Manim | Alta | A animar |
| `REC-07` | 14 | Reconstrução proporcional de `figuras/p6/01_decomposicao_svd_visual.png` | Corrigir matrizes quadradas, mostrar dimensões $m\times n$, `=`, `×` e corte $k$ | B — RECONSTRUIR | Python / Matplotlib ou TikZ | Crítica | A reconstruir |
| `REC-08` | 14 | Reconstrução 1×2 de `figuras/p6/02` (+ correção de `p6/03` para apoio) | Mostrar decaimento de $\sigma_i$, energia $R_k$ e erro Frobenius (e plano 2D real em `p6/03`) | B — RECONSTRUIR | Python / Matplotlib | Alta | A reconstruir |
| `LAT-08` | 14 | Fatoração $A=U\Sigma V^T$ e aproximação ótima $A_k=U_k\Sigma_k V_k^T$ | Formalizar SVD e teorema de Eckart–Young–Mirsky | F — LATEX | LaTeX | Alta | A produzir (LaTeX) |
| `MAN-06` | 14 | Animação geométrica da SVD ($V^T \to \Sigma \to U$) e projeção $\mathbb{R}^3\to\mathbb{R}^2$ | Tornar intuitiva a geometria da SVD e da redução de posto | E — ANIMAR | Manim | Crítica | A animar |
| `REU-P6-06` | 15 | `figuras/p6/06_compressao_imagem_svd.png` (dália CC0, $k=5,20,50,100$) | Evidência visual protagonista de aproximação de posto baixo em foto real | A — REAPROVEITAR | Existente (alta resolução) | Crítica | Existente (Ótimo) |
| `REC-09` | 15 | Reconstrução focada de `figuras/p6/05_comparacao_rankings_bow_tfidf_lsi.png` | Remover 60% vazios e destacar `"automóvel"` recuperando `D1 ('carro...')` via LSI | B — RECONSTRUIR | Python / Matplotlib | Média | A reconstruir |
| `GEN-07` | 15 | Ilustração editorial conectando camadas de imagem e tópicos latentes | Reforço conceitual opcional ligando aplicações visuais e textuais da SVD | D — GERAR | ChatGPT ImageGen / Gemini | Baixa | A gerar (opcional) |
| `REC-11` | 16 | Polimento editorial de `figuras/p7/02_matriz_similaridade_embeddings.png` | Corrigir $\hat{D}^T\hat{D}$ e nomear os 4 blocos temáticos (TF-IDF vs. Embeddings) | B — RECONSTRUIR | Python / Matplotlib | Alta | A reconstruir |
| `REC-10` | 16 | Reconstrução de `figuras/p7/01_geometria_embeddings_pca_2d.png` (substitui `p6/04`) | Corrigir colisão `D08/Q2` e ASCII `R^384`, substituindo `p6/04` ilegível | B — RECONSTRUIR | Python / Matplotlib | Alta | A reconstruir |
| `REU-P7-03` | 16 | `figuras/p7/03_comparacao_metodos_sucessos_falhas.png` (e `.svg`) | Evidência honesta: paráfrase `0,89` vs. falha real em negação (`'não invertíveis'`) | A — REAPROVEITAR | Existente (SVG / polimento leve) | Média | Existente (Bom) |
| `GEN-08` | 16 | Ilustração editorial do espaço semântico contínuo e multimodal | Criar intuição visual de proximidade por significado entre textos e imagens | D — GERAR | ChatGPT ImageGen / Gemini | Média | A gerar |
| `FLOW-04` | 16 | Cena audiovisual de fichas/fotos dispersas formando constelações temáticas | Ilustrar organização conceitual de coleções em espaço semântico (6–7 s) | E — ANIMAR | Google Flow | Média | A animar |
| `LAT-09` | 17 | Diagrama arquitetural RAG em TikZ (substitui `figuras/p8/01` Ruim) | Separar rigorosamente etapas não lineares do núcleo linear $\mathbf{s}=\hat{D}^T\hat{\mathbf{q}}$ | F — LATEX | LaTeX / TikZ | Crítica | A produzir (LaTeX) |
| `MAN-07` | 17 | Animação de $\mathbf{s}=\hat{D}^T\hat{\mathbf{q}}$, corte $\tau=0{,}45$ e Top-3 chunks | Demonstrar a multiplicação linear filtrando evidências no RAG | E — ANIMAR | Manim | Alta | A animar |
| `REC-12` | 18 | Reconstrução 1×2 de `figuras/p8/03_similaridades_e_limiar_rag.png` | Contrastar Q3 aceita (`0,696`) vs. Q4 recusada (`0,402 < 0,45`) com fonte grande | B — RECONSTRUIR | Python / Matplotlib | Crítica | A reconstruir |
| `REC-13` | 18 | Painel editorial da saída real do pipeline `src/rag/` (substitui NVIDIA UI) | Exibir trecho real recuperado (`[Fonte 1]`) vs. recusa segura de Q4 | F — LATEX | LaTeX / Python | Alta | A produzir (LaTeX) |
| `REU-P8-04` | 18 (Ap.) | `figuras/p8/04_comparacao_recuperadores_rag.png` (e `.svg`) | Apoio para arguição: mostrar LSI inflando Q4 para `0,94` vs. Embeddings `0,40` | A — REAPROVEITAR | Existente (SVG) | Baixa | Existente (Bom) |
| `REU-P9-01` | 19 | `figuras/p9/01_comparacao_metricas_p9.png` (e `.svg`) | Resultado experimental central (`NDCG@5: 0,79 → 0,84 → 0,85 → 0,90`, *test* $n=18$) | A — REAPROVEITAR | Existente (SVG) | Crítica | Existente (Ótimo) |
| `REC-14` | 19 | Polimento editorial de `figuras/p9/02_desempenho_por_categoria.png` | Corrigir `snake_case` e mostrar honestamente onde cada método vence/falha | B — RECONSTRUIR | Python / Matplotlib | Alta | A reconstruir |
| `REC-15` | 19 | Polimento editorial de `figuras/p9/04_tempos_e_custo_computacional.png` | Corrigir LaTeX e destacar codificação `11,25 ms` vs. busca linear `0,053 ms` | B — RECONSTRUIR | Python / Matplotlib | Média | A reconstruir |
| `REC-16` | 19 (Ap.) | Polimento de `figuras/p9/03_curva_erro_vs_qualidade_lsi.png` | Material de apêndice: erro $\|B-B_k\|_F$ vs. qualidade LSI ($k^*=16$) | B — RECONSTRUIR | Python / Matplotlib | Baixa | A reconstruir |
| `LAT-10` | 20 | Bibliografia estruturada em 2 colunas + QR Code determinístico do GitHub | Encerramento acadêmico limpo com rastreabilidade integral | F — LATEX | LaTeX / BibTeX + Python QR | Média | A produzir (LaTeX) |
