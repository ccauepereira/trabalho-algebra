# Inspeção visual e editabilidade — S0

## Escopo e método

Foram comparadas três propostas independentes, cada uma com os mesmos seis conteúdos (slides 01, 03, 08, 09, 14 e 17): **A — Livro-texto editorial**, **B — Atlas matemático** e **C — Editorial computacional**. A inspeção cobre os 18 PNGs a 1601 × 900 px, a folha de contato e a leitura estrutural dos três PPTX. Os três PDFs foram renderizados com LibreOffice e conferidos com `pdfinfo`; cada um contém seis páginas. Não foi feita reprodução interativa em Microsoft PowerPoint.

Os pontos revisados foram hierarquia, contraste, alinhamento, margens, colisões, corte, tamanho de texto, relação texto/figura, consistência entre páginas, legibilidade matemática e editabilidade do arquivo Office. Corrigimos colisões no slide 03, posição do conteúdo no fluxo RAG e geometria da projeção vetorial. A fórmula de cosseno usa valores calculados para `q=(1,0,1)` e `d₁=(2,0,3)`: produto interno 5, normas `√2` e `√13`, cosseno `5/√26 ≈ 0,9806`; a projeção está no plano x₁–x₃ e o ângulo é aproximadamente 11,3°.

## Pontuação comparativa

Escala de 0 a 10. Os pesos reproduzem os critérios definidos para S0; o total é a soma ponderada. São notas provisórias para comparação, não critérios automáticos de aprovação.

| Critério | Peso | A | B | C |
|---|---:|---:|---:|---:|
| Qualidade visual | 25% | 7,3 | 7,1 | 7,0 |
| Imagens e evidência visual | 20% | 6,7 | 6,5 | 6,8 |
| Matemática e fórmulas | 20% | 8,2 | 8,2 | 8,2 |
| Clareza pedagógica | 15% | 7,5 | 7,4 | 7,5 |
| Legibilidade/interface | 10% | 7,4 | 7,1 | 7,5 |
| Editabilidade | 10% | 8,8 | 8,8 | 8,8 |
| **Total ponderado** | **100%** | **7,55** | **7,42** | **7,51** |

### Evidências por direção

- **A — Livro-texto editorial (7,55):** maior afinidade com uma capa editorial matemática, respiro amplo, serifa e malha vetorial. Contraste bom e fórmulas centrais claras. As seis capturas no slide 03 são pequenas; o título lateral rotacionado fica parcialmente encostado à borda. A consistência é boa, mas a repetição da mesma grade 3×2 limita variedade de ritmo.
- **B — Atlas matemático (7,42):** paleta marinho/amarelo tem boa presença e associa diretamente aos vetores. As capturas claras contrastam com o fundo escuro, mas parecem cartões colados e o slide 03 fica denso. O texto do subtítulo continua legível em apresentação grande, com pouco espaço para crescer sem reequilibrar a página.
- **C — Editorial computacional (7,51):** boa legibilidade, barra vertical e tipografia sem serifa produzem linguagem técnica clara. A área de conteúdo mantém mais neutralidade para gráficos. É a direção menos singular visualmente e se aproxima de A na composição geral; a barra amarela precisa de uma função semântica mais forte que simples moldura.

### Limites comuns observados

- A grade de seis capturas no slide 03 prova a existência de interfaces reais, mas textos dentro das capturas não são legíveis em tamanho de projeção. Para a apresentação definitiva, escolher duas ou três imagens grandes e deixar as demais para exemplos orais ou material de apoio.
- As imagens de Google, YouTube e NVIDIA são capturas de páginas oficiais, sem licença aberta verificada. A fotografia do exemplo SVD vem de uma amostra CC0 documentada no projeto. O catálogo lista autoria, URL, licença/condição e função pedagógica por ativo. Capturas sem autorização devem ser substituídas ou liberadas antes de qualquer distribuição externa.
- O slide 03 compara produtos e tarefas observáveis; não infere algoritmos proprietários. A figura de ranking do projeto é um experimento didático da P3, não benchmark. A UI NVIDIA é uma captura da documentação oficial, não uma execução de RAG deste trabalho.
- O PDF local mostrava radicais OMML com posição irregular no LibreOffice. As linhas `‖q‖₂=√2`, `‖d₁‖₂=√13` e `sim(q,d₁)=5/√26` passaram a texto matemático editável com fonte comum para melhorar a leitura no PDF. Equações centrais em LaTeX foram convertidas a OMML. A aparência e a reprodução das equações no PowerPoint ainda precisam de confirmação em Microsoft PowerPoint.
- O fade de entrada do grupo `retrieval-context-group` está presente nos três PPTX como animação nativa XML, com gatilho por clique. A estrutura foi inspecionada, mas o playback em PowerPoint não foi observado; o PDF não contém animação.

## Evidências de editabilidade e exportação

Leitura XML dos pacotes `.pptx` (sem abrir ou alterar os originais) encontrou:

| Deck | Slides | Formas e caixas de texto | Imagens incorporadas | Blocos OMML | Grupos de animação |
|---|---:|---:|---:|---:|---:|
| A | 6 | 197 | 11 | 10 | 1 |
| B | 6 | 195 | 11 | 10 | 1 |
| C | 6 | 198 | 11 | 10 | 1 |

Textos, linhas, setas, molduras e elementos dos diagramas foram convertidos em formas DrawingML. Imagens e figuras incorporadas continuam como objetos de imagem e não são editáveis pixel a pixel. As dez equações principais por deck estão em OMML; as demais expressões no slide 08 são texto editável. Os PDFs têm seis páginas cada e há 18 PNGs individuais na resolução 1601 × 900, além da folha comparativa. Isso verifica a estrutura e a exportação local, não a compatibilidade perfeita em todos os aplicativos Office.

## Plano de prototipagem visual

1. Comparar a [folha de contato](folha_18_prototipos.png) e abrir os slides individuais, em especial 01 (capa), 03 (imagens), 08 (cosseno), 14 (SVD) e 17 (fluxo RAG). Escolher A, B, C ou indicar elementos a combinar; nenhuma direção é escolhida automaticamente.
2. Com a direção indicada, fazer uma rodada curta de refinamento só em 01, 03 e 08: estabilizar tipografia e escala, reduzir e ampliar imagens reais e eliminar padrões ainda parecidos com slides genéricos. Trocar capturas que não possam ser reutilizadas.
3. Conferir o PPTX em PowerPoint: abertura sem aviso, fontes, OMML, objetos selecionáveis e animação por clique. Gerar PDF de referência no próprio PowerPoint ou validar compatibilidade com LibreOffice.
4. Revisar novamente folha de contato e versões em tela cheia, assinar os créditos e congelar o sistema visual. Somente após essa decisão iniciar a produção final de 20 slides.

Esta inspeção não escolhe uma proposta vencedora e não inicia a produção dos 20 slides.
