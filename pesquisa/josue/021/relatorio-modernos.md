# Js 21: relatório dos modernos

4 achados (meta 4 a 7). Cornélio a Lápide 1; Dionísio, o Cartuxo 1; Tomás de Aquino 1; João Paulo II 1.

Por trecho: trecho 1: 1, trecho 2: 3.

## O que entrou
- Cornélio a Lápide, *Comentário a Josué*, cap. XXI, sobre o v. 1 (vv. 1, 2): Lápide explica a dispersão dos levitas pelas quarenta e oito cidades: a pena de Jacó a Levi virou, por obra de Deus, missão de espalhar em todas as tribos a doutrina e a piedade. Relevância 3.
- Dionísio, o Cartuxo, *Comentário a Josué*, cap. XXI, art. 29, sobre os vv. 41-43 da Vulgata (vv. 43, 44, 45): Dionísio resolve a aparente contradição entre «o Senhor deu toda a terra» e as nações que ficaram: a promessa foi cumprida pouco a pouco, no ritmo em que Israel podia povoar a terra. Relevância 2.
- São Tomás de Aquino, *Comentário à Carta aos Hebreus*, cap. 4, lição 1 (vv. 44): Tomás, comentando Hb 4,8, explica que o repouso que Josué deu a Israel na terra prometida (Js 21,44) foi um repouso temporal e sinal do repouso eterno. Relevância 3.
- São João Paulo II, *Carta apostólica «Dies Domini»*, n. 8 (vv. 44): João Paulo II cita Js 21,44 entre os textos do repouso dado a Israel na terra prometida, que o Novo Testamento relê como o repouso definitivo em que Cristo entrou. Relevância 2.

## Descartado ou em reserva
- Lápide, v. 2 (por que os levitas receberam mais cidades que as outras tribos: honra do sacerdócio, falta de vilas) e v. 41 (duas respostas à objeção das nações que ficaram; segue Agostinho, QH VI, 21): reservas.
- Dionísio, art. 29-30: os levitas foram dispersos para instruir, para repartir o encargo do sustento e para que o culto não parecesse de uma só tribo; segundo de Dionísio no capítulo, ficou como reserva.
- Belarmino, *De Clericis* I, 26 (cidades dos levitas, Hebron): já usado em Js 13 e 14, com a frase de Js 21; não repetido.

## Como se procurou
- Pré-pesquisa (`base/`, `_ausentes-modernos.md`, `BASE.md`), `proximos.md`, `fontes/josue.md` e `fontes/modernos.md`.
- Varredura por citação («Jos./Josue/Iosue/Josué/Gs/Js» e o capítulo) e por palavras-chave (Silo, cidades de refúgio, vingador do sangue, Rúben e Gad, Fineias, altar, «ipse novit», «ne unum quidem verbum», Tamnat-Saraa, levitas, «usquequo marcetis») nos caches do PRINC: Lourenço de Bríndisi (vols. I, IV a X, XIII e XV), Belarmino (t. I a XII), Granada, Bossuet, Sales (t. I a XX), Antônio de Pádua, Teresa, Vianney, Newman, Afonso, Catecismo, Divinum Officium, lecionários, 18 mil arquivos no total (`~/.cache/taioe-cont-js18-22/modernos/busca2.py`).
- Corpus Thomisticum inteiro (266 páginas: *Suma*, *Contra gentiles*, *Sentenças*, comentários bíblicos), baixado em `PRINC/pesquisa/cache/josue/modernos18/tomas/`, por «Ios/Jos + capítulo» e por palavras-chave; Corpus Corporum por frase (séc. XIII em diante: só Tomás, Inocêncio III e outros sem Josué).
- Índices de citações do Clerus (Biblia Clerus) para Js 18,1-10, 19,10-16, 19,49-51 e 22,10-34; Js 20 e 21 sem registro.
- Dionísio, o Cartuxo, *Enarrationes in Josue* (Opera omnia, t. II, archive.org `doctorisecstati02denigoog`, OCR em `PRINC/pesquisa/cache/josue/modernos18/dion/`), lido nos cinco capítulos.
- Lápide: o texto do Lyon (Josué) e o do Vivès (Números 35), conferidos nas imagens do archive.org (folha = página + 7 no Lyon; + 31 no Vivès). Lourenço, Sales e os trechos de Lápide dos excertos, também conferidos na imagem; Belarmino e Dionísio só no OCR.

## Quem não comenta
Granada, Bossuet, Sales, Newman, Afonso, Teresa, Vianney, Catecismo (nenhuma citação de Js 21): nada. Papas: só João Paulo II, *Dies Domini* 8 (cita Js 21,44). Liturgia: Js 21 não é lido.

## Autores novos
Dionísio, o Cartuxo (1402–1471), monge cartuxo, teólogo e místico, o «Doutor Extático», comentador de toda a Bíblia; não canonizado; não oriental. «Sobre» sugerido: «monge cartuxo (1402–1471), teólogo e místico, comentador de toda a Bíblia; não canonizado». Já está em uso nos achados dos outros capítulos deste lote.

## Para outros capítulos
Numeração: Lápide e Dionísio seguem a Vulgata, dois versículos abaixo da Nova Vulgata em Js 21 (o «Ne unum quidem verbum» deles, v. 43, é o 21,45 de nós). Tomás sobre Hb 4,8 vale também para Js 1,13-15 e 23,1 (o repouso).

## Problemas
- Belarmino (Sl 77) e Dionísio: só OCR, não conferidos na imagem; a numeração de páginas de Dionísio é a do OCR (p. 86 a 97 para Js 18 a 22).
- Os campos `autor_id` seguem os nomes de `autores.json` (que usa o nome como chave). Dionísio precisa ser incluído lá.
- Js 21: João Paulo II só cita Js 21,44 numa lista (uma frase); entra como relevância 2, citação curta. Dionísio e Lápide numeram os versículos pela Vulgata (-2 em relação ao hebraico); os `versiculos` do JSON já estão na numeração da Nova Vulgata.
