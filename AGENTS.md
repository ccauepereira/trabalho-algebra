# AGENTS.md — Guia de Colaboração para Agentes de IA

Este documento define as regras obrigatórias de colaboração para agentes de IA que atuarem no repositório `trabalho-algebra` (disciplina de Álgebra Linear do IFCE — Pedro Victor Holanda Cajazeiras e Iudison Marllow Lourenço Rodrigues).

O trabalho segue um fluxo colaborativo com divisão clara de responsabilidades:

- **Planejamento científico, arquitetura, formulação matemática e auditoria adversarial**: conduzidos em colaboração com o ChatGPT.
- **Execução, inspeção, implementação, testes, validação de notebooks e documentação técnica**: conduzidos pelo agente executor no repositório.

Nenhuma fase seguinte pode ser iniciada antes da conclusão e auditoria da fase atual.

---

## 1. Convenções Matemáticas

Todas as implementações, testes e notebooks devem respeitar estritamente este contrato:

1. **Vocabulário e espaço ambiente**:
   - O vocabulário possui $m$ termos distintos, ordenados de forma determinística por ordem lexicográfica Unicode (`sorted`).
   - Cada texto é representado como um vetor-coluna $d \in \mathbb{R}^m$.
   - Vetores de frequência de termos têm coordenadas em $\mathbb{Z}_{\ge 0}^m \subset \mathbb{R}_{\ge 0}^m$; esse conjunto **não** é um espaço vetorial por si só (não contém inversos aditivos nem é fechado sob escalares negativos). O espaço vetorial ambiente é $\mathbb{R}^m$.
2. **Matriz termo-documento**:
   - $A \in \mathbb{R}^{m \times n}$, onde **linhas são termos** ($m$) e **colunas são documentos** ($n$).
   - $A_{ij}$ representa o peso/frequência do termo $i$ no documento $j$.
   - A consulta $q \in \mathbb{R}^m$ usa exatamente o mesmo vocabulário e a mesma ordem de coordenadas.
3. **Operações fundamentais**:
   - Produto escalar canônico em $\mathbb{R}^m$: $u^T v = \sum_{i=1}^m u_i v_i$. Para $\alpha > 0$, $q^T(\alpha d) = \alpha(q^T d)$: a direção de $d$ é preservada, mas o efeito sobre o valor do produto escalar depende de $\alpha$ e do sinal de $q^T d$.
   - Norma euclidiana: $\|u\|_2 = \sqrt{u^T u}$.
   - Vetor normalizado (unitário), para $u \neq \mathbf{0}$: $\hat{u} = \frac{u}{\|u\|_2}$, com $\|\hat{u}\|_2 = 1$. A normalização L2 **não** é uma transformação linear em geral.
   - Similaridade do cosseno e interpretação angular, **matematicamente definidas apenas para vetores não nulos ($u \neq \mathbf{0}$ e $v \neq \mathbf{0}$)**:
     $$\operatorname{sim}(u, v) = \frac{u^T v}{\|u\|_2 \|v\|_2} = \hat{u}^T \hat{v} = \cos(\theta).$$
   - Ortogonalidade: $u \perp v \iff u^T v = 0$.
   - Produtos escalares em lote entre consulta e documentos: $A^T q \in \mathbb{R}^n$.
4. **Ponderação TF-IDF (contrato fixado na P3)**:
   - Term Frequency (TF): frequência absoluta $\mathrm{TF}(t_i, d_j) = A_{ij}$ (com $A_{ij} \ge 0$).
   - Document Frequency (DF): $\mathrm{df}_i = \sum_{j=1}^n \mathbf{1}[A_{ij} > 0]$, distinta da frequência total $\sum_j A_{ij}$.
   - Inverse Document Frequency (IDF) com logaritmo natural e suavização:
     $$w_i = \mathrm{IDF}(t_i) = 1 + \ln\left(\frac{n + 1}{\mathrm{df}_i + 1}\right) \ge 1.$$
   - Transformação linear diagonal (com $D_{\mathrm{IDF}} = \operatorname{diag}(w_1, \ldots, w_m)$ fixada pela coleção): $B = D_{\mathrm{IDF}} A$ e $q_{\mathrm{TF-IDF}} = D_{\mathrm{IDF}} q$, implementada via *broadcasting* (`w[:, None] * A`) sem materializar $D_{\mathrm{IDF}} \in \mathbb{R}^{m \times m}$.
   - Os pesos IDF são calculados **exclusivamente** a partir da coleção $A$; nunca recalcular IDF incluindo a consulta $q$ nem expandir o vocabulário em tempo de busca.
   - `ranking_tfidf` exige consulta baseada em frequências não negativas ($q \in \mathbb{R}_{\ge 0}^m$), enquanto `ponderar_consulta` permanece aceitando vetores reais genéricos em $\mathbb{R}^m$ por representar a transformação linear $x \mapsto D_{\mathrm{IDF}} x$.
