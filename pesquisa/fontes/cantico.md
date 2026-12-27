# Cântico dos Cânticos: mapa das fontes (pré-pesquisa de 2026-12-27)

Mapa do Cântico (8 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `cantico-base`), com os relatórios dos
três grupos copiados abaixo, cada um em duas levas (originais e `PEDIDO.md` em `pesquisa/cache/cantico/relatorios/`).

- **Onde estão os textos**: `cantico/<ccc>/base/<autor>-<obra>.md`; índice `cantico/<ccc>/BASE.md`; em cada `base/`, os
  `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`. 499 textos ao todo, 108 orientais.
- **Scripts**: `pesquisa/ferramentas/base/ct-{lat,gregos,ori,mod}-*.py`; módulos `_cantico_comum.py` (NV, Vulgata antiga de Jerônimo com
  `cap_vg`, LXX `Cant`) e `ct-*-comum.py`. Refazer: `ct-tudo.py` (não rodado inteiro; cada script rodou sozinho).
- **Numeração**: nossa = NV = hebraico. Na Vulgata antiga, que os latinos citam, o cap. 1 anda um versículo (Vg 1,1 = nosso 1,2), o nosso
  6,1 é Vg 5,17 e o nosso 7,1 é Vg 6,12. A NV difere muito da Vulgata antiga neste livro: conferir o versículo pelo conteúdo. Haimo,
  Angelomo e Alano foram cortados pelos capítulos da Vulgata (6,1 e 7,1 ficam no capítulo anterior); Ct 4,16b vai no cap. 5 em Lápide e no
  Ambrósio de Guilherme.
- **Principais**: Bernardo (86 sermões, Ct 1,1–3,1: cap. 1 = sermões 1–46; 2 = 47–74; 3 = 75–86) e Gilberto de Hoyland, que o continua
  (3,1–5,10); Orígenes (homilias na versão de Jerônimo e comentário na de Rufino, Ct 1–2); Gregório de Nissa (15 homilias, 1,1–6,9);
  Teodoreto, Fílon de Carpásia e Procópio (os 8); Gregório Magno (autêntico só até 1,8; o resto é de Roberto de Tombelaine); Beda, Apônio,
  Ruperto e Alano (leitura mariana), Honório, Guilherme de Saint-Thierry (1–3), Lápide (Vivès, t. VII–VIII, OCR); Ambrósio, *De Isaac*
  (inteiro); Santa Teresa, *Conceptos del amor de Dios* (Ct 1–2); São João da Cruz; São Francisco de Sales, *Déclaration mystique*.
- **Atribuições**: «Ambrósio, *Commentarius*» é a compilação de Guilherme de Saint-Thierry; os dois comentários que correm com o nome de
  Tomás são de outros («Salomon inspiratus», atribuído a Haimo; «Sonet vox tua», a Egídio Romano: atribuições a conferir); a homilia de
  «Atanásio» (PG 27) é de autoria duvidosa; Hipólito está em tradução alemã moderna (GCS 1): citação curta.
- **Textos por capítulo**: 1: 75 · 2: 77 · 3: 60 · 4: 67 · 5: 63 · 6: 57 · 7: 48 · 8: 52. Mais fracos: 7, 8, 6.
- **Conferido por script** (capítulo dominante de cada arquivo corrido, `cap_vg` no latim e `pontuar` no grego): certos; sem medida, por OCR
  ruim, a Glosa 4 e 6 e Hugo de São Caro 5. Nas passagens de `medievais` e `padres`, 7 de 319 parágrafos com capítulo duvidoso.
- **Não feito**: orientais (nada cortado: Efrém sem o Cântico legível nos OCR, Afraates só um eco, Narek e Tiago de Sarug sem texto aberto);
  Nilo de Ancira e Pselo; Frei Luís de León (OCR do itálico; tentar a edição de 1604); Caetano; Annecy t. 22–26 de Sales (páginas de erro
  no cache); recreações de Teresinha; Papas além das três catequeses de 1984, *Deus caritas est*, *Mulieris dignitatem* e *Amoris laetitia*.


