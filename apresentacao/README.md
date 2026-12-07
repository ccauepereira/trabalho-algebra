# Frente visual — protótipos S0

Esta pasta contém um design system de referência e três propostas de seis slides para a apresentação “Recuperação da Informação: da Álgebra Linear à Inteligência Artificial Generativa”. São 18 páginas de comparação; **não** são a apresentação definitiva de 20 slides.

## Atalhos

- [Design system e referência Steinbruch](design/design_system.md)
- [Direção A — Livro-texto editorial](design/A_editorial_classico.md)
- [Direção B — Atlas matemático](design/B_atlas_matematico.md)
- [Direção C — Editorial computacional](design/C_editorial_computacional.md)
- [Auditoria técnica das skills e ferramentas](referencias/auditoria_skills.md)
- [Fontes e catálogo de recursos](referencias/catalogo_recursos.md)
- [Inspeção visual e editabilidade](validacao/relatorio_inspecao.md)
- [Folha comparativa das 18 páginas](validacao/folha_18_prototipos.png)

## Artefatos

Cada proposta contém os SVGs editáveis usados na autoria, imagens referenciadas, configuração de animação, rastros de conversão, apresentação PowerPoint e PDF:

- `prototipos/A_editorial_classico/`
- `prototipos/B_atlas_matematico/`
- `prototipos/C_editorial_computacional/`
- PNGs individuais: `validacao/slides/A-1.png` a `C-6.png`.

O motor PPTX foi o conversor nativo de SVG para DrawingML do PPT Master, chamado por `ferramentas/exportar_pptm.py`. As equações principais foram guardadas como LaTeX e compiladas em Office Math (OMML); expressões matemáticas curtas também podem permanecer como texto editável. Os diagramas geométricos e textos são formas/textos editáveis; fotografias e capturas permanecem imagens incorporadas.

## Regeneração local

O ambiente de prototipagem utilizado está em `/tmp/s0-pptm-venv`; a skill auditada está em `/tmp/s0-skill-audit/ppt-master/skills/ppt-master`. Requer Python 3.12, dependências mínimas listadas na auditoria, LibreOffice, Poppler (`pdftoppm`) e ImageMagick (`montage`).

```bash
python3 apresentacao/ferramentas/gerar_prototipos.py
PYTHONPATH=/tmp/s0-skill-audit/ppt-master/skills/ppt-master/scripts \
  /tmp/s0-pptm-venv/bin/python apresentacao/ferramentas/exportar_pptm.py
python3 apresentacao/ferramentas/renderizar_prototipos.py
```

O exportador preserva um PPTX existente e interrompe se o destino já existe. Depois de alterar SVGs, mova manualmente os artefatos derivados do destino para backup antes de repetir a conversão. As fontes SVG e imagens de origem não são apagadas.

## Limites do protótipo

- As capturas de produto são materiais oficiais publicados na Web; as páginas-fonte não oferecem licença aberta para essas imagens. O catálogo assinala a pendência de direitos para qualquer distribuição pública.
- As prévias em PNG/PDF foram renderizadas pelo LibreOffice. O XML comprova equações OMML e animações nativas, mas a reprodução interativa em Microsoft PowerPoint ainda requer validação em um cliente PowerPoint.
- Os slides 03 e 17 apresentam exemplos e pipeline conceituais. Não alegam replicar algoritmos proprietários nem mostram uma execução real de RAG/LLM.
- A fotografia da P6 é `flower.jpg`, amostra CC0 do scikit-learn; os números visuais da compressão são da P6 já commitada.

O passo seguinte é a avaliação humana das três direções. Este pacote não escolhe uma direção final nem autoriza a produção dos 20 slides.
