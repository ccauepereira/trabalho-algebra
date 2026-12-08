# Relatório de Auditoria Científica Final (P0–P9), Estado Real do RAG e Limitações

**Repositório:** `https://github.com/ccauepereira/trabalho-algebra`  
**Branch:** `main`  
**Baseline inspecionado:** `90dd0fd` (`docs(visual): publish visual pre-production plan, manifest, and prompts`)  
**Instituição:** IFCE — Bacharelado em Ciência da Computação — Disciplina de Álgebra Linear  
**Apresentadores:** Iudison Marllow Lourenço Rodrigues e Pedro Victor Holanda Cajazeiras  
**Data da auditoria final:** 2026-12-08

---

## 1. Veredito Científico Consolidado

- **Núcleo matemático e computacional (P0–P7, P9):** **PASS** (todos os 76 testes executados passaram sem falhas; zero problemas bloqueantes).
- **Pipeline RAG (P8):** **PARTIAL** (recuperação vetorial real, 48 chunks rastreáveis, limiar de evidência $\tau = 0{,}45$, montagem de contexto segura anti-*prompt injection* e adaptadores LLM concluídos e validados; etapa de geração ao vivo via LLM permanece inativa neste ambiente offline sem Ollama/API autorizada).

---

## 2. Execução Completa da Suíte de Testes

**Comando executado:**
```bash
.venv/bin/python -m unittest discover -s tests -v
```

**Resultado real observado:** `Ran 77 tests in 25.989s — OK (skipped=1)`

| Módulo de Testes | Escopo Matemático / Computacional Auditado | Resultado |
|---|---|---|
| `tests/test_vetores.py` | Tokenização Unicode, vocabulário determinístico, $A \in \mathbb{R}^{m\times n}$, produto escalar, norma $L_2$, cosseno, ortogonalidade, viés de escala, empates estáveis | 17 `ok` |
| `tests/test_tfidf.py` | TF, DF vs. frequência total, IDF suavizado $w_i \ge 1$, matriz diagonal $D_{\mathrm{IDF}}$, linearidade, inversibilidade, broadcasting, validação contra `scikit-learn` | 12 `ok` |
| `tests/test_gram.py` | Matrizes de Gram $G = A^T A$ e $C = \hat{A}^T\hat{A}$, simetria, semidefinição positiva, $B^T B = A^T D^2 A$, recomendação item-item, validação contra `scikit-learn` | 9 `ok` |
| `tests/test_espectral.py` | Teorema espectral $G = Q\Lambda Q^T$, ortogonalidade $Q^T Q = I$, caso singular e dependência linear | 4 `ok` |
| `tests/test_pagerank.py` | Matriz estocástica $P$, *dangling nodes*, matriz Google $M = \alpha P + (1-\alpha)\mathbf{v}\mathbf{1}^T$, concordância entre potência, espectral e sistema linear | 5 `ok` |
| `tests/test_svd.py` | Fatoração $A = U\Sigma V^T$, vínculo $\sigma_i = \sqrt{\lambda_i(A^T A)}$, truncamento de posto $k$, erro Frobenius, energia $R_k$, projetor ortogonal $P_k = U_k U_k^T$ | 5 `ok` |
| `tests/test_lsi.py` | Equivalência $Z = U_k^T B = \Sigma_k V_k^T$, recuperação de sinonímia, comportamento em OOV e caso $k = r$ | 4 `ok` |
| `tests/test_embeddings.py` | Codificação neural real (`paraphrase-multilingual-MiniLM-L12-v2`, $d=384$), cache SHA-256, cosseno $\hat{D}^T\hat{\mathbf{q}}$, PCA 2D, módulo multimodal | 8 `ok` |
| `tests/test_rag.py` | Chunking com sobreposição, rastreabilidade, defesa anti-*prompt injection*, recuperação real nos 48 trechos, recusa fora da base | 7 `ok`, 1 `skipped` |
| `tests/test_metricas.py` | $P@K$, $R@K$, $\mathrm{MRR}@K$, $\mathrm{NDCG}@K$ graduado | 5 `ok` |

**Teste ignorado (`skipped=1`):** `tests/test_rag.py::TestRAGIntegracaoLLMReal::test_geracao_llm_real` — justificativa: *"Nenhum gerador LLM real (OLLAMA_MODEL ou RAG_API_*) configurado neste ambiente."*

