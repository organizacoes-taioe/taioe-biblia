# Josué 18: relatório do grupo latinos

5 achados (`achados-latinos.json`), dentro da faixa pedida (4 a 6): trecho 1 com 4, trecho 2 com 1. Um achado por autor.

## O que entrou
- Jerônimo, *In Sophoniam* (prólogo) (v. 1): ele viu Silo em ruínas, «só os alicerces do altar», e Gabaá arrasada (v. 28).
- Pedro Damião, *De perfectione monachorum* III (v. 3): «até quando murchareis de preguiça?» lido como censura à moleza do monge: ninguém colhe sem arrancar os espinhos.
- Pedro Comestor, *Historia scholastica*, Josué, cap. XIII (vv. 4–10): como se fez a descrição: os dez agrimensores que medem pela fertilidade e não pela extensão; a sorte estreita de Benjamim.
- Isidoro, *In Iosue* XV (v. 7): os levitas têm o Senhor por herança; «clero» = «sorte» (o mesmo capítulo comenta também Js 13,14.33; copiado por Rábano e pseudo-Beda).
- Agostinho, *Enarrationes in Psalmos* 61, 7 (v. 28): «Jebus, que é Jerusalém»: a cidade velha é tomada e a nova edificada, como o homem velho de Adão dá lugar ao novo.

## Como se procurou
- Corpus Corporum (mlat.uzh.ch): busca de frase em todo o texto (frases dos versículos na Vulgata, nomes próprios em várias grafias, «civitates refugii», «sex civitates», «ultor sanguinis», «altare infinitae magnitudinis», «Ruben et Gad», «Phinees» etc.); leitura das obras já em cache (`PRINC/pesquisa/cache/josue/latinos`) e das baixadas para `~/.cache/taioe-cont-js18-22/latinos/cc/`. Scripts em `~/.cache/taioe-cont-js18-22/latinos/` (`busca.py`, `ctx.py`, `orig.py`, `dados1-3.py`, `construir.py`).
- Textos do Corpus Corporum (PL de Migne, revisto; sem OCR). Tirados do `original`: números de coluna, notas de Migne, números de nota, variantes entre colchetes e os números de página perdidos no meio do texto; grafia de Migne mantida (ex.: «Gab» em Comestor, «percorum» em Agobardo). Egéria é do CSEL 39 (Geyer).
- Conferido com `command grep -rlF` em `WT/conteudo/`: nenhuma abertura de excerto repete outro já publicado.

## Quem não comenta (ou só copia)
- Rábano, *Commentaria in Iosue* III: nos caps. IX–XIV só copia Orígenes (marcas «Ex Adamantio»), Agostinho e Isidoro; não entra como autor próprio (exceção: Js 20, ver abaixo).
- pseudo-Beda (*Quaestiones super Iesu Nave*): cópia de Isidoro; entra só Isidoro.
- Tertuliano, Cipriano, Lactâncio, Hilário, Gregório de Elvira, Máximo de Turim, Cesário, Beda, Cassiano, Bernardo, Gregório Magno (fora do que já foi publicado), Hugo de São Vítor: sem passagem sobre o capítulo (busca por frase no Corpus Corporum e `_ausentes-*.md` da base).
- Agostinho, *Quaestiones* VI e *Locutiones*: nenhuma entrada sobre Js 18.
- Rábano, cap. IX (Js 18): é todo Orígenes (H23, a sorte e Jerusalém em Benjamim): fica com o grupo gregos.
- Ambrósio, *Exhortatio virginitatis* VI, 39–40 (a sorte lançada, Js 18,10): já publicado em Js 14 (`ambrosio-exhvirg-6-39-40-a-sorte-antiga-e-a-nova`); Ruperto XXIII (a sorte e a graça): já publicado em Js 13.
- Sermão LXXI («Auctor incertus», Corpus Corporum idno 11103, da PL, provável séc. XII): usa «marcetis ignavia» e cita Jerônimo sobre o livro de Josué como figura da Igreja; autor desconhecido, só pista.

## Autores novos
nenhum.

## Para outros capítulos
- Damião, *De variis sacris quaestionibus* (a Alberico; PL 145, 622–623): junta Js 17,15 e 18,3 («subir ao monte, desbastar a floresta») para exortar o monge a estudar a Escritura; Damião já tem um achado em Js 17 e um aqui.
- Jerônimo, *In Hieremiam* (sobre Jr 6,1) e *Excerpta de aliquot Palestinae locis*: «Jerusalém, na tribo de Benjamim, ninguém ignora» (Js 18,28), literal.
- Comestor, mesmo cap. XIII, fecha com Josué e Caleb sem sorte, os levitas e as cidades de refúgio (entrou em Js 19 o trecho sobre Josué).
