# Êxodo 13: relatório do grupo gregos

6 achados em `achados-gregos.json`.

## O que entrou
- `teodoreto-quaest-ex-24-os-primogenitos-para-proveito-do-povo` (Teodoreto de Ciro, Quaest. in Ex. XXIV; trecho 1, vv. 2,12,13,14,15): Teodoreto explica que Deus não tem necessidade das ofertas: a lei dos primogênitos servia para que o povo guardasse a memória da libertação e dela tirasse proveito.
- `cirilo-glaph-ex-2-o-jumento-resgatado-por-um-cordeiro` (São Cirilo de Alexandria, Glaph. in Ex. II; trecho 1, vv. 13): Cirilo vê no jumento impuro, resgatado por um cordeiro, a figura de Cristo, que morreu pelos pecadores como o cordeiro pelo jumento, e faz santo e aceitável o que era profano.
- `cirilo-de-adoratione-13-o-caminho-longo-e-a-pedagogia-da-lei` (São Cirilo de Alexandria, De ador. III; trecho 2, vv. 17,18): Cirilo explica por que Deus não levou Israel pelo caminho curto: a Lei, com seus rodeios e sombras, foi um pedagogo que preparou o povo, enquanto Cristo mostra o caminho direto, o da fé.
- `nissa-vida-moises-2-121-a-nuvem-que-guia-e-o-espirito` (São Gregório de Nissa, Vida de Moisés II, 121; trecho 2, vv. 21,22): Gregório vê na nuvem que guia o povo a graça do Espírito Santo, que dirige os dignos para o bem e abre diante deles o caminho pela água, onde o perseguidor desaparece.
- `nissa-vida-moises-1-30-a-nuvem-sombra-de-dia-fogo-de-noite` (São Gregório de Nissa, Vida de Moisés I, 30; trecho 2, vv. 21,22): Gregório faz notar que a nuvem não era um fenômeno natural, mas prodígio divino: de dia dava sombra e orvalho contra o sol ardente, de noite era fogo que iluminava Israel como uma tocha.
- `crisostomo-droside-os-ossos-de-jose-sao-esperanca` (São João Crisóstomo, Hom. de s. Droside 5; trecho 2, vv. 19): Crisóstomo explica por que José mandou levar os seus ossos: não por cuidado da sepultura, mas como penhor de esperança para o povo oprimido, que veria nos ossos a certeza do regresso à terra prometida.

## Como se procurou
- Texto grego dos achados cortado por script (`cut.py`) do texto convertido por `pdftotext` dos PDFs da «Ψηφιακή Πατρολογία» (Univ. do Egeu), em `khazarzar.skeptik.net/pgm/PG_Migne/`; palavras partidas na quebra de linha foram juntadas por script e conferidas por lista de formas desconhecidas. **Não conferido contra a imagem da PG.** Colunas da PG só onde o PDF as traz; as outras vão marcadas «não conferida».
- Reaproveitou-se o corpus da rodada Êx 6–10 (Nissa, Cirilo, Teodoreto, Orígenes, Nazianzeno, Damasceno, e **todo o Crisóstomo da PG 47–64**, 399 PDFs) e baixaram-se, nesta rodada: Melitão (*De pascha*), Eusébio (*De solemnitate paschali*), Cirilo de Jerusalém (*Mystagogiae*), Nissa (*In sanctum pascha*, *In diem luminum*, *In inscriptiones Psalmorum*, *De occursu domini*, *De virginitate*), Nazianzeno (Or. 1), Basílio (Hom. 13, ao batismo), Cirilo de Alexandria (*Epistulae paschales* e *Comm. in Lucam*) e Atanásio (*Ep. ad Marcellinum*).
- Busca por regex sem acentos sobre todo esse corpus (palavras do versículo na LXX: «σκυλ-», «γρυξ-», «τί βοᾷς πρός με», «ἄσωμεν τῷ Κυρίῳ», «ἵππον καὶ ἀναβάτην», «ξύλον…Μερρᾶ», «δώδεκα πηγαί» etc.), lendo e escolhendo cada trecho. Na web, **só o khazarzar**: não se consultou Corpus Corporum, vatican.va nem outros sites (a rodada pedia, mas o grupo gregos não precisou deles para o grego).
- Não procurados nem lidos: hinografia bizantina (cânones de Moisés, Cosme, Damasceno), Romano o Melodista, Máximo Confessor, Jacó de Sarug, Atanásio (*Cartas festais*, só siríaco/copto), Efrém (*Hinos sobre os ázimos* e sobre a Páscoa, só siríaco) e Afraates (siríaco: `base/aphrahat-*`). Procópio e o latim de Efrém (OCR ruim) não foram usados.

## Quem não comenta / limites
- Só 6 achados (pedido: 7 a 10). **Retirei por duplicata** o Crisóstomo, *In Mt.* 72 (os filactérios, v. 9.16), já publicado em Nm 15, e **por excesso de Cirilo** (já tem 2 de 6) a *Carta pascal* (PG 77, 704, o resgate dos primogênitos), o *Glaph.* II (PG 69, 437, o primogênito, imagem de Cristo) e o *De adoratione* III (PG 68, 268-269, a coluna de nuvem e de fogo é Cristo): ficam como pista (os cortes estão em `~/.cache/taioe-cont-ex11-15/gregos/orig.json`).
- Não achei grego sobre «ossos de José» além do Crisóstomo (*De s. Droside*, PG 50, 690-691: entrou), nem sobre o jumento resgatado além do Cirilo (*Glaph.*). **Apresentação no templo** (Lc 2,22-23): *De occursu domini* (atribuído a Nissa e a Crisóstomo, ambos espúrios) baixado e não usado; Orígenes, Ambrósio e Beda ficam para os latinos.

## Conferência e direitos
- Os textos de Nissa (*Vida de Moisés*, *De virginitate*), de Teodoreto (*Quaest.*), de Melitão (*Peri Pascha*) e de Cirilo de Jerusalém (*Mystagogiae*) seguem edições modernas, e as catequeses de Crisóstomo (série Stavronikita) a de Wenger (SC 50): vão com `"direitos": "citação curta"` e 1 a 3 frases (a numeração das seções de Melitão e as colunas da PG não foram conferidas). O resto é PG (domínio público): Crisóstomo (outras obras), Cirilo de Alexandria, Nazianzeno, Basílio, Eusébio, Orígenes.
- Autores: todos já constam em `ferramentas/autores.json`; **nenhum autor novo**. Orígenes só como «escritor eclesiástico». Os pseudo-Crisóstomos (*In sanctum pascha*, sermões 1–5 «fort. Apolinário», o sermão catequético e outros) ficaram de fora por serem espúrios ou de Apolinário.

## Para o `proximos.md` (outros capítulos do Êxodo)
- **Êx 13,21-22 e 14,19-20**: Cirilo, *De adoratione* III (PG 68, 268-272: a coluna e o anjo são Cristo); Nissa II, 121 (a nuvem é o Espírito) e 1, 30 (já aqui).
- **Êx 15,20-21**: Crisóstomo, *Hom. dicta postquam reliquiae martyrum* (PG 63, 471: Maria leva os ossos de José e canta com címbalos): não usado por falar a uma pessoa que o texto não nomeia.
