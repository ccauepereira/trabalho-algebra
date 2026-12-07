# Recuperação da Informação — Álgebra Linear aplicada à Computação

Projeto acadêmico para a disciplina de Álgebra Linear do IFCE, apresentado por **Pedro Victor Holanda Cajazeiras** e **Iudison Marllow Lourenço Rodrigues**.

A apresentação de 20 slides e 20 minutos (desenvolvida separadamente no Canva) demonstra aplicações da Álgebra Linear na Computação, culminando na recuperação vetorial usada em sistemas RAG.

## Estado atual

- **P0 (aprovada — ressalvas fechadas na P3)**: auditoria da base matemática e computacional, política de entradas finitas (`NaN`/`Inf`) e governança.
- **P1/P2 (consolidadas)**: vetorização por frequências, matriz termo-documento ($A \in \mathbb{R}^{m \times n}$ com documentos em colunas), produto escalar, norma euclidiana, similaridade do cosseno e ranking lexical ([01_busca_vetorial.ipynb](notebooks/01_busca_vetorial.ipynb)).
- **P3 (aprovada — ressalva fechada na P4)**: TF-IDF suavizado como transformação linear diagonal ($B = D_{\mathrm{IDF}} A$, $q_{\mathrm{TF-IDF}} = D_{\mathrm{IDF}} q$), núcleo, imagem, posto, inversa, geometria em $\mathbb{R}^2$, normalização de colunas e validação cruzada com `scikit-learn` ([02_tfidf_transformacoes_lineares.ipynb](notebooks/02_tfidf_transformacoes_lineares.ipynb), [figuras/p3/](figuras/p3/)).
- **P4 (validada na entrada da P5)**: matrizes de Gram ($G = A^T A$ vs. $A A^T$), simetria, semidefinição positiva, núcleo, posto, dependência linear, matriz de similaridade normalizada ($C = \hat{A}^T \hat{A}$), conexão TF-IDF ($B^T B = A^T D^2 A$), análise de complexidade $O(mn^2)/O(n^2)$ e três aplicações computacionais ([03_matrizes_de_gram.ipynb](notebooks/03_matrizes_de_gram.ipynb), [figuras/p4/](figuras/p4/)).
- **P5 (PASS)**: análise espectral de matrizes reais simétricas ($G = Q \Lambda Q^T$ via `np.linalg.eigh`) e PageRank clássico ($M r = r$, *dangling nodes*, iteração de potência, solução espectral e sistema linear) ([04_autovetores_pagerank.ipynb](notebooks/04_autovetores_pagerank.ipynb), [figuras/p5/](figuras/p5/)).
- **P6 (PASS)**: SVD econômica/completa ($A = U \Sigma V^T$), aproximação ótima de Eckart–Young–Mirsky ($A_k$), projetores ortogonais ($P_k = U_k U_k^T$), LSI ($Z = U_k^T B$) e compressão visual de fotografia real ([05_svd_lsi.ipynb](notebooks/05_svd_lsi.ipynb), [figuras/p6/](figuras/p6/)).
- **P7 (PASS)**: embeddings neurais multilíngues em CPU (`paraphrase-multilingual-MiniLM-L12-v2` ONNX via `fastembed`), busca vetorial exata ($s = \hat{D}^T \hat{q}$), cache determinístico SHA-256, projeção PCA 2D apenas para visualização e módulo multimodal (`src/multimodal.py`) ([06_embeddings_busca_semantica.ipynb](notebooks/06_embeddings_busca_semantica.ipynb), [figuras/p7/](figuras/p7/)).
- **P8 (PARTIAL — sem LLM ativa offline)**: arquitetura RAG modular (`src/rag/`), segmentação com rastreabilidade (`datasets/rag_computacao/`, 48 chunks), recuperação vetorial real, detecção de contexto insuficiente, proteção contra *prompt injection* e adaptadores opcionais para Ollama/API compatível ([07_rag.ipynb](notebooks/07_rag.ipynb), [figuras/p8/](figuras/p8/)).
- **P9 (PASS)**: métricas padronizadas (`src/metricas.py`), protocolo experimental pré-registrado sem vazamento (`datasets/avaliacao_p9/`, `dev`/`test`), comparação quantitativa M1–M4, tempos separados e análise de erros ([08_avaliacao_experimental.ipynb](notebooks/08_avaliacao_experimental.ipynb), [resultados/p9/](resultados/p9/), [figuras/p9/](figuras/p9/)).
- **Próximas fases (P10–P12)**: animações científicas com Manim, integração definitiva com a apresentação e auditoria final do projeto.

## Como executar

A partir da raiz do repositório, em Python 3.10 ou superior:

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# Opcional: validação cruzada independente com scikit-learn
python -m pip install -r requirements-dev.txt
# Opcional (P7-P9): embeddings neurais leves em CPU via ONNX Runtime
python -m pip install -r requirements-embeddings.txt
python -m unittest discover -s tests -v
python -m jupyter lab
```

**Windows (PowerShell ou Prompt de Comando):**

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
# Opcional: validação cruzada independente com scikit-learn
python -m pip install -r requirements-dev.txt
# Opcional (P7-P9): embeddings neurais leves em CPU via ONNX Runtime
python -m pip install -r requirements-embeddings.txt
python -m unittest discover -s tests -v
python -m jupyter lab
```

Abra qualquer notebook em `notebooks/` (`01` a `08`) e execute as células em ordem (os notebooks funcionam tanto quando abertos a partir da raiz quanto do diretório `notebooks/`).

## Documentação

- [Convenções e arquitetura inicial](docs/arquitetura.md)
- [Roadmap detalhado (P0–P12)](docs/roadmap.md)
- [Manifesto visual de figuras (P5–P9)](figuras/manifesto.json)
- [Relatório consolidado P5–P9](docs/validacao/P5-P9.md)
- Relatórios individuais: [P0](docs/validacao/P0.md), [P3](docs/validacao/P3.md), [P4](docs/validacao/P4.md), [P5](docs/validacao/P5.md), [P6](docs/validacao/P6.md), [P7](docs/validacao/P7.md), [P8](docs/validacao/P8.md), [P9](docs/validacao/P9.md)
- [Regras de colaboração para agentes de IA](AGENTS.md)

A matemática principal é implementada explicitamente com NumPy em `src/`, sem bibliotecas prontas de busca; o `scikit-learn` (`requirements-dev.txt`) é usado apenas como referência independente nos testes.
