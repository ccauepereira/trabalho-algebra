# P0 — Convenções e plano de integração

## Questão central

Como a Álgebra Linear permite representar, comparar, transformar e recuperar informações relevantes?

## Contrato matemático

- Vocabulário com m termos distintos e ordem determinística; n documentos.
- A ∈ R^(m×n): cada coluna é um documento; cada linha, um termo.
- q ∈ R^m: consulta codificada com o mesmo vocabulário.
- Produto escalar: qᵀd. Norma euclidiana: ||d||₂.
- Cosseno: qᵀd/(||q||₂||d||₂), definido apenas para vetores não nulos.
- Para implementação de ranking, pares com vetor nulo recebem escore 0 por convenção explícita, não por igualdade matemática. Consulta sem termos conhecidos retorna lista vazia.
- Empates preservam a ordem original dos documentos; a busca lexical retorna somente escores positivos.
- TF-IDF: a variante e o tratamento de consultas serão fixados na P3.
- Gram: G=AᵀA. A Gram de colunas unitárias contém os cossenos de pares não nulos.
- SVD: A=UΣVᵀ. Para LSI usaremos U_kᵀq e U_kᵀA, uma mesma projeção para consultas e documentos. A escolha de k e limitações serão documentadas.
- Embeddings neurais serão distinguidos de LSI; não pressupor superioridade em qualquer consulta.
- RAG: separar recuperação, montagem de contexto e geração. Sem LLM real, não chamar demonstração de recuperação de RAG completo.

## Roadmap

| Fase | Escopo | Slides |
|---|---|---|
| P0 | Convenções e arquitetura | todos |
| P1–P2 | BoW, vetores, matriz, produto, norma e cosseno | 5–8, 10 |
| P3 | TF-IDF e ranking lexical | 9–10 |
| P4–P5 | Gram, autovalores, diagonalização | 12–13 |
| P6 | SVD, projeções e LSI | 14–15 |
| P7–P8 | Embeddings e RAG | 16–18 |
| P9 | Avaliação de recuperação com relevância definida previamente | 19 |
| P10–P12 | Manim, integração e auditoria | vários |

A aplicação documental principal, o modelo de embeddings, a LLM e a paleta exata ainda serão definidos. A base inicial é sintética e pequena para conferência manual. Não publicamos credenciais, documentos privados ou resultados não executados.
