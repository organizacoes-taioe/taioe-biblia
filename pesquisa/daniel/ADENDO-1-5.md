# Adendo ao pedido Dn 1–5 (29/12/2026): vale por cima do PEDIDO-1-5.md

- **Frases já achadas**: `~/.cache/taioe-par-dn1-5/frases-vg.txt` lista, por versículo, onde a Vulgata de Dn 1–5 é citada nos `cc_*.txt` (arquivo, autor e contexto). É o melhor começo para o menos óbvio: `command grep -A1 '^## 3,18 '`, um versículo por vez; depois abrir o `cc_` em volta do trecho.
- `autor_id` é o **nome inteiro, igual à chave do `WT/ferramentas/autores.json`**, e não uma sigla.
- **Não apagar os textos que baixar**: deixar o `.txt` em `PRINC/pesquisa/cache/daniel-1-5/<grupo>/` até o merge (é com ele que se confere o `original`). Só imagens e PDFs grandes se apagam.
- Papas: o original em **italiano** (ou latim), nunca a página em português.
- A IntraText dá erro de certificado: procurar Afonso noutra fonte (archive.org).
- `edicao` sem comentários sobre OCR: o que não se conferiu na imagem vai no relatório.
- Título da obra, livro, homilia, sermão, carta e coluna: conferir pelo último cabeçalho do `cc_` antes do trecho.
- A tradução diz só o que o `original` diz, e o `original` traz tudo o que a tradução diz. O excerto deve citar o versículo ou tê-lo na frase de abertura: se a citação está na frase anterior da fonte, alargar o corte.
- Jeremias e Ezequiel já estão publicados: também neles se confere a repetição (`PRINC/conteudo/`).
- `pesquisa/cache/1samuel/1samuel` é um atalho para a própria pasta: nada de busca recursiva no cache; usar `cache/*/cc_*.txt`.
- **Tempo**: trabalhar ao menos 12 minutos pelo relógio (`date`) e no máximo 30; começar gravando os achados desde o primeiro.
