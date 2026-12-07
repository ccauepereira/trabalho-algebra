# Design system científico S0

## Referência editorial

**Álgebra Linear**, Alfredo Steinbruch e Paulo Winterle, 2ª edição, Pearson Makron Books, 1987. O registro bibliográfico do Google Books informa edição, editora e 583 páginas; o catálogo do IFTM confirma autoria e edição. A imagem consultada é uma digitalização hospedada na página da Biblioteca de Engenharia Elétrica da UFAM. A imagem foi usada para amostrar cores e estudar o motivo geométrico; não foi incorporada aos slides nem redistribuída.

Fonte da imagem de capa: [biblioteca de Engenharia Elétrica da UFAM](https://eng-eletrica-ufam.webnode.page/biblioteca/eng-eletrica-eletronica/a1%C2%B0-periodo/iem012-algebra-linear-i/). Metadados editoriais: [Google Books](https://books.google.com.br/books?id=q36CPgAACAAJ) e [catálogo IFTM](https://biblioteca.iftm.edu.br/Acervo/Detalhe/263).

## Paleta amostrada

As cores principais foram amostradas diretamente do arquivo consultado (690 × 992 px), que tem variação própria de digitalização. Os HEX abaixo representam as áreas dominantes, não uma especificação oficial do editor.

| Papel | Cor | Uso |
|---|---|---|
| Azul profundo | `#032D4E` | Texto principal, planos do Atlas, diagramas |
| Amarelo da capa | `#F8E008` | Ênfase, vetores, realce de etapa e filetes |
| Papel claro | `#F7F5EE` | Fundo editorial |
| Branco | `#FFFFFF` | Contraste sobre azul e área de imagem |
| Grafite | `#17232D` | Texto de apoio em fundos claros |
| Cinza de apoio | `#66727B` | Legendas e informações secundárias |

Contrastes calculados pela fórmula WCAG para cores sólidas: azul/papel ≈ 12,3:1; azul/amarelo ≈ 8,4:1; branco/azul ≈ 13,3:1; grafite/papel ≈ 13,6:1. Capturas e gráficos mantêm suas cores originais; não se assume que o contraste medido do fundo descreva o contraste dentro das imagens.

## Tipografia

- Títulos editoriais: `Cambria` (no Linux, o LibreOffice resolve para Caladea).
- Texto e interface: `Calibri` (no Linux, Carlito).
- Matemática no PowerPoint: `Cambria Math`; para edição e validação, fórmulas estruturais são OMML. A prévia vetorial é fallback.
- A composição foi feita em unidades SVG de 1280 × 720 (16:9). Fontes Office foram escolhidas por disponibilidade comum, não por aparência em navegador.
- O ambiente não tem Cambria/Cambria Math originais; antes da versão definitiva, é necessário validar em PowerPoint com fontes Office ou decidir explicitamente um substituto licenciado e distribuído.

## Grid, margens e hierarquia

- Canvas 16:9; margem editorial de 74 px (~5,8% da largura), zona segura de conteúdo até 1206 × 655 px.
- Título principal: 42–70 px; subtítulo: 19 px; conteúdo-chave: 21–31 px; legenda: 15–18 px. Não descer de 15 px em informação que o público precisa ler.
- Um título curto declara a conclusão ou pergunta do slide. Uma linha fina separa contexto do conteúdo; o número do slide e a instituição ocupam o rodapé.
- Alinhamentos e recuos usam incrementos de 8/16/24 px. Assimetrias são intencionais: eixo, figura e fórmula não precisam ter o mesmo peso visual.
- Uma página contém uma mensagem dominante. Rótulos breves acompanham os exemplos; conteúdo explicativo extenso fica para a fala/notas.

## Matemática e diagramas

- Fórmula como objeto nativo OMML sempre que há fração, radical, subscrito estrutural ou matriz. O LaTeX canônico fica no SVG-fonte dentro do marcador do PPT Master.
- Vetores são setas com origem comum; a curva de ângulo não substitui a fórmula do cosseno. Marcas de vetor/raiz usam amarelo, eixos e linhas de leitura usam azul/cinza.
- TF–IDF é mostrado como reponderação diagonal (`B=DA`, `T(q)=Dq`), acompanhada do resultado observado P3. A figura P3 é incorporada sem alteração.
- A SVD mostra dimensões da fatoração completa e a aproximação de posto reduzido; os painéis P6 são incorporados sem alterar números/cores.
- Diagramas são montados em formas nativas com rótulos próximos das operações. RAG mantém indexação e consulta visualmente distintas e marca Top-K/cosseno como recuperação.

## Imagens e gráficos

- Imagens documentais ou capturas reais; nenhuma interface foi reconstruída por ilustração.
- Recorte mantém contexto suficiente para reconhecer a operação; a imagem não vira decoração de fundo.
- Capturas de fontes externas mantêm proporção e condição de direitos no catálogo. A capa Steinbruch fica apenas como referência.
- Figuras P3/P6 são tratadas como resultado científico versionado: preserva-se arquivo, números, cores e legenda; a diagramação ao redor não muda os dados.

## Motivo geométrico e elementos proibidos

O motivo de capa traduz a malha, a matriz e a rotação de vetores observadas na capa Steinbruch. Ele aparece como grade cartesiana, arco/ângulo e vetor transformado, variado em vez de repetido como wallpaper.

Evitar: gradientes neon, roxo/vermelho dominantes, redes digitais luminosas, “cérebro de IA”, fotografias genéricas de computador, painéis de dashboard, seis caixas decorativas idênticas, molduras arredondadas em série, ícones sem função matemática, sombra ornamental, texto de baixa hierarquia e espaços vazios sem função.