**Falhas bloqueantes em `src/`:** nenhuma encontrada. Nenhuma refatoração cosmética foi realizada sobre código aprovado.

---

## 3. Estado Real do RAG (Auditoria da Seção 6)

### 3.1. Diagnóstico de Infraestrutura para Geração Local
- **Binários LLM verificados:** `ollama`, `llama-cli`, `llama-server`, `llm`, `vllm` — **todos ausentes** (`NOT FOUND`).
- **Recursos de hardware medidos:** 7,6 GiB de RAM total, **2,6 GiB disponíveis** (5,0 GiB em uso e 1,1 GiB em swap), 8 núcleos CPU (sem GPU dedicada), ambiente sem autorização para downloads pesados nem APIs pagas.
- **Decisão científica:** preservar honestamente a classificação **`PARTIAL`** para a etapa de geração com LLM (`rag_completo=False`), sem fabricar respostas nem realizar downloads excessivos.

### 3.2. Demonstração Real Auditada da Recuperação Documental
Base: `datasets/rag_computacao/manifesto.json` (6 documentos técnicos $\to$ **48 trechos** rastreáveis, `tamanho_palavras=55`, `sobreposicao=12`, modelo `paraphrase-multilingual-MiniLM-L12-v2`, $d=384$, limiar $\tau = 0{,}45$).

| Consulta | Esperado | Top-1 Recuperado | Máx. $\mathbf{s}=\hat{D}^T\hat{\mathbf{q}}$ | Evidência ($\ge 0{,}45$) | Status Real |
|---|---|---|---|---|---|
| Q1 — PageRank (*dangling nodes* e $\alpha$) | `DOC-03` | `DOC-03#C04` | `0,6567` | `True` (aceita) | `somente_recuperacao_e_contexto` |
| Q2 — Projeção ortogonal na SVD | `DOC-04` | `DOC-04#C01` | `0,6511` | `True` (aceita) | `somente_recuperacao_e_contexto` |
| Q3 — Proteção anti-*prompt injection* | `DOC-05` | `DOC-05#C08` | `0,6964` | `True` (aceita) | `somente_recuperacao_e_contexto` |
| **Q4 — Férias IFCE 2027 / bolsa (fora da coleção)** | **Nenhum** | `DOC-06#C07` *(sigla "IFCE")* | **`0,4019`** | **`False` (recusada)** | `somente_recuperacao_e_contexto` |

A cadeia completa **Pergunta $\to$ Recuperação $\to$ Similaridades $\to$ Documentos $\to$ Contexto delimitado anti-*prompt injection* $\to$ Status explícito da geração $\to$ Fontes** é executada ao vivo na Seção 16 de `notebooks/02_pedro_aplicacoes.ipynb`. Para ativar a geração real em máquina com Ollama local:
```bash
ollama pull qwen2.5:1.5b
OLLAMA_MODEL=qwen2.5:1.5b .venv/bin/python -m unittest tests/test_rag.py -v
```

---

## 4. Validação dos Dois Notebooks Consolidados

Os oito notebooks originais das fases P0–P9 foram arquivados com preservação integral do histórico Git em `notebooks/arquivo_fases_p0_p9/`, deixando **exatamente dois notebooks principais**:

1. **`notebooks/01_iudison_fundamentos.ipynb`** (23 células: 12 Markdown, 11 código; 3 gráficos gerados):
   - Schema `nbformat` v4: **OK**
   - Integridade sintática LaTeX: **0 erros**
   - Execução integral a partir da raiz (`.`): **OK**
   - Execução integral a partir de `notebooks/`: **OK**
   - Correção detectada na inspeção visual dos gráficos renderizados: pontas de seta desproporcionais em `ax.annotate` na Seção 9 corrigidas com `mutation_scale=14` e reinspecionadas visualmente.
