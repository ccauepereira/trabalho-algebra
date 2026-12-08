# Recuperação da Informação — Álgebra Linear aplicada à Computação

Projeto acadêmico para a disciplina de Álgebra Linear do IFCE, apresentado por **Pedro Victor Holanda Cajazeiras** e **Iudison Marllow Lourenço Rodrigues**.

A apresentação acadêmica de 20 slides e 20 minutos (em LaTeX Beamer, com primeira prova visual piloto de 5 slides concluída) demonstra aplicações da Álgebra Linear na Computação, culminando na recuperação vetorial usada em sistemas RAG.

## Notebooks principais (versão consolidada)

Os oito notebooks das fases incrementais P0–P9 foram preservados no arquivo histórico ([notebooks/arquivo_fases_p0_p9/](notebooks/arquivo_fases_p0_p9/)) e reconstruídos em **exatamente dois notebooks definitivos**, um por apresentador:

1. **[notebooks/01_iudison_fundamentos.ipynb](notebooks/01_iudison_fundamentos.ipynb)** — *Iudison Marllow Lourenço Rodrigues* (Slides 1–10): Recuperação da Informação, introdução ao RAG, aplicações, *Bag of Words*, vetores, matriz termo-documento, produto escalar, norma, similaridade do cosseno e buscador interativo.
2. **[notebooks/02_pedro_aplicacoes.ipynb](notebooks/02_pedro_aplicacoes.ipynb)** — *Pedro Victor Holanda Cajazeiras* (Slides 11–20): TF-IDF como transformação linear diagonal, matrizes de Gram, imagens reais, recomendação, autovalores/PageRank, SVD, reconstrução de fotografias, projeções, LSI, embeddings neurais, RAG auditável e comparação experimental P9.

## Estado atual

- **Núcleo científico (P0–P7, P9 — PASS; P8 RAG — PARTIAL offline):** 77 testes automatizados (76 `ok`, 1 `skipped` pela ausência de LLM local ativa offline), relatório em [docs/validacao/CONSOLIDACAO_CIENTIFICA_FINAL.md](docs/validacao/CONSOLIDACAO_CIENTIFICA_FINAL.md).
- **Consolidação audiovisual e primeira prova visual (LaTeX Beamer):** 8 ilustrações (`GEN-01`–`GEN-08`) e 4 vídeos (`FLOW-01`–`FLOW-04`) auditados, figuras prioritárias `REC-*` reconstruídas em PNG/SVG/PDF e **5 slides-piloto** compilados e inspecionados visualmente em [apresentacao/piloto_beamer/piloto_5_slides.pdf](apresentacao/piloto_beamer/piloto_5_slides.pdf) (aguardando aprovação humana para os 20 slides definitivos).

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

Abra os dois notebooks principais em `notebooks/` (`01_iudison_fundamentos.ipynb` e `02_pedro_aplicacoes.ipynb`) e execute as células em ordem (ambos funcionam tanto quando abertos a partir da raiz quanto do diretório `notebooks/`).

## Documentação

- [Auditoria científica final (P0–P9), estado do RAG e limitações](docs/validacao/CONSOLIDACAO_CIENTIFICA_FINAL.md)
- [Auditoria visual das imagens e vídeos](apresentacao/validacao/auditoria_audiovisual.md)
- [Estratégia multimídia, mapeamento slides–notebooks e instruções](apresentacao/piloto_beamer/ESTRATEGIA_MULTIMIDIA_E_MAPEAMENTO.md)
- [Manifesto audiovisual atualizado (v2.0.0)](apresentacao/planejamento_visual/manifesto.json)
- [Convenções e arquitetura inicial](docs/arquitetura.md)
- [Roadmap detalhado (P0–P12)](docs/roadmap.md)
- [Relatório consolidado P5–P9](docs/validacao/P5-P9.md)
- Relatórios individuais: [P0](docs/validacao/P0.md), [P3](docs/validacao/P3.md), [P4](docs/validacao/P4.md), [P5](docs/validacao/P5.md), [P6](docs/validacao/P6.md), [P7](docs/validacao/P7.md), [P8](docs/validacao/P8.md), [P9](docs/validacao/P9.md)
- [Regras de colaboração para agentes de IA](AGENTS.md)

A matemática principal é implementada explicitamente com NumPy em `src/`, sem bibliotecas prontas de busca; o `scikit-learn` (`requirements-dev.txt`) é usado apenas como referência independente nos testes.
