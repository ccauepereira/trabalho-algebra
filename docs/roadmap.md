# Roadmap do Projeto (P0–P12)

Projeto acadêmico da disciplina de Álgebra Linear do IFCE: **Recuperação da Informação — da representação vetorial ao RAG**.

- **Apresentadores**: Pedro Victor Holanda Cajazeiras e Iudison Marllow Lourenço Rodrigues.
- **Apresentação**: 20 slides, 20 minutos (slides produzidos separadamente no Canva).
- **Questão central**: *Como a Álgebra Linear permite representar, comparar, transformar e recuperar informações relevantes?*

---

## Visão Geral das Fases

| Fase | Nome | Foco em Álgebra Linear | Slides | Status |
|---|---|---|---|---|
| **P0** | Auditoria da base matemática e computacional | Contrato matemático, convenções e validação da base inicial | Todos | Aprovada (ressalvas fechadas na P3) |
| **P1** | Representação vetorial e matriz termo-documento | Vetores em $\mathbb{R}^m$, coordenadas, matrizes $A \in \mathbb{R}^{m \times n}$ | 5–6 | Consolidada |
| **P2** | Produto escalar, norma, cosseno e ranking lexical | Produto interno, norma euclidiana, ângulo, ortogonalidade, $A^T q$ | 7–8, 10 | Consolidada |
| **P3** | Ponderação TF-IDF e transformações lineares diagonais | Transformação linear $T(x)=D_{\mathrm{IDF}}x$, núcleo, imagem, posto, inversa, normalização de colunas | 9–10 | Aprovada (ressalva fechada na P4) |
| **P4** | Matriz de Gram e similaridade documento-documento | Produto matricial $G = A^T A$, simetria, semidefinição positiva, núcleo, posto, $C = \hat{A}^T\hat{A}$ e aplicações | 12 | Validada na entrada da P5 |
| **P5** | Autovalores, autovetores, diagonalização e PageRank | Teorema espectral ($G = Q \Lambda Q^T$), $M v = \lambda v$, PageRank ($M r = r$) | 12–13 | Concluída (PASS) |
| **P6** | SVD, aproximação de posto reduzido e LSI | $A = U \Sigma V^T$, projeções ortogonais ($U_k^T q$, $U_k^T A$), posto $k$, Eckart–Young–Mirsky | 14–15 | Concluída (PASS) |
| **P7** | Embeddings neurais e busca semântica | Espaços vetoriais densos, geometria de similaridade, comparação com LSI | 16 | Concluída (PASS) |
| **P8** | Arquitetura RAG (Recuperação + Contexto + Geração) | Busca vetorial como motor de recuperação em sistemas RAG | 17–18 | Parcial (PARTIAL — sem LLM local ativa) |
| **P9** | Avaliação experimental reproduzível | Métricas de recuperação sobre coleção com relevância definida previamente | 19 | Concluída (PASS) |
| **P10** | Animações científicas com Manim | Visualização geométrica de vetores, ângulos, projeções e SVD | Vários | Pendente |
| **P11** | Integração narrativa e alinhamento com slides | Coesão entre notebooks, figuras, animações e roteiro de 20 minutos | Todos | Pendente |
| **P12** | Auditoria final e preparação de entrega | Verificação ponta a ponta de reprodutibilidade, rigor e documentação | Todos | Pendente |

---

## Detalhamento por Fase

### P0 — Auditoria da base matemática e computacional
- **Escopo**: inspecionar o repositório inicial, sincronizar a `main`, validar rigorosamente a base matemática e computacional já existente (`src/vetores.py`, `tests/test_vetores.py`, `notebooks/01_busca_vetorial.ipynb`), corrigir falhas comprovadas, ampliar cobertura de testes e estabelecer regras de governança (`AGENTS.md`, `docs/roadmap.md`, `docs/validacao/P0.md`).
- **Critério de aprovação**: testes 100% verdes, notebook executando da raiz e de `notebooks/` com LaTeX válido, documentação reproduzível e relatório de validação auditado.

### P1 — Representação vetorial (Bag of Words) e matriz termo-documento
- **Escopo**: consolidar tokenização determinística, vocabulário em ordem fixa, vetorização por frequências e construção de $A \in \mathbb{R}^{m \times n}$ com documentos em colunas.
- **Observação**: o núcleo mínimo de P1 já está presente na base inicial e foi auditado em P0.

