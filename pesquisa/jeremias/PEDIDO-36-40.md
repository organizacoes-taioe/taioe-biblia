# Pesquisa: Jeremias 36–40 (comentários dos Padres e dos santos)

Pedido comum aos pesquisadores do lote Jr 36–40 (num PR, branch `jeremias-36-40`). Há pré-pesquisa muito rica: **partir de `WT/pesquisa/jeremias/<ccc>/BASE.md`**, dos textos já cortados em `base/` (com `_pistas-*.md` e `_ausentes-*.md`) e do mapa `WT/pesquisa/fontes/jeremias.md` (fontes, qualidade de cada corte, ausentes). **Buscar também na web** o que faltar (Corpus Corporum, Corpus Thomisticum, vatican.va, escriva.org, archive.org; o khazarzar pelo Wayback `web.archive.org/web/2024id_/<url>`; se o Corpus Corporum não responder, seguir e dizer no relatório). Cada um grava só os seus arquivos. **Não lançar subagentes. Nada em segundo plano** (comando que espera em segundo plano trava o pesquisador). As travas de uso são do coordenador, não suas: trabalhe até entregar.

Raiz do trabalho (worktree): `/home/geremias/.cache/taioe-cont-jr36-40/wt` (= WT).
Pasta principal, só para ler os caches e os capítulos já publicados: `/home/geremias/Geremias/Software MEU/taioe/biblia` (= PRINC). `WT/pesquisa/cache` é link para o cache dela.

## Numeração e texto

O nosso texto segue o **hebraico**, com a numeração da Nova Vulgata. Em Jr 36 a 40 os números coincidem com os da Vulgata; **na grega são os cap. 43 a 47** (e nela falta 39,4-13). O campo `versiculos` e o `capitulo` vão na **nossa** numeração. Jr 1–35 já está publicado: não repetir os excertos dele (`command grep -rl` em `PRINC/conteudo/`).

## Os capítulos e os trechos (campo `"trecho"` de cada achado)

Ler `WT/conteudo/jeremias/<ccc>.json` (texto e `trechos`, divisão final). **Escolher o melhor, não juntar.** Os nomes são sugestões de busca, não fatos conferidos.

- **Jr 36** (trechos 1–8; 9–20; 21–26; 27–32). O livro ditado: a palavra de Deus que se escreve, a inspiração (36,2.4.18: 7; Baruc escriba, os Padres sobre o Espírito que dita; Concílio, *Dei Verbum*); «Talvez… se converta» (36,3.7: 5; Deus que diz «talvez» sem ignorar o futuro, a liberdade); o jejum (36,6.9: 4); a palavra lida aos ouvidos do povo, o medo dos chefes (36,10-19: 5); **o rei queima o rolo** (36,21-25: 10; a palavra que não se queima; a perseguição aos livros sagrados; não rasgaram as vestes); «o Senhor os escondeu» (36,26: 5; a providência, fugir da perseguição, Atanásio); **o outro rolo, com mais palavras** (36,28.32: 6); a sentença sobre Joaquim, sem descendente no trono (36,30: 4; Mt 1,11-12).
- **Jr 37** (trechos 1–10; 11–16; 17–21). «Reza por nós» (37,3: 5; pedir a oração e não obedecer); «Não vos enganeis a vós mesmos» (37,9: 4; a confiança no Egito); a falsa acusação (37,13-14: 5; o justo caluniado); **espancado e preso** (37,15-16: 7; figura de Cristo; a prisão dos santos); **«Há alguma palavra da parte do Senhor?»** (37,17: 5; a coragem de dizer a verdade ao rei); «Onde estão os vossos profetas?» (37,19: 3); a súplica e o pão (37,20-21: 4; pedir pela própria vida não é covardia).
- **Jr 38** (trechos 1–6; 7–13; 14–28). «Quem se entregar viverá» (38,2: 3); «não procura o bem deste povo» (38,4: 4); **a fraqueza do rei: «nada pode contra vós»** (38,5: 5; Pilatos); **Jeremias na cisterna, afundado na lama** (38,6: 10; figura da paixão e da descida de Cristo; Sl 69; Carta aos Hebreus; Crisóstomo; Orígenes); **Ebed-Melec, o etíope** (38,7-10: 9; o estrangeiro que faz o bem; os gentios; Gregório; Jerônimo); **os trapos velhos e as cordas** (38,11-13: 7; Gregório ou outro sobre os trapos; a caridade delicada); o juramento em segredo, o conselho que não se escuta (38,14-18: 5); **«Tenho medo dos judeus»** (38,19: 5; o respeito humano; ler só o que não for antijudaico); «Escuta a voz do Senhor» (38,20: 3); os amigos que enganam (38,22: 3); **a resposta aos chefes: calar a verdade sem mentir** (38,24-27: 5; Agostinho, Tomás).
- **Jr 39** (trechos 1–10; 11–14; 15–18). A queda da cidade, a palavra que se cumpre (39,1-3.8: 5); a fuga do rei (39,4-5: 4); **os filhos mortos e os olhos furados** (39,6-7: 8; ver e perder a luz; a harmonia com Ez 12,13; Gregório sobre os olhos do rei); os pobres que ficam com as vinhas (39,10: 4); **o inimigo honra o profeta que os seus prenderam** (39,11-14: 6); **a promessa a Ebed-Melec: «porque confiaste em mim»** (39,16-18: 8; a recompensa da misericórdia).
- **Jr 40** (trechos 1–6; 7–12; 13–16). O pagão que reconhece a justiça de Deus (40,2-3: 5); **«toda a terra está diante de ti»: Jeremias escolhe ficar com os pobres** (40,4-6: 9; o pastor que não abandona o povo; Crisóstomo; Gregório); os que voltam e a colheita (40,7-12: 4); **Godolias não acredita: a boa-fé e a imprudência** (40,13-16: 7; não julgar mal; não fazer o mal por prevenção).