## Relatório do grupo lat (Cântico, 2026-12-27)

## Cortado (scripts pesquisa/ferramentas/base/ct-lat-*.py; arquivos em cantico/<ccc>/base/)
- Texto limpo (Corpus Corporum, cache): Orígenes-Jerônimo (1–2), Gregório Magno, Beda (livros II–VI), Alcuíno, Ambrósio-Guilherme, Bruno, Ruperto, Honório (Expositio e Sigillum Mariae), Bernardo (86 sermões, caps 1–3, 5 arquivos), Gilberto (48 sermões, caps 3–5), Guilherme «ex Bernardo» (1–2), Ricardo de São Vítor (3–5), Filipe de Harveng, Tomás Cisterciense.
- OCR: Glosa com Lira, Dionísio Cartuxo, Hugo de São Caro, Bossuet (os 8 capítulos cada).

## O que é aproximado / não conferido
- Cortes conferidos só pelos cabeçalhos, lemas e amostra do começo dos arquivos; o miolo e o fim não foram lidos.
- OCR (4 obras): fronteiras aproximadas; Hugo e Bossuet com folga de ~1 página; Dionísio: começo dos caps 2, 6 e 8 inferido pelos cabeçalhos corridos.
- Glosa: três colunas misturadas no OCR.
- Ricardo: divisão 3/4/5 nos capítulos XV e XXXII dele, pelo lema dominante. Filipe: idem, nas fronteiras entre os capítulos dele.
- Segunda leva (ver relatorio-lat2.md): Lápide, Guilherme (Expositio própria, 1–3), Alano, Haimo, Angelomo, Justo de Urgel, Apônio.
- Ambrósio-Guilherme: o trecho sobre Ct 4,16b («Veniat dilectus», Vg 5,1) ficou no cap. 5.
- Gilberto: sermões agrupados por número (cap 3 = 1–21; 4 = 22–40; 5 = 41–48), pelo lema; o sermão 21 e o 40 estão na fronteira.
- Bernardo: cap 1 = sermões 1–46; 2 = 47–74; 3 = 75–86 (cada sermão inteiro).
- Gregório: autêntico só até 1,8; o resto está gravado com a nota (Roberto de Tombelaine, atribuição não conferida).
- Arquivos grandes (Tomás, Bernardo, Gilberto, Filipe: 150–450 mil caracteres).

## Pistas (base/_pistas-lat.md e _pistas-lat-beda.md)
Caetano, Luís de León; Beda livros I e VII.

## Ausentes
Nenhum confirmado.

## Contagem por capítulo (arquivos deste grupo)
- cap 1: 25
- cap 2: 25
- cap 3: 26
- cap 4: 23
- cap 5: 22
- cap 6: 20
- cap 7: 20
- cap 8: 20


## Relatório lat, 2ª leva (2026-12-27)

## Cortado (OCR do archive.org, em cache/cantico/)
- Lápide, Vivès 1868, t. VII (caps 1–3) e t. VIII (3–8). lapide_t4 confirmado sem o comentário (só o índice).
- Guilherme de Saint-Thierry, Expositio altera (PL 180): caps 1–3.
- Alano de Lille (PL 210), Haimo (PL 117), Angelomo (PL 115), Justo de Urgel (PL 67), Apônio (Roma 1843): 8 caps.

## Conferência do miolo (C.cap_vg no arquivo inteiro, 181 arquivos)
- Corrigidos: Bossuet (fronteiras erradas: caps 2 e 3 vinham dominados pelo seguinte) e Lápide 4/5 (o texto do cap. 5 ficava no 4).
- Restam 3 alertas: Glosa 4 e 6 e Hugo 5, com 1 a 6 pontos (OCR ruim demais para medir; fronteiras não confirmadas por este teste).
- O teste só mostra o capítulo dominante: não garante o ponto exato da fronteira. Arquivos de OCR muito ruidoso podem passar sem pontos.

