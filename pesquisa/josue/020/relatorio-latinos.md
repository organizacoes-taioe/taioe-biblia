# Josué 20: relatório do grupo latinos

3 achados (`achados-latinos.json`), no mínimo da faixa (3 a 6). Um achado por autor. Nenhum Padre comenta Js 20 como capítulo; os três falam das cidades de refúgio **citando Js 20** (Ambrósio cita Js 20,6 pelo nome; Godefrido e Rábano comentam o texto de Js 20 versículo a versículo), por isso valem sozinhos.

## O que entrou
- Ambrósio, *De fuga saeculi* II, 13 (v. 6): a dificuldade da letra (por que esperar a morte do sumo sacerdote, se o prazo é sorte?) e a leitura em Cristo: o grande sacerdote não morre, mas «morre para nós» quando se separa da alma. É outro parágrafo do mesmo tratado de que Nm 35 já publicou II, 6-7 e II, 9; não repete.
- Godefrido de Admont, *Homilia IV, sobre Js 20* (vv. 4–5): o vingador do sangue é o diabo; os anciãos da cidade de refúgio protegem o refugiado com conselhos, méritos e orações. Escolhido só o trecho dos vv. 4–5, sem as etimologias dos nomes das seis cidades (homilia inteira em `PL 174, 1073–1078`).
- Rábano, *In Iosue* III, 11 (vv. 2–3.6): a Igreja é a cidade de refúgio; o homicida voluntário se condena, o que feriu por ignorância encontra refúgio e espera a salvação na morte do sumo pontífice, Cristo. Compilador: o parágrafo, sem marca de fonte, repete-se quase igual na glosa a Dt 19 de Anselmo de Laon; atribuído a Rábano como o texto o dá.

## Como se procurou
- Corpus Corporum (mlat.uzh.ch): busca de frase em todo o texto (frases dos versículos na Vulgata, nomes próprios em várias grafias, «civitates refugii», «sex civitates», «ultor sanguinis», «altare infinitae magnitudinis», «Ruben et Gad», «Phinees» etc.); leitura das obras já em cache (`PRINC/pesquisa/cache/josue/latinos`) e das baixadas para `~/.cache/taioe-cont-js18-22/latinos/cc/`. Scripts em `~/.cache/taioe-cont-js18-22/latinos/` (`busca.py`, `ctx.py`, `orig.py`, `dados1-3.py`, `construir.py`).
- Textos do Corpus Corporum (PL de Migne, revisto; sem OCR). Tirados do `original`: números de coluna, notas de Migne, números de nota, variantes entre colchetes e os números de página perdidos no meio do texto; grafia de Migne mantida (ex.: «Gab» em Comestor, «percorum» em Agobardo). Egéria é do CSEL 39 (Geyer).
- Conferido com `command grep -rlF` em `WT/conteudo/`: nenhuma abertura de excerto repete outro já publicado.

## Quem não comenta (ou fica de fora)
- Rábano, *Commentaria in Iosue* III: nos caps. IX–XIV só copia Orígenes (marcas «Ex Adamantio»), Agostinho e Isidoro; não entra como autor próprio (exceção: Js 20, ver abaixo).
- pseudo-Beda (*Quaestiones super Iesu Nave*): cópia de Isidoro; entra só Isidoro.
- Tertuliano, Cipriano, Lactâncio, Hilário, Gregório de Elvira, Máximo de Turim, Cesário, Beda, Cassiano, Bernardo, Gregório Magno (fora do que já foi publicado), Hugo de São Vítor: sem passagem sobre o capítulo (busca por frase no Corpus Corporum e `_ausentes-*.md` da base).
- Bachiário, *De reparatione lapsi* 15 (PL 20, 1051–1052; é a fonte da marca «Ex Bachiario» de Rábano): as seis cidades uma por uma, com etimologias («angústia = cela do mosteiro»): alegoria nome por nome, não entrou. Só pista.
- Aelredo de Rievaulx, Sermão VII (as seis cidades como seis exercícios) e Absalão de Springiersbach, Sermões XXXVIII–XXXIX (as cidades de refúgio como a Igreja; «até a morte do sumo pontífice»): leem Nm 35, não Js 20, e são alegorias de número; só pistas.
- Jerônimo, *Adv. Iovinianum* II, 33: «até que morra o Sumo Sacerdote e, descendo aos infernos, liberte as almas dos fugitivos», dentro de uma discussão sobre ovelhas e cabritos: sem o contexto, não vale sozinho; só pista.
- Jerônimo, Ep. 64, 2: «a morte do pontífice é o fim do exílio», numa lista; Innocêncio III (Sermão I do Advento, séc. XIII): fora do período.
- Ambrósio, *De Cain et Abel* II, 4, 13 (cidades dos levitas como cidades de redenção): fala de Nm 35; já está em Nm 35 o mesmo tema.
- Agostinho, *Locutiones* VI e *Quaestiones* VI: nenhuma entrada; Jerônimo, *De situ*: só nomes de lugar.
- Sobre o v. 9 (o estrangeiro com o mesmo direito): nenhum latino até o séc. XII comenta o «advena» das cidades de refúgio.

## Autores novos
- **Godefrido de Admont** (`godefrido-de-admont`): c. 1060–1165, abade beneditino de Admont, na Estíria, pregador; *Homiliae in diversos locos Scripturae* (PL 174). Sobre: «abade beneditino de Admont (c. 1060–1165), pregador». Não é oriental. (Outros lotes de Josué já o usaram, mas não consta em `ferramentas/autores.json`.)

## Para outros capítulos
- Godefrido, *Homilia II* («De quinque libris Moysi, libroque Josue et Judicum», PL 174): visão geral do livro; não conferida para Js 18–22.