5. **Matrizes de Gram e similaridade entre documentos (contrato fixado na P4)**:
   - Matriz de Gram dos documentos: $G = A^T A \in \mathbb{R}^{n \times n}$ ($G_{ij} = d_i^T d_j$), explicitamente diferenciada da matriz de Gram de características/termos $A A^T \in \mathbb{R}^{m \times m}$.
   - Matriz de similaridade do cosseno: $C = \hat{A}^T \hat{A}$, construída reutilizando `normalizar_colunas(A)` **sem clipping arbitrário** para preservar as propriedades algébricas de matriz de Gram (simetria e semidefinição positiva); colunas nulas produzem linha, coluna e diagonal iguais a `0.0`.
   - Sob ponderação TF-IDF ($B = D A$), vale $G_B = B^T B = A^T D^2 A$.
   - Na recuperação de itens relacionados (`documentos_semelhantes`), o próprio item consultado (`indice`) é sempre excluído dos resultados.
6. **Distinção explícita entre definição matemática e convenção computacional**:
   - Toda vez que o código adotar uma convenção que não seja uma identidade matemática universal, ela deve ser explicitamente documentada como **convenção computacional**.
   - **Entradas finitas**: todas as funções numéricas rejeitam `NaN` e `±Inf` com `ValueError`.
   - **Vetores nulos no cosseno**: matematicamente a razão $0/0$ e o ângulo são indefinidos; computacionalmente, `cosseno` e `escores_cosseno` retornam `0.0` quando alguma norma é nula.
   - **Normalização de colunas (`normalizar_colunas`)**: colunas nulas ($\|m_j\|_2 = 0$) são preservadas como colunas nulas por convenção computacional explícita.
   - **Coleção sem documentos ($n = 0$) no IDF**: $\mathrm{df}_i = 0$ e a fórmula suavizada produz $w_i = 1.0$.
   - **Estabilidade numérica do cosseno**: aplica-se recorte (`np.clip`) em $[-1.0, 1.0]$ em `cosseno` e `escores_cosseno` para neutralizar desvios de arredondamento IEEE 754 (ex.: `1.0000000000000002`), mas **não** em `matriz_similaridade_cosseno` ($C = \hat{A}^T \hat{A}$).
   - **Tokenização**: normalização Unicode NFC, `casefold()`, recomposição NFC e extração de sequências alfanuméricas Unicode (`[^\W_]+`), separando pontuação, hífens e sublinhados.
   - **Ordem do vocabulário**: ordem lexicográfica Unicode (`sorted`), não ordenação colacional linguística.
   - **Ranking lexical**: retorna até $k$ pares `(índice, escore)` com `escore > 0.0`; empates exatos preservam a ordem original dos documentos (`kind="stable"`); consultas sem termos no vocabulário produzem vetor nulo e lista vazia `[]`.
7. **Convenções reservadas para fases futuras (não implementar antes da fase autorizada)**:
   - Decomposição espectral (P5): $G = Q \Lambda Q^T$.
   - SVD (P6): $A = U \Sigma V^T$; em LSI, usar a mesma projeção $U_k^T q$ e $U_k^T A$.
   - Embeddings neurais devem ser claramente diferenciados de LSI.
   - RAG deve separar explicitamente recuperação, montagem de contexto e geração.

---

## 2. Regras de Implementação e Clean Code