## Aproximado
- Apônio: livros inteiros por capítulo (1: I–II; 2: III–IV; 3: V; 4: VI–VII; 5: VIII; 6: IX; 7: X; 8: XI–XII).
- PL: fronteiras pelos cabeçalhos CAPUT da Vulgata antiga, sem separar Ct 6,1 e 7,1 (Haimo, Angelomo, Alano); Justo já pelos lemas na nossa numeração.
- Ct 4,16b («Veniat dilectus»): em Lápide vai no cap. 5.
- «Compendium» do sentido literal (fim do t. VIII de Lápide) não cortado.

## Falhou / pista
- Frei Luís de León (1582): baixado, OCR do itálico não permite cortar; tentar a edição de 1604 (bub_gb_kT3IBmrKMA8C).
- Caetano: sem comentário achado (não confirmado).

## Contagem por capítulo (arquivos deste grupo)
- cap 1: 25
- cap 2: 25
- cap 3: 26
- cap 4: 23
- cap 5: 22
- cap 6: 20
- cap 7: 20
- cap 8: 20


## Relatório: grupo gregos (gregos e orientais), Cântico (2026-12-27)

Scripts `pesquisa/ferramentas/base/ct-gregos-*.py` e `ct-ori-siriaco.py`; módulo do grupo `ct-gregos-comum.py`.

## Cortado (`cantico/<ccc>/base/`)
| Arquivo | Obra | Caps | Observação |
|---|---|---|---|
| nissa-hom-cant | Gregório de Nissa, 15 homilias (+ prólogo) | 1–6 | homilias 4, 7 e 10 repetidas nos dois capítulos; versículos por homilia aproximados (GNO: citação curta) |
| teodoreto-cant | Teodoreto, Explanatio (PG 81) | 1–8 | pela divisão do próprio comentário; pontas não conferidas versículo a versículo |
| procopio-catena-cant | Procópio, catena (PG 87/2) | 1–8 | traz Nisseno, Orígenes, Nilo, Cirilo, Fílon de Carpásia, Apolinário (só pista) |
| origenes-rufino-cant | Orígenes/Rufino, Commentarium (GCS 33) | 1–2 | OCR com aparato e números de linha misturados: transcrever da imagem |
| origenes-escolios-cant | escólios atribuídos a Orígenes (PG 17) | 1–8 | cadeia de autoria mista |
| origenes-fragmentos-livros-cant | fragmentos gregos dos Livros X | 1–2 | corte pelos lemas |
| origenes-tomo-juventude-cant | Filocalia 7 | 1 | fragmento de método |
| cirilo-fragmentos | Cirilo de Alexandria (PG 69) | 1–8 | corte à mão; fronteiras 5–8 aproximadas, trechos muito curtos |
| atanasio-hom-cant | pseudo-Atanásio (?), homilia | 4, 5 | inteira nos dois |
| atanasio-escolios-cant | escólios | 1, 3, 4 | |
| atanasio-synopsis-cant | Synopsis Scripturae, livro 16 | 1 | |
| filon-carpasia-cant | Fílon de Carpásia, Enarratio (PG 40, OCR do archive.org) | 1–8 | só as linhas gregas; há linhas perdidas e restos de notas |
| hipolito-fragmentos-cant | Hipólito, fragmentos (GCS 1, versão alemã) | 1–5 | tradução de tradução; autenticidade mista |
| metodio-banquete-cant | Metódio, Banquete VII | 4, 6 | discurso inteiro; OCR com aparato |
| *-passagens | citações em 547 obras gregas do cache | 1–8 | 44 arquivos, 13 autores; 4-gramas da LXX: aproximado, não conferido bloco a bloco (o pseudo-Atanásio da Synopsis pode repetir o arquivo próprio) |

Obras por capítulo (sem passagens): 1: 13; 2: 11; 3: 9; 4: 11; 5: 9; 6: 7; 7: 5; 8: 5. Arquivos de passagens: 6, 11, 4, 8, 7, 3, 2, 3.

