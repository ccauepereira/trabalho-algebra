# Recuperação da Informação — Álgebra Linear aplicada à Computação

Projeto acadêmico para a disciplina de Álgebra Linear do IFCE, apresentado por **Pedro Victor Holanda Cajazeiras** e **Iudison Marllow Lourenço Rodrigues**.

A apresentação de 20 slides e 20 minutos (desenvolvida separadamente no Canva) demonstra aplicações da Álgebra Linear na Computação, culminando na recuperação vetorial usada em sistemas RAG.

## Estado atual

- **P0 (aprovada — ressalvas fechadas na P3)**: auditoria da base matemática e computacional, política de entradas finitas (`NaN`/`Inf`) e governança.
- **P1/P2 (consolidadas)**: vetorização por frequências, matriz termo-documento ($A \in \mathbb{R}^{m \times n}$ com documentos em colunas), produto escalar, norma euclidiana, similaridade do cosseno e ranking lexical ([01_busca_vetorial.ipynb](notebooks/01_busca_vetorial.ipynb)).
- **P3 (aprovada — ressalva fechada na P4)**: TF-IDF suavizado como transformação linear diagonal ($B = D_{\mathrm{IDF}} A$, $q_{\mathrm{TF-IDF}} = D_{\mathrm{IDF}} q$), núcleo, imagem, posto, inversa, geometria em $\mathbb{R}^2$, normalização de colunas e validação cruzada com `scikit-learn` ([02_tfidf_transformacoes_lineares.ipynb](notebooks/02_tfidf_transformacoes_lineares.ipynb), [figuras/p3/](figuras/p3/)).
- **P4 (concluída — em auditoria)**: matrizes de Gram ($G = A^T A$ vs. $A A^T$), simetria, semidefinição positiva, núcleo, posto, dependência linear, matriz de similaridade normalizada ($C = \hat{A}^T \hat{A}$), conexão TF-IDF ($B^T B = A^T D^2 A$), análise de complexidade $O(mn^2)/O(n^2)$ e três aplicações computacionais (documentos relacionados, recuperação de imagens por histograma RGB e recomendação item-item) ([03_matrizes_de_gram.ipynb](notebooks/03_matrizes_de_gram.ipynb), [figuras/p4/](figuras/p4/)).
- **Próximas fases (P5–P12)**: autovetores/diagonalização espectral, SVD/LSI, embeddings, RAG, avaliação experimental e animações científicas com Manim.
- As coleções atuais são exemplos didáticos para conferência manual e demonstração de propriedades algébricas, não benchmarks experimentais.

## Como executar

A partir da raiz do repositório, em Python 3.10 ou superior:

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# Opcional: validação cruzada independente com scikit-learn
python -m pip install -r requirements-dev.txt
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
python -m unittest discover -s tests -v
python -m jupyter lab
```

Abra [01_busca_vetorial.ipynb](notebooks/01_busca_vetorial.ipynb), [02_tfidf_transformacoes_lineares.ipynb](notebooks/02_tfidf_transformacoes_lineares.ipynb) ou [03_matrizes_de_gram.ipynb](notebooks/03_matrizes_de_gram.ipynb) e execute as células em ordem (os notebooks funcionam tanto quando abertos a partir da raiz quanto do diretório `notebooks/`).

## Documentação

- [Convenções e arquitetura inicial](docs/arquitetura.md)
- [Roadmap detalhado (P0–P12)](docs/roadmap.md)
- [Relatório de validação da P0](docs/validacao/P0.md)
- [Relatório de validação da P3](docs/validacao/P3.md)
- [Relatório de validação da P4](docs/validacao/P4.md)
- [Regras de colaboração para agentes de IA](AGENTS.md)

A matemática principal é implementada explicitamente com NumPy em `src/`, sem bibliotecas prontas de busca; o `scikit-learn` (`requirements-dev.txt`) é usado apenas como referência independente nos testes.