2. **`notebooks/02_pedro_aplicacoes.ipynb`** (19 células: 10 Markdown, 9 código; 7 gráficos gerados):
   - Schema `nbformat` v4: **OK**
   - Integridade sintática LaTeX: **0 erros**
   - Execução integral a partir da raiz (`.`): **OK**
   - Execução integral a partir de `notebooks/`: **OK**
   - Correções detectadas na execução integral: remoção de import inexistente `matriz_gram_termos` e ajuste de atributo `indice_rag.D_hat.shape`; todos os gráficos críticos (TF-IDF, Gram/imagens reais CC0, PageRank, SVD da fotografia `flower.jpg`, RAG Q3/Q4 e P9) inspecionados visualmente.

---

## 5. Figuras Científicas Reconstruídas (`apresentacao/assets/reconstruir/`)

Geradas de forma 100% reprodutível por `apresentacao/ferramentas/reconstruir_figuras.py` sobre os dados reais de `src/` e `resultados/p9/`, exportadas em **PNG (300 DPI)**, **SVG** e **PDF vetorial**, sem alterar nenhum resultado científico original:

- **Prioritárias reconstruídas e inspecionadas visualmente:**
  - `REC-04_tfidf_vetores_diagonal.{png,svg,pdf}` (removido vão branco de 40%, arcos de ângulo, notação LaTeX limpa)
  - `REC-04b_tfidf_rankings_comparacao.{png,svg,pdf}` (inversão exata `D2: 0,500 → 0,596` vs `D1: 0,707 → 0,538` harmonizada na paleta editorial)
  - `REC-06_pagerank_unificado.{png,svg,pdf}` (todas as pontas de seta visíveis fora do raio de `P3`; `P3` unificado em ocre nos 3 painéis)
  - `REC-07_svd_proporcional.{png,svg,pdf}` (proporção real $27\times 8$, operadores `=`/`×`, truncamento $k=3$ destacado em ocre)
  - `REC-10_pca_embeddings.{png,svg,pdf}` (zero colisões entre rótulos `D08/Q2/D04/D05`, legenda externa, notação $\mathbb{R}^{384}\to\mathbb{R}^2$)
  - `REC-12_rag_limiar_1x2.{png,svg,pdf}` (contraste focado 1×2 de Q3 aceita `0,696` vs Q4 recusada `0,402 < 0,45`)
- **Complementares reconstruídas:** `REC-02`, `REC-05`, `REC-08`, `REC-09`, `REC-11`, `REC-14`, `REC-15`, `REC-16`, além dos 5 quadros limpos da fotografia real CC0 `SVD_flower_{orig,k5,k20,k50,k100}.png`.

---

## 6. Relatório Consolidado de Limitações

1. **Geração LLM offline (`P8 = PARTIAL`):** ausência de daemon Ollama ou API autorizada neste ambiente; nenhuma resposta de LLM foi inventada.
2. **CLIP multimodal (`P7`):** módulo `src/multimodal.py` testado, mas pesos ONNX (~590 MB) não baixados offline; recuperação visual nos notebooks utiliza fotografias reais CC0 (`flower.jpg`, `china.jpg`) com descritor RGB 48D explicitamente diferenciado de embeddings semânticos.
3. **Escala do corpus experimental (`P9`):** 30 documentos e 18 consultas de teste pré-registradas; adequado para demonstração científica controlada e reprodutível, não equivalente a benchmarks massivos (MIRACL/mMARCO).
4. **Widgets interativos (`ipywidgets`):** suporte implementado com detecção automática nos dois notebooks, mas o pacote `ipywidgets` não está instalado no `.venv` atual (fallback gracioso direto para as funções Python `buscar_demonstracao` e `demonstrar_rag`).
5. **Renderização MathJax em navegador:** a integridade de `nbformat` v4, delimitadores LaTeX, execução integral e figuras Matplotlib foi validada; a renderização visual final no JupyterLab em navegador deve ser conferida antes da apresentação em sala.
6. **Animações Manim (`MAN-01`–`MAN-07`):** sob responsabilidade exclusiva de outra instância do AGY no diretório `animacoes/` (não alterado por esta missão); os espaços e especificações de integração foram preparados nos slides-piloto e na estratégia multimídia.
7. **Pacote `babel` português no TeX Live local:** `brazil.ldf` não está instalado no host Linux; os slides-piloto compilam com `pdflatex` + `inputenc[utf8]` + `fontenc[T1]` + `lmodern` e `\raggedright`, evitando hifenização incorreta.