As homilias de Orígenes (Jerônimo) ficaram com o grupo latino.

## Pistas (`_pistas-gregos.md`, `_pistas-orientais.md`)
- Nilo de Ancira (khazarzar sem PG 79; extratos na catena de Procópio); Pselo e «três Padres» (PG 122: sem este texto no khazarzar).
- Hipólito: originais georgiano, armênio e eslavo (CSCO) não obtidos.
- Gregório de Narek; Tiago de Sarug (siríaco sem índice); Afraates (cap. 2, eco de Ct 2,12–13; o OCR perdeu o latim).

## Ausentes
- Nisseno: caps. 7–8. Orígenes/Rufino: caps. 3–8 (o que resta para em 2,15).
- Efrém: não se conhece comentário; nada legível nos OCR do cache. Afraates: não cita expressamente (prefácio de Parisot), exceto o eco do cap. 2.

## Conferência (2ª leva)
- `C.pontuar`: todos os arquivos gregos corridos têm o capítulo certo como dominante. Cirilo 5 e 6 não pontuam (citações curtas demais): conferidos pela leitura dos lemas, sem mudança.
- Passagens: amostra de 25 dos 123 blocos (um em cada cinco), todos do Cântico e do capítulo certo.

## O que falhou ou ficou por fazer
- PG 122 não baixada; nenhum texto oriental cortado.
- O juízo sobre Sarug e Narek vem de buscas curtas e de conhecimento geral.


## Relatório: grupo gregos, 2ª leva, Cântico (2026-12-27)

- Cortados: Fílon de Carpásia (PG 40, caps. 1–8), Hipólito (GCS 1, alemão, 1–5), Metódio, Banquete VII (caps. 4 e 6).
- Scripts novos: ct-gregos-filon.py, ct-gregos-hipolito.py, ct-gregos-metodio.py; atualizados: ct-gregos-pistas.py, ct-ori-siriaco.py.
- Orientais: nada cortado. Efrém: sem «Cant.» legível em efrem_djvu/efrem2_djvu. Afraates: Parisot baixado; só o eco de Ct 2,12–13, com o latim perdido no OCR. Narek: duas buscas no archive.org sem tradução aberta. Sarug: só siríaco, não varrido.
- Nilo e Pselo: sem o texto no khazarzar.
- Conferência: cortes gregos corridos certos pelo C.pontuar (Cirilo 5–6 pela leitura); amostra de 25/123 passagens toda certa. Nenhum corte precisou de correção.
- Detalhe em relatorio-gregos.md.


## Cântico, pré-pesquisa, grupo mod: relatório (2026-12-27)

## Cortado (pesquisa/cantico/<ccc>/base/)
- Latinos (`ct-mod-latinos.py`, todo o Corpus Corporum do cache): `*-passagens-sobre-cantico.md` (Agostinho, Jerônimo, Gregório, Bernardo, Cipriano, Ambrósio, Cassiano/Isidoro, Padres, medievais, poetas) e Ambrósio obra por obra (Sl 118, virgindade, mistérios, sacramentos), Cipriano De unitate.
- Obras que percorrem o Cântico (`ct-mod-inteiras.py`): Ambrósio, De Isaac INTEIRO; Jerônimo, Adv. Iov. I, 30–31 (só Ct 1–4) e Ep. 22; Agostinho, De civ. Dei XVII, 20 (em Ct 1).
- Santos (`ct-mod-santos.py`): Teresa, Conceptos INTEIRO (Ct 1 e 2); João da Cruz; Francisco de Sales; Teresinha (Ms A, B, C); Montfort; Afonso; Bossuet (sermões).
- Papas (`ct-mod-igreja.py`, citação curta): 3 catequeses de 1984, Deus caritas est, Mulieris dignitatem, Amoris laetitia.
- Pistas: Catecismo, liturgia (Divinum Officium + Lecionário), São Josemaria (pontos inteiros em `_pistas-escriva.md`).

