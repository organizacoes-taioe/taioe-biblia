# Relatório modernos: 1 Sm 20 (A aliança de Davi e Jônatas)

2 achados em `achados-modernos.json` (meta 8 a 12).

## O que entrou

- `tomas-heb-1-lect-3-davi-jonatas-mediador` (trecho 1, vv. 5,6,7,8,9,10,11,12,13; Santo Tomás de Aquino, Comentário à Carta aos Hebreus; relevância 1): Tomás compara a saída e a introdução do Filho ao mediador que primeiro vai ao encontro do príncipe e depois lhe leva o reconciliado, como Jônatas entre Davi e Saul; assim Cristo, mediador entre Deus e os homens.
- `sales-traite-i-9-comparar-jonatas-e-davi` (trecho 1, vv. 17; São Francisco de Sales, Tratado do amor de Deus; relevância 2): Francisco de Sales vê no amor de Jônatas por Davi, «como a sua própria alma», um exemplo da perfeição do amor que une várias almas numa só, ao lado do «um só coração e uma só alma» dos primeiros cristãos.

## Como se procurou

Busca: `base/` de cada capítulo (Tomás, Lápide, Dionísio, Caetano, liturgia); varredura do Corpus Thomisticum fora da Suma (Scriptum, Contra gentiles, Questões disputadas e quodlibetais, comentários bíblicos: ~500 páginas, procurando «I Reg. XVI–XX», «intuetur cor», «quae parent», Goliath, Ionatha, Michol, Naioth); a Suma já estava cortada em `base/tomas-suma-pecas-que-citam-1samuel.md` (só 1 Sm 16 e 17 têm peças; 18–20 não têm nenhuma); Newman (258 sermões do newmanreader: PPS 1–8, Oxford, Subjects, Occasions, Discourses); Francisco de Sales (20 tomos de Annecy, OCR do archive.org, buscando Goliath, Jonathas, Michol, Najoth, «I Reg. xvi–xx»); João da Cruz (obras completas DCO); Boaventura (Opera omnia, Quaracchi, tomos 1, 3, 6, 7, 9 e 10 em OCR do archive.org; tomos 2, 4, 5 e 8 deram erro 503 e não foram varridos); Papa Francisco (Meditações Quotidianas de 2014, 2016, 2018, 2020; audiência de 24/06/2020; exortações e encíclicas); Escrivá (índice e cache de escriva.org); Catecismo (§ 695).

## Quem não comenta / não entrou

Não entraram: **Antônio de Pádua** (só 14 dos sermões da DCO abertos, sem 1 Sm 16–20; o índice da DCO não abriu, e o Goliath do sermão 17 cita 2 Sm 21,19); **Afonso** (a concordância do IntraText não abre: certificado inválido; a *Traduzione dei Salmi*, Sl 143 «contra Golias», só em OCR com «s» longo, não conferido na imagem); **Teresinha, Teresa de Ávila, Catarina de Sena, Vianney, Belarmino, Luís de Granada, Hugo de São Caro, Alberto Magno, Lourenço de Brindisi, Bossuet**: texto não achado ou sem passagem sobre estes capítulos no que abri (Catarina: *Diálogo* sem Davi/Golias/Jônatas; João da Cruz: só 1 Sm 18,1 e 28); **Lápide, Dionísio, Caetano**: OCR ruim, sem leitura segura (não citei); **Bento XVI, João Paulo II, Leão XIV**: Angelus do 4º domingo da Quaresma A (2008, 2011, 2026) e catequese sobre o Sl 143 (21/05/2003) abertos, sem 1 Sm 16–20; **Escrivá**: só Forja 974 (17,42-44) no índice e no cache; **Catecismo** § 695 (nota 21: 1 Sm 16,13) foi retirado do cap. 16 porque o mesmo excerto já está publicado em Êxodo 30.

## Pistas e cota

Pistas: nenhuma passagem moderna achada sobre a lua nova à mesa de Saul, as flechas ou o adeus (20,41-42); Sales, *Traité* (t. V, OCR linha 13442) cita 2 Sm 1,26, não 20; Tomás, Super Heb 1 l.3 cita «I Reg. XX, 5 ss.» como exemplo de mediação. Nada em Escrivá, Francisco, Newman, João da Cruz ou Boaventura sobre «entre mim e a morte há apenas um passo» (20,3) nem sobre o beijo e o choro (20,41).

Cota: Tomás 1 e Sales 1 de 2 (**muito abaixo da meta de 8 a 12**; a regra de um terço não se cumpre com tão poucos: falta o grupo moderno em 1 Sm 20).

## Autores novos

Nenhum: todos já constam em `autores.json` (Boaventura, Sales, João da Cruz, Newman, Francisco, Escrivá, Tomás).

## Direitos e conferência

Direitos: Papa Francisco (resumos do *L’Osservatore Romano*, *Christus vivit*, audiência): `citação curta`, 2 a 3 frases. Escrivá: autorizado pelo Opus Dei (link de escriva.org). Tomás, Newman, Sales, João da Cruz, Boaventura: domínio público. OCR: Sales e Boaventura foram lidos no OCR do archive.org, com as marcas de nota, notas marginais e erros evidentes do OCR corrigidos à mão; **a página não foi conferida na imagem** (dito em `nota` de cada achado). Newman: `original` do texto do newmanreader, sem os números de página «{n}». João da Cruz: texto da DCO (cp1252). Francisco de Sales, t. VIII (plano de sermão): a citação final «ut qui in ligno vincebat» é começo truncado do prefácio da Santa Cruz.

- `grep -rlF` da primeira frase do `original` e comparação por sequências de 8 palavras com tudo o que está em `WT/conteudo/`: nenhum excerto repetido (o único, Catecismo § 695, já em Êxodo 30, foi retirado do 16). Conferido por script: mesóclise, pronome contraído, uso europeu e «vocês» nas traduções: nada.
- Os `original` foram conferidos por script contra o texto-fonte baixado (igualdade, depois de normalizar espaços e aspas); nos de OCR (Sales, Boaventura) por semelhança (0,83 a 0,93), com a ressalva acima.
