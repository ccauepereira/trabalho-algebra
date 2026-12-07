# Auditoria de skills e cadeia de produção

Auditoria estática e uso em protótipos S0. Os repositórios foram fixados nos commits abaixo em 7 dez. 2026; skills e referências foram lidas antes da execução de scripts. Os nomes listados pelo Antigravity CLI foram conferidos no workspace, sem instalação global.

## Matriz comparativa

| Skill / commit | Licença / versão | Papel e qualidade visual observada | Compatibilidade, equações, exportação e edição | Custo, dependências e decisão S0 |
|---|---|---|---|---|
| [PPT Master](https://github.com/hugohe3/ppt-master) · `f2f03da8f81bea8eec6ab680809fcf106cb20041` | MIT · skill 6.11.0 | Exemplos e workflows extensos, com layouts variados; tem ampla capacidade, mas não define sozinho uma identidade editorial adequada a este projeto. | Compatível com Antigravity por `SKILL.md`; conversão SVG→DrawingML gerou formas, texto, imagens e OMML editáveis; aceita sidecar de animação e saída PPTX. LaTeX nativo pela rota OMML. Exportação PDF depende de LibreOffice. | Requer Python e dependências da rota selecionada. O conjunto integral também oferece busca/geração de imagem, áudio, conversores e editor web. Adotado como motor; usamos apenas conversão nativa e animação local. |
| [Presentation Design Skill](https://github.com/blisse-code/presentation-design-skill) · `4e598ecfd221ff41e62027556e5fe34de8f8e1ff` | MIT · sem runtime | Exemplos e princípios fortes para direção editorial, layouts assimétricos, motivos, hierarquia e antirrepetição. Melhor fonte para combater aparência genérica. | Instruções Markdown são compatíveis com Antigravity. Não inclui motor de fórmulas, animação, nem exportador: a saída é metodologia que deve ser aplicada no PPT Master. | Sem API e sem dependência de execução. Adotada como direção artística subordinada ao design system Steinbruch. |
| [Scientific Slides](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-slides) · `06ce43d059369d7e1d7c3dad9f9df57c120f9368` | MIT · versão sem número na skill consultada | Forte em estrutura de fala científica, qualidade de visualização, fontes, ritmo e revisão visual. A rota de geração de imagem tende a pôr um raster por slide e pode redesenhar dados, o que é inadequado para fórmulas e gráficos científicos versionados. | `SKILL.md` compatível com o formato de skills da Antigravity. Suporta PowerPoint/Beamer por rotas diferentes, mas seu fluxo de geração de imagem não preserva edição como formas/OMML. | Python 3.12, pacotes de imagem/PDF/PPTX, Node/PptxGenJS em certas rotas. Geração visual padrão usa modelo de imagem e requer `OPENROUTER_API_KEY`; não foi chamada. Aplicamos apenas o método de comunicação científica/revisão. |
| [Anthropic PPTX](https://github.com/anthropics/skills/tree/main/skills/pptx) · `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 para `skills/pptx` | Instruções de leitura estrutural e revisão por slide; exemplos técnicos úteis, mas sem direção artística de projeto. | O arquivo é uma skill Markdown e foi reconhecido pelo Antigravity. Faz inspeção de ZIP/XML, thumbnails e slides; não converte fontes LaTeX em OMML por si só. Seus scripts podem reempacotar ou alterar um deck, então foram consultados como lista de verificação, não executados. | Python/Node conforme script. Nenhum serviço pago. Usada como referência adversarial: renderização, estrutura, margens, cortes, sobreposições e conteúdo. |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · `ad81b313fe9708039bde40a286605540bab736e9` | MIT | Muito útil para princípios de tipografia, contraste, acessibilidade e consistência de sistema visual. Foco principal é interface web/mobile; suas paletas/componentes não devem substituir uma linguagem de livro científico. | O formato `SKILL.md` foi descoberto pela CLI. O script de consulta usa Python padrão; core sem APIs. Sem recurso próprio de LaTeX, PPTX ou PDF. | Consulta complementar, não motor nem autoridade visual. Nenhuma instalação npm/global, API ou script de consulta executado. |
| [Frontend Slides](https://github.com/zarazhangrui/frontend-slides) · `9906a34d640d2111f724544cbc50f7f130569ae1` | MIT · versão do commit | Referência de páginas HTML 1920×1080 e animação CSS; útil para preview web, não para estilo matemático autoral ou edição no PowerPoint. | Antigravity pode consumir instruções, mas o produto é HTML/CSS. Não oferece OMML nem PPTX editável; PDF exige navegador/Playwright. | Dependência de runtime/browser e caminho de publicação opcional. Deploy script não foi executado. Excluído da produção; não adiciona benefício aos PDFs/PNG já obtidos via LibreOffice. |
| [Slidev skill](https://github.com/slidevjs/slidev/tree/main/skills/slidev) · `dd05e1d93e4fd1aa23ff68714f25886abac92be2` | MIT · pacote Slidev versionado separadamente | Exemplo de apresentação web de código, fragmentos e transições; bom para palestra executada no navegador. Não é a estética editorial pedida. | Markdown + Vue, LaTeX, Mermaid e animação web. Exporta PDF/PPTX; o PPTX final pode rasterizar o conteúdo e fórmulas/SVG não ficam como objetos Office editáveis. | Node ≥22.12 requerido pelo Skill; ambiente tinha Node 18.19.0. Ferramenta de renderização/browser redundante para esta etapa. Não instalada nem executada. |

### Combinação metodológica adotada

**Presentation Design (forma) + Scientific Slides (argumento e revisão científica) + PPT Master (exportação/editabilidade) + UI/UX Pro Max (consulta limitada a legibilidade/acessibilidade) + Anthropic PPTX (auditoria).** A prioridade do projeto prevalece sobre as preferências internas das skills; o design system em `design/design_system.md` controla paleta e tipografia. A decomposição foi efetivamente usada nos 18 protótipos e é compatível com o formato de skills do Antigravity CLI.

## Compatibilidade Antigravity CLI

CLI local: `agy 1.5.25`. A documentação oficial indica `.agents/skills/<pasta>/SKILL.md` para skill de workspace e informa que a CLI converte as skills em comandos slash; se uma CLI estiver aberta após alteração, usar `/skills reload` ou iniciar nova sessão: [skills](https://antigravity.google/docs/skills/), [descoberta de customizações](https://antigravity.google/docs/customization-discovery/?tab=cli).

As cinco skills adotadas para consulta/uso foram postas em `.agents/skills/` local, sem registro global e excluídas localmente do Git. `agy --print '/skills'` listou `ppt-master`, `presentation-design`, `scientific-slides`, `pptx` e `ui-ux-pro-max`. PPT Master usa uma pasta local com `SKILL.md` e diretórios `references/`, `scripts/`, `workflows/` e `templates/` ligados ao checkout pinado, evitando copiar os 83 MB de modelos e exemplos. O exportador realmente passou pelo guard e converteu as páginas: descoberta da skill e execução do motor foram verificadas separadamente.

## Auditoria de scripts, dependências e rede

### PPT Master — itens examinados

- `skills/ppt-master/SKILL.md`, `requirements.txt`, `references/native-formula.md`, `references/animations.md`, `workflows/routing.md`, `workflows/generate-pptx.md`, `workflows/profiles/quick-generate.md`;
- `scripts/attribution_guard.py`, `console_encoding.py`, `workflow_transcript.py`, `update_repo.py`, `latex_render.py`, `image_gen.py`, `image_search.py`, `deploy.sh`;
- `scripts/svg_to_pptx.py`, `scripts/svg_to_pptx/pptx_package/cli.py`, `builder.py`, módulos de conversão SVG/OMML e `animation_config.py`.

`attribution_guard.py` foi executado antes do conversor e terminou sem erro. O conversor escreve o PPTX no caminho indicado, rastros de conversão e temporários; os caminhos de saída foram novos e exclusivamente dentro de `apresentacao/prototipos/`. A leitura/escrita dos recursos foi estática ou local. A configuração de animação vem de JSON local e produz `p:timing`/`p:animEffect` no pacote Office.

Chamadas e riscos identificados, mas **não usados**:

- `update_repo.py` pode chamar Git e `pip install` para atualizar o próprio checkout; não executado.
- `latex_render.py` pode enviar strings de equações para renderizadores HTTP externos (CodeCogs, QuickLaTeX e outros); não executado. Equações foram compiladas localmente em OMML.
- `image_gen.py`/`image_search.py` podem chamar provedores externos e ler chaves; não executados. Capturas foram obtidas de URLs públicas verificadas; nenhuma imagem privada foi enviada.
- `workflow_transcript.py` registra comandos no log local do projeto quando acionado pelo workflow de gerenciamento; o API público do conversor foi invocado diretamente e essa transcrição não foi usada.
- `deploy.sh`/Vercel e ferramentas de áudio não executados.

Dependências da conversão completa incluem `python-pptx`, `XlsxWriter`, `skia-pathops`, `uharfbuzz`, `Pillow`, `numpy` e dependências internas de recursos como `openpyxl`, `reportlab`, `svglib`, `cairosvg`, `PyYAML` e transitivas. A lista integral inclui grupos opcionais para áudio (`edge-tts`), IA (`google-genai`), conversão de PDF/documentos, web e editor (`Flask`). **Esses grupos foram omitidos.** PyMuPDF, que a skill marca como AGPL-3.0, também foi omitido.

Foi criado `/tmp/s0-pptm-venv` e instalados somente wheels binários via `pip install --only-binary=:all:` para a cadeia SVG→PPTX e renderização; nenhuma dependência foi instalada globalmente. Bibliotecas com código de build-fonte foram assim evitadas, embora a procedência/integridade dos wheels de PyPI continue sendo uma dependência externa. Não houve acesso a credenciais, chave de API nem custo de API.

### Outras skills

- Presentation Design: instruções Markdown e `slides.md`; sem instalador, código executável ou serviço externo.
- Scientific Slides: o skill inclui caminhos de geração com imagem/LLM, ferramentas e shell; o fluxo de imagem requer chave OpenRouter conforme sua própria documentação. Não executamos essas rotas, nem copiamos ou submetemos figuras P3/P6 a gerador.
- UI/UX Pro Max: `search.py` foi inspecionado estaticamente; consulta local Python padrão sem dependências e sem rede. Não instalado via npm e não executado.
- Anthropic PPTX: scripts de extração/renderização são opcionais e não foram executados. O skill alerta que `thumbnail.py` pode sobrescrever thumbnails no diretório corrente e que algumas rotas alteram o pacote; usamos apenas o protocolo de inspeção visual.
- Frontend Slides: ferramentas/browser Playwright e script de deploy não usados.
- Slidev: não instalado; runtime incompatível com Node 18 local e desnecessário.

### Escopo de segurança

O exame estático foi dirigido aos arquivos que a rota usada/importa e aos scripts de alto impacto indicados acima. Não constitui certificação de segurança de todo o repositório PPT Master nem valida cada dependência transitiva. O uso do exportador isolou o ambiente, restringiu entradas a SVGs/imagens de `apresentacao/` e não executou o updater, busca/geração de imagens, credenciais ou publicação.

## Comandos executados nesta etapa

1. `git fetch origin` e `git merge --ff-only origin/main`: `Already up to date.`; branch local já estava `ahead 2` por commits P5/P6 preexistentes.
2. `python3 /tmp/s0-skill-audit/ppt-master/skills/ppt-master/scripts/attribution_guard.py`: status 0, sem saída.
3. `/tmp/s0-pptm-venv/bin/python -m pip install --only-binary=:all: python-pptx XlsxWriter skia-pathops uharfbuzz Pillow numpy openpyxl cairosvg reportlab svglib PyYAML`: concluiu com wheels.
4. `/tmp/s0-pptm-venv/bin/python .../scripts/svg_to_pptx.py --help`: consultou opções CLI.
5. `python3 apresentacao/ferramentas/gerar_prototipos.py`: criou seis SVGs por direção e sidecars locais.
6. `PYTHONPATH=.../scripts /tmp/s0-pptm-venv/bin/python apresentacao/ferramentas/exportar_pptm.py`: converteu 18 páginas em formas DrawingML editáveis.
7. `python3 apresentacao/ferramentas/renderizar_prototipos.py`: LibreOffice exportou três PDFs; Poppler criou 18 PNGs a 120 dpi.
8. `montage ... -set label '%t' .../folha_18_prototipos.png`: montou a comparação visual.
9. `agy --print '/skills'`: confirmou skills descobertas, sem carregar arquivos privados nem executar um prompt de geração.

As capturas externas foram baixadas por `curl -L` de endereços oficiais listados no catálogo, e PDFs públicos foram renderizados com Poppler. O pacote original anexado pelo usuário foi lido apenas para texto, em modo somente leitura; não foi convertido nem reutilizado.
