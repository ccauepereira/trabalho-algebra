# Datasets do Projeto `trabalho-algebra`

Este diretório armazena coleções documentais reproduzíveis, acompanhadas de seus manifestos de procedência, licença e estrutura.

## Subdiretórios

1. **`rag_computacao/` (P8 — Arquitetura RAG)**:
   - Coleção técnica e científica em português composta por 6 documentos estruturados em seções sobre Álgebra Linear, Recuperação da Informação, PageRank, SVD/LSI, Embeddings Neurais, RAG e convenções metodológicas do projeto no IFCE.
   - **Nota de procedência**: devido ao ambiente offline sem acesso direto aos PDFs oficiais do portal do IFCE — e seguindo a regra estrita de **não inventar conteúdo institucional nem apresentar normas desatualizadas como vigentes** — adotou-se uma coleção técnica autoral e aberta sobre Computação e Álgebra Linear, com procedência integralmente documentada em [`rag_computacao/manifesto.json`](rag_computacao/manifesto.json).
2. **`avaliacao_p9/` (P9 — Experimentação Científica)**:
   - Coleção reproduzível de avaliação de recuperação textual em português com corpus, consultas categorizadas (divididas em conjunto de desenvolvimento `dev` para ajuste de $k$ no LSI e conjunto de avaliação `test` sem vazamento) e julgamentos graduados de relevância (0, 1, 2) definidos **antes** da execução dos experimentos.
