# Relatório modernos: 1 Sm 1

9 achados em `achados-modernos.json`.

## O que entrou

- `tomas-st-ii-ii-83-12-ana-fala-no-coracao` (trecho 1, vv. 13; Santo Tomás de Aquino, II-II, q. 83, a. 12, corpo; relevância 3): Tomás ensina que a oração particular não precisa de voz e cita Ana, que «falava no seu coração», como quem já está disposto à devoção sem sinais externos.
- `francisco-cotidie-2014-01-14-ana-reza-como-os-humildes` (trecho 1, vv. 12,13; Papa Francisco, Meditações Quotidianas, 14/01/2014; relevância 2): Francisco vê em Ana a oração simples e angustiada de tantas boas mulheres nas igrejas, que pedem um milagre e que Heli, o sacerdote, desprezou.
- `francisco-cotidie-2016-01-12-ana-e-jesus-mansidao` (trecho 1, vv. 15,16; Papa Francisco, Meditações Quotidianas, 12/01/2016; relevância 3): Francisco lê a resposta de Ana a Heli («derramava a minha alma diante do Senhor») como a oração de dor e angústia que Jesus fez no Horto, sem queixa e com mansidão.
- `francisco-cotidie-2020-01-14-heli-uncao-abencoa-ana` (trecho 1, vv. 17; Papa Francisco, Meditações Quotidianas, 14/01/2020; relevância 2): Francisco nota que Heli, que perdera a autoridade, conservava a graça da unção e com ela abençoou Ana: o povo distingue a autoridade da pessoa e a graça do ministério.
- `joao-paulo-ii-aud-2002-03-20-tronco-seco-broto-vivo` (trecho 1, vv. 11,20; São João Paulo II, Audiência geral, 20/03/2002, n. 2; relevância 2): João Paulo II mostra Ana, que confia no Deus da vida; o seu voto é ouvido e o tronco seco da esterilidade dá um broto vivo, Samuel, consagrado ao Senhor.
- `inocencio-iii-mysteria-iii-1-ana-reza-em-silencio` (trecho 1, vv. 13; Inocêncio III, III, 1; relevância 3): Inocêncio III explica o silêncio do cânon pela oração de Ana: Deus escuta o coração, e ela obteve o que pediu com devoção silenciosa, não com clamor.
- `marulo-bene-vivendi-v-1-heli-julga-ana-embriagada` (trecho 1, vv. 12,13,14,15; Marko Marulić (Marco Marulo), V, 1; relevância 3): Marulo toma a falsa acusação de Heli contra Ana como exemplo de juízo temerário: o homem vê o rosto, só Deus conhece o coração.
- `lapide-i-regum-1-18-rosto-sereno-fruto-da-oracao` (trecho 1, vv. 18; Cornélio a Lápide, cap. 1, v. 18; relevância 2): Lápide explica que o rosto de Ana já não mudava de tristeza em alegria: pela oração entregou-se a Deus e recebeu serenidade e confiança.
- `marulo-bene-vivendi-ii-1-ana-ora-com-ardor` (trecho 1, vv. 10,15,16,17; Marko Marulić (Marco Marulo), II, 1; relevância 2): Marulo propõe Ana como exemplo de oração: tão ardente que a tomaram por embriagada, ela responde a Heli sem se perturbar, e Deus, que vê o coração, a atende.

## Como se procurou

Busca: `base/` do capítulo (Tomás, Lápide, Caetano, Dionísio, liturgia); busca de frase no Corpus Corporum (mlat.uzh.ch) por versículo, só autores de 1200 em diante; Corpus Thomisticum; vatican.va (Papas, Catecismo, «Meditações Quotidianas» de Francisco, exortações e audiências); escriva.org; texto espanhol de João da Cruz (Documenta Catholica Omnia, *Subida*). Scripts em `~/.cache/taioe-cont-1sm1-5/modernos/` (`mlat.py`, `fetch.py`, `entries*.py`). O `original` é cortado do texto baixado por script (`S(texto, início, fim)`), exceto Lápide.

**Quem não comenta / não entrou**
- Caetano e Dionísio Cartuxo: o OCR do `base/` (séc. XVI, «s» longo, abreviaturas) não permite citar letra a letra; procurei a edição de Tournai (1896) do Dionísio no archive.org (tomos 4, 6, 9, 10, 11, 19–38 e outros): o volume de I Reis não está digitalizado ali. Não entraram.
- Catecismo 489 (Ana entre as mulheres da promessa): já publicado em Gn 21 (excerto repetido, o `conferir` recusaria): retirado. Catecismo 2578 está em 1 Sm 3.
- Francisco de Sales, Afonso de Ligório, Teresa de Ávila, Catarina de Sena, Vianney, Newman, Antônio de Pádua, Boaventura, Belarmino: procurados na web (WebSearch, Gutenberg, DCO); nenhum texto sobre Ana achado em forma citável (IntraText fora do ar para o `curl`; Catarina, texto inteiro do *Diálogo* no Gutenberg: nenhuma menção a Ana, Heli ou Samuel).
- João Paulo II, *Mulieris dignitatem* 3 (Deus se dirigiu à mãe de Samuel e de Sansão): de passagem, não entrou.
**Armadilha**: Lápide 1,18 e Marulo: «vultus non sunt amplius in diversa mutati» (Vulgata) não aparece no nosso texto; só entrou o que explica a paz no rosto (Lápide lê o hebraico).
**Pista**: Francisco, *Meditação* de 13/01/2014 («Un amore artigianale», Ana que chora: «nel pianto di Anna c’era la preparazione alla nascita del grande Samuele»): não entrou (o resumo do L’Osservatore é de segunda mão). Bento XVI, *Verbum Domini*, Francisco, *Amoris laetitia* e *Gaudete et exsultate*, Leão XIV, *Dilexi te*: varridos por «Samuele», sem Ana.
**Meta**: 9 achados (meta 12–18): faltaram santos modernos com texto aberto sobre Ana.

## Autores novos

Marko Marulić (Marco Marulo), 1450–1524, humanista e poeta católico de Split, autor de *De institutione bene vivendi per exempla sanctorum* (1506); `autor_id` `marulo`; não oriental; não está em `ferramentas/autores.json` desta worktree (já usado em outros livros: cadastrar).

## Direitos e conferência

- Papas e Catecismo: `citação curta` (duas ou três frases). Escrivá: autorizado pelo Opus Dei, com o link do escriva.org. Tomás (Corpus Thomisticum), Inocêncio III, Marulo, Lápide, João da Cruz: domínio público.
- Os textos de «Meditações Quotidianas» de Francisco são resumos do L’Osservatore Romano com falas do Papa entre aspas; os recortes que abrem aspas sem fechar estão marcados em `nota`.
- Lápide: OCR do archive.org muito ruim; o `original` dos trechos de Lápide foi corrigido à mão por leitura (só frases de leitura segura), **sem conferir a página na imagem**; está dito em `nota` de cada um.
- `grep -rlF` e comparação por sequências de 8 palavras com `conteudo/`: nenhum excerto repetido (Catecismo 489 retirado).