- **KISS (Keep It Simple, Stupid)**: preferir soluções diretas, claras e fáceis de explicar em sala de aula.
- **DRY (Don't Repeat Yourself)**: reutilizar funções fundamentais (ex.: `norma` usando `produto_escalar`; `ranking_lexical` usando `escores_cosseno`).
- **SOLID quando aplicável**: funções pequenas com responsabilidade única e contratos de entrada/saída claros.
- **Sem overengineering**: não criar classes, fábricas, camadas de abstração ou frameworks internos desnecessários.
- **Transparência matemática**: implementar as fórmulas explicitamente com NumPy em `src/`; não esconder a álgebra linear em bibliotecas de busca ou ML prontas para a parte didática central.
- **Clareza para iniciantes**: nomes em português consistentes com o domínio acadêmico, docstrings objetivas, tipagem precisa (`ArrayLike`, `Sequence[str]`, retornos explícitos) e mensagens de erro informativas.
- **Alterações justificadas**: nunca refatorar código existente apenas por preferência estética. Toda mudança deve corrigir um problema real, melhorar rigor/clareza objetiva ou atender a um requisito da fase atual.
- **Escopo estrito**: nunca antecipar fases futuras (ex.: não adicionar TF-IDF, SVD, embeddings, RAG ou Manim durante P0).
- **Portabilidade Windows/Linux**:
  - Usar `pathlib.Path` em vez de caminhos concatenados com `/` ou `\`.
  - Especificar `encoding="utf-8"` quando ler ou gravar arquivos de texto.
  - Garantir que notebooks funcionem tanto a partir da raiz do repositório quanto de `notebooks/`.

---

## 3. Regras de Testes e Validação

- Utilizar `unittest` (biblioteca padrão do Python), executável com:
  ```bash
  python -m unittest discover -s tests -v
  ```
- Toda função em `src/` deve ter testes cobrindo:
  1. Casos nominais com conferência manual (exemplos pequenos verificáveis no papel);
  2. Casos de fronteira (dimensões incompatíveis, rank incorreto, vetores nulos, coleções vazias, vocabulários vazios, termos fora do vocabulário, `k = 0`, `k < 0`, tipos inválidos);
  3. Propriedades matemáticas (simetria, invariância por escalar positivo, inversão por escalar negativo, ortogonalidade, relação com vetores normalizados, comportamento com coordenadas negativas em $\mathbb{R}^m$);
  4. Estabilidade de empates;
  5. Validação cruzada contra operações equivalentes do NumPy (`np.dot`, `np.linalg.norm`, etc.) e, quando aplicável, bibliotecas de referência independentes (como `scikit-learn` em `requirements-dev.txt`, nunca como implementação principal) com tolerâncias numéricas explícitas (`rtol=1e-12, atol=1e-12`).
- **Validação obrigatória de notebooks**:
  - Validar schema `nbformat` v4;
  - Conferir sintaxe das fórmulas LaTeX em células Markdown (sem escapes duplos `\\` em comandos e delimitadores `$` balanceados) — **sem confundir verificação textual com inspeção visual efetiva** em JupyterLab/navegador; registrar explicitamente o que pôde ou não ser inspecionado visualmente;
  - Executar integralmente em ordem do início ao fim **a partir da raiz** e **a partir de `notebooks/`**, sem erros;
  - Conferir que todos os valores numéricos exibidos correspondem exatamente às fórmulas e explicações no texto;
  - Manter o foco do notebook em Álgebra Linear aplicada à Recuperação da Informação (não transformar em tutorial genérico de Python).

---

## 4. Restrições Científicas e Separação entre Hipóteses e Resultados

- **Proibido fabricar resultados**: nunca inventar saídas de testes, números de execução, métricas de avaliação, gráficos ou afirmações não verificadas.
- **Separação estrita entre hipóteses e resultados**:
  - **Hipóteses / expectativas / planos**: devem ser formulados explicitamente como hipóteses ou objetivos futuros (ex.: "espera-se que TF-IDF reduza o peso de termos muito frequentes").
  - **Resultados observados**: somente o que foi efetivamente executado no ambiente real, com registro do comando, versão das dependências e saída obtida.
- **Coleções didáticas vs. experimentos**: exemplos pequenos criados para conferência manual não são benchmarks e não sustentam alegações comparativas de desempenho.
- **Sem alegações indevidas de superioridade**: nunca afirmar que TF-IDF, LSI ou embeddings são universalmente superiores em qualquer consulta.
- **Honestidade sobre RAG**: sem uma etapa real de geração com LLM, nunca chamar um pipeline de recuperação vetorial de "RAG completo".

---

## 5. Fluxo de Git e Commits

- **Branch de trabalho**: `main` (conforme convenção atual do repositório).
- **Sincronização segura**: antes de editar e antes de enviar alterações, inspecionar `git status`, executar `git fetch` e sincronizar com `git merge --ff-only origin/main` (ou `git pull --ff-only`).
- **Proibições absolutas**:
  - Nunca usar `git push --force` ou `--force-with-lease` na `main`;
  - Nunca sobrescrever, descartar ou reverter alterações locais de outros colaboradores sem autorização explícita;
  - Nunca commitar `.venv/`, `__pycache__/`, `.env`, credenciais, chaves de API, dados privados ou artefatos temporários de build/renderização.
- **Commits**:
  - Mensagens claras e descritivas em formato convencional (`docs:`, `fix:`, `test:`, `feat:`, `chore:`);
  - Cada commit deve representar um conjunto coerente, testado e auditável de alterações.
- **Notebooks no Git**: manter notebooks salvos sem saídas binárias volumosas embutidas (ou apenas quando explicitamente exigido), garantindo reprodutibilidade integral a partir das células de código.

---

## 6. Requisitos de Auditoria

Cada fase $P_k$ do roadmap (`docs/roadmap.md`) somente é considerada concluída quando:

1. Todos os testes automatizados passam sem falhas;
2. Todos os notebooks da fase executam integralmente da raiz e de `notebooks/`;
3. Fórmulas matemáticas e implementações são verificadas uma contra a outra;
4. Existe relatório de validação atualizado em `docs/validacao/P<k>.md` contendo:
   - Estado inicial (branch, commit, ambiente, dependências);
   - Problemas encontrados;
   - Correções realizadas e justificativas;
   - Testes executados e resultados reais;
   - Validação de notebooks;
   - Limitações conhecidas;
   - Arquivos modificados;
   - Decisões técnicas;
   - Pendências e recomendações para a fase seguinte;
5. O veredito (`PASS`, `PARTIAL` ou `FAIL`) é submetido à auditoria independente antes da autorização da fase seguinte.