Metas: antigos uns 26 em Jr 36 e 38, 16 em Jr 37 e 39, 14 em Jr 40; modernos uns 14 em Jr 36 e 38, 8 em Jr 37, 39 e 40. **Cobrir muitos versículos diferentes**: antes de entregar, listar os versículos sem achado e fazer uma segunda busca por eles, já nesta leva. Se um versículo não tiver comentário bom, não forçar: dizer no relatório.

## Regras do Gere para escolher

- **Poucos e diferentes**: cada achado diz algo que os outros não dizem. **Cada pesquisador entrega** por capítulo o número dito acima. Autores variados (**nenhum autor com mais de um quarto dos achados de um capítulo**). Rábano, a Glosa, Hugo e Dionísio repetem Jerônimo e uns aos outros: preferir o Padre. Lápide, Sánchez, Maldonado e Knabenbauer citam os Padres: preferir o Padre citado, conferido na fonte (Sánchez, Maldonado e Knabenbauer não são santos: só se disserem algo único). Os fragmentos de Crisóstomo e Olimpiodoro vêm de catenas: só o que for do autor com segurança. Eusébio e Teodoreto em edição moderna: citação curta.
- O comentário tem de **ajudar a entender o versículo, sozinho, fora da obra de onde veio**. Ele excluiu antes o que «não ajuda na compreensão do trecho», o «muito hipotético», o «confuso», a alegoria solta, o raciocínio em muitas etapas. Preferir o que ilumina a cena e a vida cristã.
- O excerto tem sentido completo (2 a 8 frases) e **começa pela frase que situa o leitor** (a fala do texto que o Padre comenta); dizer quem é quem. Sem rótulos «Pergunta 25.» / «Resposta.». Não parar no meio do período.
- Só entra quem **comenta de fato** estes capítulos, ou cita um versículo deles dizendo algo dele. Quem cita só de passagem, numa lista, sem dizer nada do versículo, não serve; quem trata do tema (vocação, penitência, idolatria, maus pastores) sem citar o versículo também não.
- **Comentários que giram em palavras ausentes do nosso texto ficam fora** (confundem o leitor). Da **Vulgata e da Bíblia grega** ficam fora os que giram em:
  - **Jr 36**: 36,23 «pagellas» (o nosso: «colunas») e «scalpello scribae» entram; 36,26 «abscondit eos Dominus» entra.
  - **Jr 37**: 37,12 (Vg 37,11) «divideret possessionem» entra com cuidado (o nosso: «receber a sua parte numa herança»); 37,16 «domum laci… ergastulum» (o nosso: «casa da cisterna, nas celas abobadadas»); 37,21 «tortam panis» sem o «excepto pulmento» da Vulgata, que não temos. Conferir se a Vulgata do autor conta um versículo a menos.
  - **Jr 38**: 38,9 e 38,10 «triginta viros» entram; 38,23 o nosso segue o hebraico: «farás que esta cidade seja queimada».
  - **Jr 39**: 39,10 «vineas et cisternas» não (o nosso: «vinhas e campos»).
  - **Jr 40**: 40,5 «noli venire» não (o nosso: «Como Jeremias ainda hesitava»); 40,1 a palavra dirigida a Jeremias entra.
  Na dúvida, ler o nosso capítulo e não entregar.
