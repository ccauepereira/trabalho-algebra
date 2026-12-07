# Recuperação da Informação — Álgebra Linear aplicada à Computação

Projeto acadêmico para a disciplina de Álgebra Linear do IFCE, apresentado por **Pedro Victor Holanda Cajazeiras** e **Iudison Marllow Lourenço Rodrigues**.

A apresentação de 20 slides e 20 minutos (desenvolvida separadamente no Canva) demonstra aplicações da Álgebra Linear na Computação, culminando na recuperação vetorial usada em sistemas RAG.

## Estado atual

- **P0 (concluída — em auditoria)**: auditoria da base matemática e computacional, correções de rigor, ampliação de testes, validação integral do notebook e documentação de governança.
- **Núcleo P1/P2 (validado em P0)**: vetorização por frequências, matriz termo-documento ($A \in \mathbb{R}^{m \times n}$ com documentos em colunas), produto escalar, norma euclidiana, similaridade do cosseno e ranking lexical.
- **Próximas fases (P3–P12)**: TF-IDF, matriz de Gram, autovetores/diagonalização, SVD/LSI, embeddings, RAG, avaliação experimental e animações científicas com Manim.
- A coleção atual é apenas um exemplo didático sintético para conferência manual, não um benchmark experimental.

## Como executar

A partir da raiz do repositório, em Python 3.10 ou superior:

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m jupyter lab
```

**Windows (PowerShell ou Prompt de Comando):**

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m jupyter lab
```

Abra [01_busca_vetorial.ipynb](notebooks/01_busca_vetorial.ipynb) e execute as células em ordem (o notebook funciona tanto quando aberto a partir da raiz quanto do diretório `notebooks/`).

## Documentação

- [Convenções e arquitetura inicial](docs/arquitetura.md)
- [Roadmap detalhado (P0–P12)](docs/roadmap.md)
- [Relatório de validação da P0](docs/validacao/P0.md)
- [Regras de colaboração para agentes de IA](AGENTS.md)

A matemática é implementada explicitamente com NumPy, sem bibliotecas de busca prontas.