### P2 — Produto escalar, norma euclidiana, cosseno e ranking lexical
- **Escopo**: consolidar $u^T v$, $\|u\|_2$, $\operatorname{sim}(q, d) = \frac{q^T d}{\|q\|_2 \|d\|_2}$, cálculo em lote via $A^T q$, tratamento explícito de vetores nulos, ortogonalidade e ranking estável.
- **Observação**: o núcleo mínimo de P2 já está presente na base inicial (`src/vetores.py` e `notebooks/01_busca_vetorial.ipynb`) e foi auditado em P0.

### P3 — Ponderação TF-IDF e ranking lexical ponderado
- **Escopo**: fixar formalmente a variante de TF e IDF (incluindo suavização, tratamento de $\text{df}=0$ e termos fora do vocabulário na consulta), interpretar a ponderação como multiplicação por matriz diagonal, implementar em `src/`, testar propriedades e criar notebook didático comparando BoW puro e TF-IDF.
- **Restrição**: não pressupor que TF-IDF melhora toda e qualquer consulta sem evidência.

### P4 — Matriz de Gram e relações documento-documento
- **Escopo**: introduzir normalização explícita de colunas ($\hat{A}$) e a matriz de Gram $G = A^T A$ (e $\hat{G} = \hat{A}^T \hat{A}$ com cossenos entre documentos não nulos), verificando simetria ($G = G^T$), entradas diagonais e interpretação geométrica.

### P5 — Autovalores, autovetores e diagonalização
- **Escopo**: explorar propriedades espectrais da matriz de Gram simétrica ($G = Q \Lambda Q^T$), conectando autovalores não negativos, direções principais ortogonais e preparação conceitual para a SVD.

### P6 — Decomposição em Valores Singulares (SVD), projeções e LSI
- **Escopo**: implementar e explicar $A = U \Sigma V^T$, aproximação de posto $k$ ($A_k = U_k \Sigma_k V_k^T$), projeção consistente de documentos ($U_k^T A$) e consultas ($U_k^T q$) no mesmo subespaço latente, escolha de $k$, sinonímia/polissemia e limitações do LSI.

### P7 — Embeddings neurais e busca semântica
- **Escopo**: definir modelo de embeddings (reproduzível e documentado), contrastar geometricamente e conceitualmente embeddings densos com representações esparsas e LSI, sem assumir superioridade universal em qualquer consulta.

### P8 — Arquitetura RAG (Retrieval-Augmented Generation)
- **Escopo**: demonstrar o papel da busca vetorial dentro de um sistema RAG, separando explicitamente três camadas: (1) recuperação vetorial, (2) montagem de contexto com rastreabilidade de fontes e (3) geração por LLM.
- **Restrição**: se não houver chamada real a uma LLM executada, nomear o artefato como demonstração de recuperação e montagem de contexto, nunca como "RAG completo".

### P9 — Avaliação experimental reproduzível
- **Escopo**: construir ou adotar uma coleção documental adequada ao tema (a ser definida), estabelecer julgamentos de relevância **antes** da execução dos experimentos, medir métricas de recuperação (ex.: Precision@k, Recall@k, MRR/NDCG conforme definição da fase) e reportar sucessos e falhas de cada método.

### P10 — Animações científicas com Manim
- **Escopo**: desenvolver scripts Manim reproduzíveis para visualizar os conceitos-chave de Álgebra Linear (vetores no plano/espaço, ângulo e cosseno, projeção ortogonal, transformação linear e SVD/redução de dimensionalidade), com paleta visual alinhada aos slides do Canva.

### P11 — Integração narrativa e alinhamento com a apresentação
- **Escopo**: revisar toda a sequência didática de notebooks, figuras exportadas, animações e exemplos, assegurando coerência de notação, progressão conceitual e adequação ao tempo de 20 minutos (20 slides).

### P12 — Auditoria final e encerramento
- **Escopo**: executar bateria completa de testes, reexecutar todos os notebooks do zero em ambiente limpo, verificar portabilidade, checar ausência de dados sensíveis ou resultados fabricados e emitir relatório final consolidado em `docs/validacao/P12.md`.
