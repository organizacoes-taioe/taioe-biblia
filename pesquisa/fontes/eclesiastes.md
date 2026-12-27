# Eclesiastes: mapa das fontes (pré-pesquisa de 2026-12-27)

Mapa do Eclesiastes (12 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `eclesiastes-base`), com os
relatórios dos três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/eclesiastes/relatorios/`).

- **Onde estão os textos**: `eclesiastes/<ccc>/base/<autor>-<obra>.md`; índice `eclesiastes/<ccc>/BASE.md`; em cada `base/`, os
  `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`. 439 textos ao todo, 149 orientais.
- **Scripts**: `pesquisa/ferramentas/base/ec-{lat,gregos,ori,mod}-*.py`; módulos `_eclesiastes_comum.py` (NV «Ecclesiastes», LXX `Qoh`) e
  `ec-*-comum.py`. Refazer: `ec-tudo.py` (não rodado inteiro; cada script rodou sozinho).
- **Numeração**: nossa = NV = hebraico. Na tradição latina 4,17 pode vir como 5,1 (o cap. 5 anda um versículo) e o nosso 6,12 é o 7,1.
- **Principais**: Jerônimo, Alcuíno, Ruperto e Honório (texto limpo, corte exato, os 12); Hugo de São Vítor (1–4); Boaventura (OCR bom);
  Lápide (OCR, o mais completo); Olimpiodoro (texto digital, os 12); Gregório de Agrigento (os 12, OCR); Nissa (1,1–3,13) e
  Dídimo (5,8–8,8; 11–12), edições modernas: citação curta.
- **Sobre o livro**: Gregório Magno, *Dialogi* IV, 4 (Salomão fala na voz dos insensatos e responde: 3,18-20 × 12,13); Agostinho, *De civitate
  Dei* XX, 3 (1,2; 2,13-14; 8,14; 12,13-14) e XVII, 20 (7,2-4; 10,16-17); Francisco, audiência de 25/5/2022 (Ecl 1).
- **Só pista** (não vão ao site): Evágrio, Dionísio bar Salibi. **Pseudo-Crisóstomo não é de Crisóstomo**: não apresentar como dele.
- **Textos por capítulo**: 1: 50 2: 37 3: 41 4: 36 5: 34 6: 27 7: 39 8: 29 9: 37 10: 36 11: 35 12: 38. Mais fracos: 6, 8, 5.
- **Conferido por script** (capítulo dominante de cada arquivo corrido): todos certos, menos onde a medida não serve (OCR ruim da Glosa 6–8 e de
  Dionísio 4, 8 e 12; Bossuet 1, com o prefácio; Taumaturgo, que é paráfrase; Lápide 6, que traz de propósito o começo do cap. VII).
- **Não feito**: audiências de João Paulo II e Bento XVI em geral; Santo Afonso além de 3 obras; Teresinha (Ms A 32v é pista **de memória**, a
  conferir); Caetano (OCR ilegível); catena de Procópio depois de 4,6; Dídimo 1–4 e 9–10; Glossa da PL 113 (Corpus Corporum fora do ar).


## Relatório lat (Eclesiastes), 2026-12-27

Arquivos em `pesquisa/eclesiastes/<ccc>/base/`; scripts `ec-lat-{pl,lapide,vol,vol2,glosa,comum}.py`.

### Textos cortados (12 capítulos, salvo nota)
| Obra | Fonte | Qualidade do corte |
|---|---|---|
| Jerônimo, Commentarius | PL 23, texto limpo | exato |
| Alcuíno, Commentaria | PL 100, texto limpo | exato |
| Ruperto de Deutz | PL 168, texto limpo | exato (prólogo de cada livro vai com o capítulo seguinte) |
| Honório, Quaestiones | PL 172, texto limpo | exato |
| Hugo de São Vítor, Homiliae (caps. 1–4; o 4 é só o começo) | PL 175 | exato |
| Lápide | t. IV, 1855, OCR | cabeçalhos CAPUT; colunas misturadas |
| Boaventura | Quaracchi VI, OCR | bom; caps. 5, 6, 9, 10 cortados no parágrafo do v. 1 (título perdido) |
| Hugo de São Caro | 1754, OCR | aproximado (até uma coluna) |
| Dionísio Cartuxo | 1555, OCR ruim | aproximado; caps. 2 e 3 mais incertos |
| Glosa + Lira | 1603, OCR ruim | aproximado (até uma página) |
| Bossuet | 1693/1732, OCR | aproximado (até uma página) |
| Salônio | PL 53, OCR | caps. 10–12 com colunas intercaladas e sobrepostos; texto quase igual ao de Honório |

- 6,12 (Vulgata 7,1) está no cap. 6 em Jerônimo, Alcuíno, Ruperto, Honório, Hugo SC, Boaventura e, repetido, em Lápide. Em Dionísio, Glosa e Bossuet ficou no cap. 7.
- Nos OCR, o começo e o fim foram conferidos por amostra de linhas, não lidos por inteiro.

### Pistas
- Caetano, In Ecclesiasten (Opera, 1639): comenta os 12 caps.; OCR ilegível, não cortado (`_pistas-lat-caetano.md`).

### Ausentes
- Hugo de São Vítor: nada sobre os caps. 5–12 (`_ausentes-lat-hugo-sv.md`).

### Contagem por capítulo (grupo lat)
| Cap. | Arquivos | KB |
|---|---|---|
| 1 | 12 | 1032 |
| 2 | 12 | 667 |
| 3 | 12 | 651 |
| 4 | 12 | 403 |
| 5 | 11 | 354 |
| 6 | 11 | 224 |
| 7 | 11 | 630 |
| 8 | 11 | 343 |
| 9 | 11 | 407 |
| 10 | 11 | 435 |
| 11 | 11 | 277 |
| 12 | 11 | 467 |

## Relatório gregos/orientais, Eclesiastes (grupos `gregos` e `ori`, 2026-12-27)

Numeração: a nossa (hebraico = Nova Vulgata). Cortes em `pesquisa/eclesiastes/<ccc>/base/`. Começo e fim de cada capítulo foram lidos na saída dos scripts (início e fim do trecho); o miolo não foi relido. `aud.py` (capítulo dominante): todos os arquivos gregos no capítulo certo; Taumaturgo (paráfrase, 0%) e o siríaco não são medidos, e os limites do Taumaturgo foram conferidos pelo conteúdo.

### Textos cortados

| Obra | Arquivo | Caps | Corte e ressalvas |
|---|---|---|---|
| Olimpiodoro, Comentário (PG 93, 477–628; khazarzar) | `olimpiodoro-comm-eccl` | 1–12 | marcas «ΚΕΦΑΛ.»; 6,11–12 no cap. 6; a ΚΕΦ. 12 da edição começa em 11,10 |
| Gregório de Agrigento, Explicação em 10 livros (PG 98, 741–1181; OCR archive.org) | `gregorio-agrigento-comm-eccl` | 1–12 | lemas + 5 começos postos à mão; **OCR**: grego legível com erros; latim e notas tirados por filtro (perderam-se linhas gregas curtas, sobra lixo e linhas de nota); conferir na imagem antes de citar |
| Gregório de Nissa, 8 homilias (GNO V; PG 44) | `nissa-hom-eccl` | 1–3 (até 3,13) | lemas; edição moderna |
| Dídimo, Tura (PTA) | `didimo-comm-eccl` | 5–8, 11, 12 | o PDF só traz as págs. 145–239 (5,8–8,8) e 316–362 (11–12); edição moderna |
| Gregório Taumaturgo, Paráfrase (PG 10) | `taumaturgo-metaphrasis` | 1–12 | marcas «ΚΕΦΑΛ.»; 6,12 no cap. 6 |
| Pseudo-Crisóstomo, Comentário | `pseudo-crisostomo-comm-eccl` | 1–12 | **não é de Crisóstomo** (a conferir); lacunas: quase todo o cap. 2, 5,16–6,2, começo do 8, 10,1–3; edição moderna; o corte dos caps. 5 e 6 foi corrigido na conferência (o 6 começa em 6,3) |
| Procópio de Gaza, Catena | `procopio-catena-eccl` | 1–4 (até 4,6) | números «cap.v.»; o texto digital acaba em 4,6; extratos com o autor entre chaves |
| Dionísio de Alexandria, fragmentos (PG 10, 1577–1588; OCR) | `dionisio-alex-comm-eccl` | 1–3 | marcas «ΚΕΦ.»; autoria a conferir (coincidem com a catena) |
| Evágrio, Escólios (SC 397) | `evagrio-scholia-eccl` | 1–9, 11 | **só pista** |
| Passagens nos gregos (varredura de 540 obras da PG no cache) | `<autor>-passagens` (86 arquivos, 19 autores) | 1–12 | ≥3 4-gramas da LXX ou «vaidade das vaidades»; aproximado, com paralelos e falsos positivos possíveis; autor de uma obra (`a-conferir`) e colunas a conferir; `evagrio-passagens` só pista |
| Dionísio bar Salibi, Comentário (siríaco, syriaccorpus 240) | `001/…/dionisio-bar-salibi-comm-eccl` | livro inteiro no cap. 1 | **só pista**; o TEI não divide por capítulo |

### Pistas, ausentes e o que falhou
- Ausentes: Nissa (caps. 4–12), Dionísio de Alexandria (4–12), Evágrio (10 e 12), Efrém (não conferido nas edições impressas).
- Pistas: Orígenes (só na catena), Hipólito (não conferido nas GCS), catena de Procópio 5–12 e outras catenas (edições modernas, não baixadas), Dídimo 1–4 e 9–10, Isho`dad e bar Koni, menções siríacas (Moisés bar Kepha, Eusébio siríaco, Narsai).
- Downloads: nenhum falhou. Incompletos: a catena de Procópio (até 4,6; a edição de Leanza não foi obtida) e o Dídimo (só parte das páginas).
- A varredura de passagens usou só os `*.pdf.txt` dos caches (não os corpora `.txt` de outras pastas).
- Não conferido: colunas da PG (são as das obras, não de cada capítulo), atribuições do pseudo-Crisóstomo e das edições citadas (CCSG 4, PTA).

