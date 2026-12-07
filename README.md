# Recuperação da Informação — Álgebra Linear aplicada à Computação

Projeto didático para a disciplina de Álgebra Linear do IFCE. A apresentação de 20 slides e 20 minutos terá como culminação a recuperação vetorial usada em RAG.

## Estado atual

- P0: convenções e arquitetura.
- P1/P2: vetorização por frequências, matriz termo-documento, produto escalar, normas, cosseno e ranking.
- Próximas fases: TF-IDF, Gram, autovetores, SVD/LSI, embeddings, RAG, experimentos e animações Manim.
- A coleção desta fase é apenas um exemplo didático, não um benchmark.

## Executar

A partir da raiz, em Python 3.10 ou superior:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS; Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m jupyter lab
```

Abra `notebooks/01_busca_vetorial.ipynb` e execute as células em ordem.

A matemática é implementada explicitamente com NumPy, sem bibliotecas de busca. Consulte [convenções e plano](docs/arquitetura.md).