## Aproximado / não conferido
- Cortes por parágrafo ou janela, por máquina; só amostras foram lidas. A divisão do De Isaac e do Adv. Iov. por capítulo é por programação dinâmica (De Isaac, Ct 1: 64 parágrafos, inclui o começo sobre Isaac).
- `medievais` e `padres` bateram no teto em quase todos os capítulos (o resto está em `_pistas-mod-latinos.md`, em parte). Conferir atribuições «Auctor incertus».
- `jeronimo-adversus-iovinianum-outros.md` repete parágrafos de I, 30–31.
- Lecionário atual: lista do pedido/memória, a conferir no Ordo.
- Versículo convertido da Vulgata antiga; citações «(Ct n, v)» das edições modernas ficam como estão.

## Falhas e o que falta
- Segunda leva (Tomás, Déclaration de Sales, Teresinha cartas/poesias/orações, Moradas, conferência): ver `relatorio-mod2.md`.
- Annecy t. 22–26 no cache são páginas de erro do archive.org (não varridos). Vale para outros livros.
- Montfort: só o Traité (o Secret de Marie não). Afonso: só 4 obras. Teresinha: recreações pias não.
- Papas: Verbum Domini, homilias e outras catequeses não varridas. Agostinho: só o que o Corpus Corporum do cache tem.

## Por capítulo (arquivos do grupo)
- Ct 1: 29 arquivos, 401 KB
- Ct 2: 28 arquivos, 379 KB
- Ct 3: 20 arquivos, 192 KB
- Ct 4: 23 arquivos, 284 KB
- Ct 5: 24 arquivos, 248 KB
- Ct 6: 23 arquivos, 236 KB
- Ct 7: 17 arquivos, 103 KB
- Ct 8: 21 arquivos, 225 KB


## Cântico, grupo mod, segunda leva: relatório (2026-12-27)

## Feito
- Tomás (`ct-mod-tomas.py`): 157 pistas por versículo em `_pistas-mod-tomas.md` (350 páginas em cache, 104 da Suma: não é a obra inteira). Os dois comentários, 8 capítulos cada: `egidio-romano-sonet-vox.md` (xc2) e `haimo-salomon-inspiratus.md` (xcc), autor marcado «pseudo-Tomás», com a atribuição do Corpus Thomisticum (a conferir). Haimo, portanto, já está coberto para o grupo lat.
- Sales (`ct-mod-sales-declaration.py`): `sales-declaration-mystique.md` nos 8 capítulos (inteira: 6 discursos + dissertação), de Œuvres complètes «Opuscules» antiga (archive.org bub_gb_WPT9QrYYGAMC), OCR; não é Annecy.
- Teresinha (`ct-mod-teresas.py`): 325 páginas (cartas, poesias, orações dos índices); `teresinha-cartas-poesias-oracoes.md` em Ct 1, 2, 4, 6, 7. Recreações pias: não varridas.
- Moradas: `teresa-moradas.md`, 5 janelas, todas em Ct 2 (capítulo presumido). «Béseme» não aparece no texto em cache.
- Conferência de `medievais`/`padres`: 1 em 5 lidos (a partir do 3º de cada arquivo), todos são do Cântico. Capítulo: 7 de 319 parágrafos entraram só por sequência de palavras e citam outro capítulo (medievais Ct 5 e 7; padres Ct 4, 5, 7, 8): conferir ao usar.
- Retirada a Regra de São Bento com comentários (cc 21434: o texto era dos comentadores modernos, não de Bento).
- `jeronimo-adversus-iovinianum-outros.md` sem os parágrafos de I, 30–31.

## Aproximado
- Limites dos discursos de Sales (o que atravessa dois capítulos vai nos dois: II em Ct 2–3, III em 3–4, IV em 5–6).
- Egídio, «sonet vox»: a fronteira Vg 6/7 não foi recortada (o lema «Revertere» fica onde o comentador o pôs): conferir o começo de Ct 7.
- Teresinha: expressões achadas por máquina; nem toda é eco certo.