### Contagem por capítulo (comentários/paráfrases + arquivos de passagens)
1: 9 + 12; 2: 8 + 4; 3: 8 + 7; 4: 6 + 6; 5: 6 + 7; 6: 6 + 2; 7: 6 + 9; 8: 6 + 3; 9: 5 + 9; 10: 4 + 10; 11: 6 + 6; 12: 5 + 11

Scripts: `pesquisa/ferramentas/base/ec-gregos-{comum,olimpiodoro,agrigento,nissa,didimo,taumaturgo,crisostomo,procopio,dionisio,evagrio,citacoes,extras}.py` e `ec-ori-siriaco.py`. Progresso: `progresso-{gregos,ori}.md`; `achados-{gregos,ori}.json`.

## Relatório do grupo `mod` (Eclesiastes), 2026-12-27

Scripts `pesquisa/ferramentas/base/ec-mod-*.py`; saídas em `pesquisa/eclesiastes/<ccc>/base/`; detalhes em `progresso-mod.md` e `achados-mod.json`.
Nada traduzido nem escolhido; sem commit nem `base-indice.py`.

### Textos cortados (arquivos em `base/`)
| script | arquivo | caps | conteúdo |
|---|---|---|---|
| ec-mod-latinos | `gregorio-magno-dialogi-iv-4.md` | 1, 3, 5, 7, 9, 11, 12 | capítulo inteiro (PL 77, com o grego ao lado) |
| ec-mod-latinos | `agostinho-civ-xx-3.md` | 1, 2, 8, 12 | capítulo inteiro |
| ec-mod-latinos | `agostinho-civ-xvii-20.md` | 7, 8, 10 | capítulo inteiro (livros de Salomão) |
| ec-mod-latinos | `{agostinho,ambrosio,jeronimo,gregorio-magno,bernardo,padres,medievais,poetas}-passagens-sobre-eclesiastes.md` | ver abaixo | parágrafos; 1237 arquivos do cache numa só varredura |
| ec-mod-santos | `imitacao-…` (I, 1 inteiro) | 1 | |
| ec-mod-santos | `sales-…` (Annecy, 26 tomos) | 1, 2, 3, 4, 6, 9, 10, 11 | 29 janelas |
| ec-mod-santos | `bossuet-…` (Lebarq, 7 tomos) | 1, 2, 3, 5, 7, 9, 10, 12 | 20 janelas; Bossuet não é santo |
| ec-mod-santos | `joao-da-cruz-…` | 1, 2, 4, 9 | 5 |
| ec-mod-santos | `afonso-…` (Apparecchio, Preghiera, Uniformità) | 1, 4, 6, 11 | 4 |
| ec-mod-papas | `papas-sobre-eclesiastes.md` | 1, 2, 3, 4, 7, 11, 12 | citação curta: audiências de 2022 e documentos em cache |
| ec-mod-igreja | `liturgia.md` | 1–3, 5–9, 11, 12 | Lecionário 1981 e Ofício das Leituras |
| ec-mod-igreja | `escriva-pontos-que-citam-eclesiastes.md` | 1–4, 7 | pontos inteiros (índice do escriva.org) |

