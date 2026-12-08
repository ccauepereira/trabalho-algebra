# Animações de Álgebra Linear — IFCE

Material para a apresentação de **Iudison Marllow Lourenço Rodrigues** e **Pedro Victor Holanda Cajazeiras**. São sete cenas autônomas em português, em MP4 silencioso, com um quadro final estável para uso como alternativa ao vídeo.

| Cena | Slide | Conceito |
|---|---:|---|
| MAN-01 | 6 | Bag of Words: palavras viram coordenadas |
| MAN-02 | 8 | Produto escalar: dobrar o documento dobra este escore |
| MAN-03 | 9 | Cosseno: normalizar preserva a direção |
| MAN-04 | 11 | TF-IDF: ponderar termos muda a geometria e pode trocar o ranking |
| MAN-05 | 13 | PageRank: o ranking estacionário é um autovetor |
| MAN-06 | 14 | SVD: geometria, truncamento e projeção |
| MAN-07 | 17 | RAG: recuperação vetorial, evidência e contexto |

Em [manifesto.json](validacao/manifesto.json), cada cena tem o caminho do MP4, do PNG final e da folha de contato, além do notebook, das fórmulas e de uma sugestão de narração. Os caminhos de exportação são relativos a esta pasta. MAN-06 também tem três clipes que podem ser usados isoladamente, na ordem A (geometria), B (truncamento) e C (projeção). Os roteiros exibem as conclusões no quadro para funcionar sem narração.

## Reproduzir

A partir da raiz do repositório, com Python 3.12 e os binários de sistema instalados:

```bash
python3 -m venv ~/.cache/trabalho-algebra/manim
source ~/.cache/trabalho-algebra/manim/bin/activate
python -m pip install -r animacoes/requirements-manim.txt
python animacoes/scripts/auditar_matematica.py
python animacoes/scripts/renderizar.py --previa --destino /tmp/p10-previa Man06
python animacoes/scripts/renderizar.py
```

O último comando gera as dez versões 1080p (sete cenas mais três clipes), extrai quadros e monta folhas de contato. Para renderizar só uma cena, passe seu nome, por exemplo `Man05`. Use `--destino` para separar uma nova exportação ou `--processos 1` em uma máquina com pouca memória. Para recalcular o manifesto após conferir os arquivos finais, execute `python animacoes/scripts/gerar_manifesto.py --validado`.

Requisitos de sistema da máquina usada: Cairo e Pango (incluindo cabeçalhos de desenvolvimento para instalar os bindings), FFmpeg com libx264 e FFprobe, LaTeX com standalone e amsmath, dvisvgm e as fontes Latin Modern Roman e Carlito. As guias de [texto e LaTeX](https://github.com/ManimCommunity/manim/blob/v0.19.0/docs/source/guides/using_text.rst) e [configuração](https://github.com/ManimCommunity/manim/blob/v0.19.0/docs/source/guides/configuration.rst) correspondem à versão fixada. Após provisionar o ambiente, os renders usam somente dados locais. Uma estação totalmente offline pode instalar os pacotes Python de uma coleção local de wheels preparada para sua plataforma.

O recorte da P8 já vem versionado com os escores observados em 48 trechos. A renderização dispensa o modelo de embeddings. Quem já tiver o modelo no cache local pode reconferir os resultados pelo código científico:

```bash
HF_HUB_OFFLINE=1 .venv/bin/python animacoes/scripts/capturar_rag.py > /tmp/p10-recorte-recalculado.json
diff -u animacoes/validacao/recorte_p8.json /tmp/p10-recorte-recalculado.json
```

Consulte o [relatório P10](validacao/P10.md) para as verificações e as diferenças em relação ao storyboard de pré-produção.