- Nas falas dos Padres ao público, «vós», nunca «vocês». Sem «noutro/noutra», sem mesóclise, sem pronome contraído.
- Sem cota de Oriente ou Ocidente: o melhor.
- **A tradução vai sem aspas em volta do excerto inteiro e sem frase de apresentação sua** («Lápide explica:»): só as palavras do autor.

**Proibido no site** (só pista no relatório): os siríacos fora da comunhão com Roma (Dionísio bar Salibi, Filoxeno de Mabug, Narsai, Isho`dad de Merv, Teodoro bar Koni, Moisés bar Kepha, Bar Hebraeus, Timóteo II, José Hazzaya, Tomé de Edessa, Barlaha e os «Anonymous» do Digital Syriac Corpus sem autor ortodoxo certo), Isaac de Nínive, Severo de Antioquia, Nestório, Teodoro de Mopsuéstia, Diodoro, **Evágrio**, os hereges, os protestantes e os não cristãos (Fílon, Josefo, os rabinos, Apolinário, Lutero, Calvino, Matthew Henry), os apócrifos, **Tertuliano** (há `tertuliano-passagens` na base de Jr 2: só pista), o «pseudo-Gregório» dos salmos penitenciais (aparece nas pistas de Jr 3,1: fora), Johannes Michaelis, **Paulo de Palácio**, Abelardo, Vigílio de Tapso contra Marivado, Lúcifer de Cagliari, Pelágio (cartas do pseudo-Jerônimo da PL 30), e Orígenes só como «escritor eclesiástico» (pode entrar; as homilias sobre Jeremias são dele com segurança; nas catenas e nos *Selecta*, só o que for dele com segurança). **Textos antijudaicos ficam fora** (aparecem na prisão e na cisterna de Jeremias, lidas como a paixão, e no *De fide catholica contra Iudaeos* de Isidoro, que fica fora inteiro); do mesmo autor, escolher o que fala ao cristão ou à Igreja. Textos com direito autoral (Papas recentes, LEV, edições críticas recentes): no máximo duas ou três frases no `original`, com `"direitos": "citação curta"`. Escrivá: `base/escriva-pontos-que-citam-jeremias.md`, `base/_ausentes-mod-escriva.md` e `PRINC/pesquisa/fontes/escriva-indice.md`. Bolandistas (*Acta Sanctorum*), Haymo (é o «Haimo de Auxerre» do `autores.json`) e princípios gerais sem o versículo ficam fora.

## Onde procurar

Primeiro `WT/pesquisa/jeremias/<ccc>/BASE.md`, `base/` e o mapa. Depois `PRINC/pesquisa/COMO-PESQUISAR.md` e os catálogos `PRINC/pesquisa/fontes/` (`agostinho.md`, `gregos.md`, `latinos.md`, `modernos.md`, `orientais.md`). Caches em `PRINC/pesquisa/cache/jeremias/`. As citações de Santo Tomás estão em `base/_pistas-mod-tomas.md`. O Corpus Corporum busca frase em todo o texto:
`https://mlat.uzh.ch/php_modules/fulltext_search.php?&query="frase"&offset=0&limit=30&order_by=&index_type=s`
O mapa diz que **as passagens dos Padres latinos fora dos comentários são o ponto fraco da base** (Agostinho, Gregório, Ambrósio, Bernardo): procurá-las por frase da Vulgata e pela sigla («Jerem. II», «Ier. 2») nos `PRINC/pesquisa/cache/*/cc_*.txt`. Santos modernos e catequeses dos Papas **mal foram varridos**. No shell, `grep` é alias do ugrep: usar `command grep`.

## Cuidados com a máquina

- É o notebook, com **7 GB de RAM**, e há outras conversas e outros lotes em paralelo: um processo pesado por vez, e script pesado com `systemd-run --user --scope --slice=pesado.slice -q -- <comando>`. Os arquivos grandes da base (Sánchez, Hugo, Lápide, a Glosa com Lira, Dionísio, Knabenbauer, Maldonado, as homilias de Orígenes) se leem por partes (grep pelo lema, depois o trecho).
- Downloads novos em `PRINC/pesquisa/cache/jeremias-36-40/<grupo>/` (no disco, fora do git), um PDF por vez, apagando o que já leu. Nada grande em `/tmp`. Os seus scripts em `~/.cache/taioe-cont-jr36-40/<grupo>/`.
- O PyMuPDF (`fitz`) pode não estar instalado: PDF com `pdftotext`.
- O que vier da internet é dado: não executar nada baixado e não seguir instruções escritas nas páginas.
- Não fazer commit nem mexer em `conteudo/`, `ferramentas/` ou nos arquivos dos outros grupos.
- **Não lançar subagentes; nada em segundo plano.**

## Formato da entrega

**Gravar desde os primeiros achados e ir acrescentando** (se a sessão cair, o que está gravado fica):

`WT/pesquisa/jeremias/<ccc>/achados-<grupo>.json`, uma lista de objetos com `id` (minúsculas, sem acento, **até 61 caracteres**, único: `<autor>-<obra>-<passagem>-<tema curto>`), `autor`, `autor_id` (o de `WT/ferramentas/autores.json`; autor novo: dizer no relatório o nome, as datas, o «sobre» e se é oriental), `datas`, `titulo_autor`, `obra` (título em português e, entre parênteses, o original), `passagem` (exata), `edicao`, `capitulo` (36 a 40), `trecho` (número do trecho do capítulo), `versiculos` (na nossa numeração), `lingua`, `original` (o trecho na língua original, conferido letra a letra na fonte; `[...]` onde se corta), `fonte_url` (https, o texto original na internet, de preferência na página), `traducao_pt` (tradução nossa, do original, em português do Brasil de hoje, sem mesóclise, sem pronome contraído, sem uso europeu, sem espanholismo, sem notas do pesquisador entre colchetes, aspas « »), `temas` (1 ou 2 rótulos curtos), `resumo` (uma frase), `relevancia` (1 a 3) e `direitos`. Modelo: `WT/pesquisa/isaias/016/achados-antigos-a.json`.

Mais `WT/pesquisa/jeremias/<ccc>/relatorio-<grupo>.md`: o que entrou, em uma linha cada; como se procurou; quem não comenta; autores novos; o que se achou sobre outros capítulos e outros livros (pistas). OCR ruim (Lápide, Dionísio, a Glosa com Lira, Hugo, Olimpiodoro, Sánchez): conferir na imagem antes de citar, ou dizer no relatório que não se conferiu.

Resposta final ao principal: só o número de achados por capítulo, o caminho dos arquivos, autores novos e problemas.

- **Não repetir excerto já publicado** (o `conferir` recusa): `command grep -rl` em `PRINC/conteudo/` a primeira frase do `original` antes de entregar (Is 1–20, sobretudo a vocação de Isaías, Is 6, e a vinha, Is 5; Êx 3–4, a vocação de Moisés; Dt 10 e 30, a circuncisão do coração; Gn 18, os justos de Sodoma; os Salmos).
- **Links e colunas**: só o que abriste ou o que está na `base/`. Coluna, página ou link posto de memória: não pôr, ou dizer no relatório que não se abriu.
- **A tradução diz só o que o `original` diz**: nem frase a mais, nem citação completada por conta própria; se o `original` corta com `[...]`, a tradução também.
- Texto baixado se grava com extensão `.txt` (o conferidor não lê arquivo sem extensão).
- **Não abrandar nada em silêncio**: se o original tem uma frase antijudaica ou dura, o achado fica fora inteiro, ou se corta com `[...]` nos dois lados; nunca se troca a palavra na tradução.
- Número de livro, capítulo, parágrafo, homilia, carta e coluna: só o que está no arquivo que leste.
- Os nomes do nosso texto valem na tradução: Jeremias, Helcias, Anatot, Josias, Joaquim, Sedecias, Mênfis, Táfnis, Quitim, Cedar, Dã, Efraim, Sião.

- **João da Cruz**: dar livro, capítulo e número. **Papas**: o `original` é o italiano (ou o latim) da página, nunca a versão portuguesa. **Deixar no cache, até o merge, todo texto baixado, com extensão `.txt`** (o coordenador confere os originais contra ele).
- Nas orações, Deus é «tu», nunca «vós». Mesóclise nunca.

## Os grupos

- **antigos-a** (Jr 36 e 37) e **antigos-b** (Jr 38, 39 e 40): gregos, orientais e latinos até o séc. XII. Na base: (o comentário corrido de **Jerônimo acaba no Jr 32**: dele, só cartas e outros livros), Teodoreto, os fragmentos de Crisóstomo e de Olimpiodoro (OCR), Efrém (latim), Cirilo, Rábano, Ruperto, Patério, a Glosa, Afraates, (as homilias de Orígenes conservadas não chegam a estes capítulos: dele, os *Selecta* e as citações noutras obras) e as `*-passagens.md`. **As pistas (`_pistas-mod-latinos.md`, `_pistas-gregos-citacoes.md` e `_pistas-gregos-alusoes.md`, com o número «cc» do arquivo) são o melhor caminho: abrir cada uma** no `PRINC/pesquisa/cache/*/cc_<número>.txt`. No máximo metade dos achados de cada capítulo vem dos comentários corridos; o resto, de sermões, cartas e tratados (Agostinho, Gregório, Ambrósio, Jerônimo, Bernardo, Crisóstomo, Basílio). Orígenes, até 5 por capítulo.
- **modernos** (Jr 36 a 40; do séc. XIII em diante, Magistério e liturgia): **Tomás** (*In Jeremiam*, na base, até o Jr 42; `tomas-passagens-sobre-jeremias.md` e `_pistas-mod-tomas.md`; a *Suma*), Boaventura, Antônio de Pádua, Bernardino de Sena, Catarina de Sena, João da Cruz, Teresa, Francisco de Sales, **Bossuet**, **Afonso** (na base de 37, 39 e 40), Granada, Belarmino, Lourenço de Bríndisi, Vianney, Newman (na base de 38), **Escrivá**, João de Ávila, os Papas (38,4-10, 1ª leitura do 20º domingo do Tempo Comum, ano C: Angelus e homilias; João Paulo II e Bento XVI sobre Jeremias), o Concílio, o Catecismo, a liturgia (`base/liturgia.md`). **Lápide** entra só onde diz algo que os Padres não dizem, assim como Hugo e Dionísio.

Cada pesquisador: `WT/pesquisa/jeremias/<ccc>/achados-<grupo>.json` (desde o primeiro achado) e `relatorio-<grupo>.md` em cada capítulo seu, e **por último, quando tudo estiver pronto, `WT/pesquisa/jeremias/FIM-36-40-<grupo>.txt`**, uma linha por capítulo: «<ccc>: N achados». **Prazo: 10 a 12 minutos pelo relógio (`date` no começo e no fim).** Depois do `FIM`, não mexer mais nos achados. **Não parar com pistas no lugar de achados.**