### Pistas
- `_pistas-mod-tomas.md`: 322 citações de Santo Tomás («Eccle. N, v») por versículo, todos os caps (350 páginas do Corpus Thomisticum).
- `_pistas-mod-latinos.md`: o que passou do limite por capítulo (até 12 por grupo) e autores fora da comunhão.
- `_pistas-mod-catecismo.md`: só Ecl 3 e 12. `_pistas-mod-santos.md`: excedentes e Teresinha, Ms A 32v (de memória, conferir).

### O que é aproximado / não conferido
- Cortes latinos: citação «Eccle./Eccl.» conferida por palavras em comum, frase célebre ou 6+ palavras da Vulgata. O versículo é o provável (conferir). Os marcados «SÓ pela abreviatura» não conferiram pelo texto.
- Descartados: 130 citações com capítulo > 12 e 89 «Eccl.» sem texto do Eclesiastes (Eclesiástico).
- Autoria: obras espúrias ou incertas aparecem com o nome da PL (`medievais` reúne «Auctor incertus»).
- Cassiano, Isidoro, Beda etc. estão em `padres`; obras fora do cache do Corpus Corporum (fora do ar) não entraram.
- Santos: OCR não corrigido; janelas, não sermões inteiros. Santa Teresa (Vida, Caminho, Moradas, Fundações): nada achado pela busca. Santo Afonso: só 3 obras.
- Papas: audiências de João Paulo II e Bento XVI não varridas em geral; documentos só os em cache.
- Liturgia: tabelas de Felix Just; a indicação do 18º domingo C está marcada «conferir»; Missal antigo não visto.
- Poetas rendem pouco (caps. 3 e 10).

### Falhas
- Nenhum download necessário falhou. Ausentes em `_ausentes-mod-*.md`.

### Contagem (por capítulo, no alto do mapa)
Trechos latinos: medievais 261, padres 145, Gregório 89, Jerônimo 88, Bernardo 64, Ambrósio 62, Agostinho 54, poetas 4.
