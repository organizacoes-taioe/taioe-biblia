# Lucas: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Lucas (24 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-lucas`), com os relatórios dos três
grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/lucas/relatorios/`).

- **Onde estão os textos**: `lucas/<ccc>/base/<autor>-<obra>.md`; índice `lucas/<ccc>/BASE.md`. 1134 textos ao todo, 310 orientais (por capítulo: 64, 67, 51, 42, 38, 46, 49, 42, 48, 57, 49, 53, 42, 43, 44, 54, 45, 49, 45, 42, 40, 39, 40, 45).
- **Scripts**: `pesquisa/ferramentas/base/lc-{lat,gregos,ori,mod}-*.py`; módulo `_lucas_comum.py` (NV, Vulgata, e o grego do NT em `lxx()`/`pontuar()`).
- **Numeração**: a mesma na NV, na Vulgata e no grego (Lc 17,36 e 23,17 faltam no texto crítico).
- **Comentários corridos**: latinos, nos 24 capítulos, Ambrósio, Beda, a Glosa ordinária, a **Catena aurea** de Tomás, Boaventura, Alberto Magno, Glosa com Lira, Hugo de São Caro,
  Dionísio, Maldonado, Stella, Lápide e Knabenbauer; Toledo (1–12); Bruno de Segni (21); Haimo, homilias (20); Agostinho, *Quaestiones evangeliorum* II (18). Gregos: Orígenes, as 39 homilias
  (em latim; quase todas sobre Lc 1–4) e fragmentos; Cirilo de Alexandria, os fragmentos gregos (1–24); Teofilato (grego); Eutímio (só latim); Eusébio; as homilias gregas por perícope
  (muitas atribuídas a Crisóstomo são duvidosas: está no cabeçalho).
- **Inteiros, por perícope**: Agostinho, sermões 98–116 e 190; Leão, Gregório Magno, Crisólogo, Máximo, Beda, Aelredo, Bernardo; Bossuet, *Élévations* (Lc 1–3); Lourenço de Bríndisi, *Mariale* (Lc 1–2).
- **Não conferido**: miolo não lido, OCR sem correção; **Maldonado fraco: Lc 4–6, 7–8 e 20–21 em blocos juntos**; a PG 123 de Teofilato tem páginas repetidas (conferir Lc 14–15);
  nas passagens, muitas só citam; números dos sermões de Máximo e de Beda são a ordem no arquivo; colunas da PL e números do Catecismo nas pistas de memória.
  Sem texto: Antônio de Pádua, Pedro Damião, Guerrico, Tito de Bostra, Romano, Sofrônio, Germano, André de Creta; Cirilo em siríaco (a versão inglesa de Payne Smith foi baixada, não cortada);
  Basílio «Destruam horrea» não achado.

---

## Relatório do grupo lat (latinos)

### Grupo lat, Lucas: relatório (2026-12-28)

18 obras cortadas, 400 arquivos `pesquisa/lucas/<ccc>/base/*.md`. Auditoria: `auditoria-lat.md`.

#### Textos cortados
| Obra | Caps | Script (`pesquisa/ferramentas/base/`) |
|---|---|---|
| Santo Tomás de Aquino (1225–1274), Catena aurea in Lucam | 24 | `lc-lat-tomas.py` |
| Santo Ambrósio (c. 339–397), Expositio Evangelii secundum Lucam, libri X | 24 | `lc-lat-curtos.py` |
| São Beda (c. 672–735), In Lucae Evangelium expositio, libri VI | 24 | `lc-lat-curtos.py` |
| Santo Agostinho (354–430), Quaestiones evangeliorum, liber II (sobre Lucas) | 18 | `lc-lat-curtos.py` |
| São Bruno de Segni (c. 1045–1123), Commentaria in Lucam | 21 | `lc-lat-curtos.py` |
| Haimo (de Halberstadt na PL; atribuído a Haimo de Auxerre, séc. IX), Homiliae de tempore | 20 | `lc-lat-curtos.py` |
| Pedro Comestor († c. 1178), Historia scholastica, Historia evangelica | 17 | `lc-lat-curtos.py` |
| Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão), Glossa ordinaria, Evangelium secundum Lucam | 24 | `lc-lat-curtos.py` |
| São Boaventura (c. 1217–1274), Commentarius in Evangelium S. Lucae | 24 | `lc-lat-ocr.py` |
| Santo Alberto Magno (c. 1200–1280), Enarrationes in Evangelium Lucae | 24 | `lc-lat-ocr.py` |
| Glosa ordinaria com Nicolau de Lira († 1349), Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Lucam | 24 | `lc-lat-ocr.py` |
| Hugo de São Caro (c. 1200–1263), Postilla super Lucam | 24 | `lc-lat-ocr.py` |
| Dionísio Cartuxo (1402–1471), Enarratio in Evangelium secundum Lucam | 24 | `lc-lat-ocr.py` |
| Cornélio a Lápide (1567–1637), Commentaria in Lucam | 24 | `lc-lat-ocr.py` |
| Joseph Knabenbauer SJ (1839–1911), Commentarius in Evangelium secundum Lucam | 24 | `lc-lat-ocr.py` |
| Francisco de Toledo SJ (1532–1596), Commentarii in prima XII capita Evangelii secundum Lucam | 12 | `lc-lat-ocr.py` |
| João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Lucam | 24 | `lc-lat-ocr.py` |
| Frei Diego de Estella OFM (1524–1578), In sacrosanctum Iesu Christi Evangelium secundum Lucam enarrationes | 24 | `lc-lat-ocr.py` |

#### Arquivos por capítulo
1: 18, 2: 17, 3: 18, 4: 16, 5: 18, 6: 18, 7: 18, 8: 17, 9: 17, 10: 18, 11: 18, 12: 17, 13: 16, 14: 16, 15: 16, 16: 16, 17: 17, 18: 16, 19: 16, 20: 15, 21: 15, 22: 16, 23: 14, 24: 17

#### O que é aproximado
- OCR sem correção: Glosa (PL 114 e com Lira), Boaventura, Alberto, Hugo, Dionísio, Lápide, Knabenbauer, Stella, Toledo, Maldonado. Fronteiras com folga, não lidas.
- Ambrósio, Bruno: sem divisão por capítulo; fronteiras por citações. Beda: cap. 5 por citações.
- Maldonado: brevíssimo em Lucas (remete a Mateus). **Juntos no mesmo bloco: Lc 4–6, 7–8 e 20–21**. A medida por citações não serve (OCR fraco); títulos correntes conferidos por nomes nos caps. 2, 10, 16 e 18.
- Toledo: só Lc 1–12; o cap. 1 tem 1,2 MB.
- Haimo: homilias escolhidas pela abertura do Evangelho; perícope igual em Mateus pode ter ficado de fora.
- Comestor: harmonia; só os capítulos em que Lucas predomina.
- Lápide: comentário curto nos caps. 4–9 e 20–23 (remete a Mateus); os blocos pequenos não foram lidos.

#### Problemas registrados pelos scripts
- São Bruno de Segni (c. 1045–1123), Commentaria in Lucam: sem corte: caps [8, 20, 23]
- Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão), Glossa ordinaria, Evangelium secundum Lucam: cap 20: dominante medido 18 (7 × 5)
- Francisco de Toledo SJ (1532–1596), Commentarii in prima XII capita Evangelii secundum Lucam: cap 3: dominante medido 4 (45 × 43)
- João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Lucam: cap 1: dominante medido 2 (10 × 3); cap 3: sem medida (0 trigramas; dominante 4 com 8); cap 4: dominante medido 5 (28 × 9); cap 6: dominante medido 5 (28 × 14); cap 7: sem medida (1 trigramas; dominante 9 com 27); cap 8: dominante medido 9 (27 × 11); cap 9: sem medida (0 trigramas; dominante 6 com 1); cap 10: dominante medido 11 (10 × 5); cap 11: sem medida (0 trigramas; dominante 12 com 12); cap 12: dominante medido 11 (8 × 6); cap 13: sem medida (2 trigramas; dominante 14 com 8); cap 15: dominante medido 16 (15 × 9); cap 17: sem medida (0 trigramas; dominante 18 com 7); cap 19: sem medida (0 trigramas; dominante 22 com 10); cap 20: sem medida (0 trigramas; dominante 22 com 11); cap 21: sem medida (0 trigramas; dominante 22 com 11); cap 22: sem medida (0 trigramas; dominante None com 0)
- Frei Diego de Estella OFM (1524–1578), In sacrosanctum Iesu Christi Evangelium secundum Lucam enarrationes: cap 3: dominante medido 10 (9 × 7)

#### Não feito
- Remígio (homilias à parte): não procurado além do Haimo.
- Tomás não tem lectura sobre Lucas: só a Catena.
- Comestor acima do teto: pistas em `_pistas-lat.md`.

#### Downloads
Em `pesquisa/cache/lucas/`: `*_djvu.txt` (archive.org), `tomas_clc*.html`. Não usado: `stella_1655_djvu.txt` (só a 1.ª parte).

#### Marcos
| Volume (em `pesquisa/cache/`) | Onde |
|---|---|
| `joao/maldonado_1617_djvu.txt` | l. 55440–69040 (aprox.) |
| `mateus/maldonado_1611_djvu.txt` | l. 81500 em diante |
| `mateus/glossa_1603_05_djvu.txt` | l. 68681–95890 |
| `mateus/hugo_t6_djvu.txt` | l. 40811–58360 |
| `mateus/dionisio_opera11_djvu.txt` | l. 36669–40285 |
| `mateus/alberto21_djvu.txt` | l. 38721 em diante |
| `mateus/lapide_commentariainscr15lapi_djvu.txt` | l. 106348 em diante |
| `mateus/pl114` = `jeremias/pl114_djvu.txt` | l. 14536–19983 |
| Catena (corpusthomisticum) | `cmc00a.html`… |
| Knabenbauer | archive.org `commentariusinq01knabgoog` (não baixado) |
| Beda | `cc_8471` |

#### Atos
Nenhum dos volumes usados traz Atos em seguida (busca por títulos sem resultado em Glosa t. V, Hugo t. VI, Dionísio t. 12, Lápide t. XVI, Maldonado). Estão em outros tomos (de memória: conferir). No cache há Beda, *Quaestiones in Acta* (`cc_8473`).


---

## Relatório do grupo gregos (gregos e orientais)

### Pré-pesquisa de Lucas: grupo gregos e orientais (2026-12-28)

Scripts: `pesquisa/ferramentas/base/lc-gregos-*.py` e `lc-ori-*.py`. Saída em `pesquisa/lucas/<ccc>/base/`. Sem commit.
Cerca de 310 arquivos (6 MB), nos 24 capítulos.

#### Textos cortados
| Obra | Caps | Observação |
|---|---|---|
| Orígenes, 39 homilias (latim de Jerônimo, CC 7192) | 1–4, 10, 12, 17, 19, 20 | 39/39, pelo título de cada uma |
| Orígenes, fragmentos gregos das homilias | 1–4, 10, 12, 19, 20 | numeração homilia.fragmento |
| Orígenes (atrib.), Scholia (PG 17) | 1–4, 7–15, 17–20 | pelos ΚΕΦ. |
| Cirilo, fragmentos gregos (PG 72, khazarzar) | 1–24 | pelos 24 ΚΕΦ.; catenas misturam autores |
| Cirilo, outra edição dos fragmentos; Apresentação; Transfiguração | 9, 10, 24; 2; 9 | |
| Teofilato (PG 123, OCR, só o grego) | 1–24 | pelos lemas; miolo medido; tiradas páginas digitalizadas duas vezes (caps. 10–15): conferir 14–15 |
| Eutímio (Matthaei t. 2), **só o latim de Henten** | 1–24 | corte pelos títulos correntes; sem medida |
| Eusébio, fragmentos (PG 24) | vários | pelos lemas |
| Homilias por perícope (Crisóstomo, pseudo-Crisóstomo, Anfilóquio, Hesíquio, Nissa, Astério, Severiano, Damasceno, Cirilo de Jerusalém atrib.) | 1, 2, 7, 10, 12, 15, 16, 18, 19, 23 | capítulo pelo título |
| Efrém, Diatessaron (latim de Mösinger) | 16 caps | **amostra** por script |
| Efrém, 28 hinos da Natividade (siríaco) | 2 | inteiros |
| Tiago de Sarug, 4 memrás (siríaco) | 15, 16, 18, 19 | |
| Afraates, passagens | vários | por frases da Peshitta; não conferido um a um |
| Passagens dos Padres gregos (10 autores) | 1–24 | teto de 8; acima de Mt, Mc e Jo; muitas só citam |

A autenticidade das homilias «de Crisóstomo» (salvo De Lazaro e De cruce et latrone I) é duvidosa ou espúria; está no cabeçalho.
«In Martham, Mariam et Lazarum» (cap. 10): conferir se não é sobre Jo 11.

#### Pistas, ausentes, o que falhou
- Tito de Bostra (TU 21,1; archive.org `bub_gb_SvEXAAAAYAAJ`): OCR grego do Google, não cortado.
- Basílio, «Destruam horrea mea» (Lc 12): não achado no khazarzar.
- Cirilo, homilias em siríaco: não estão no corpus. A versão de Payne Smith foi baixada (`cache/lucas/payne1.txt`, `payne2.txt`), não cortada.
- Romano, Sofrônio, Germano, André de Creta, Narek: não achados.
- Sarug sobre a Anunciação, a Visitação e o bom ladrão: não há no corpus siríaco.
- Catena de Cramer e Eutímio em grego: OCR ilegível.
- Sinopses: não cortadas. Narsai: só pista.
- Lázaro de Betânia (Jo 11): ficou para João.

#### Arquivos por capítulo (só os deste grupo)
1:22 2:25 3:16 4:11 5:6 6:9 7:12 8:9 9:14 10:19 11:12 12:15 13:9 14:8 15:11 16:16 17:10 18:15 19:14 20:17 21:9 22:9 23:12 24:10

#### Fontes baixadas (em `pesquisa/cache/lucas/`)
`kh/` (khazarzar), `payne1.txt`, `payne2.txt`. Reaproveitados: `../joao/pg123.txt`, `../mateus/commentariusinqu02euth.txt`, `../mateus/efrem-moesinger.txt`.


---

## Relatório do grupo mod (sermões e passagens latinas, modernos, Magistério e liturgia)

### Lucas, pré-pesquisa: grupo mod (2026-12-28)

424 arquivos de texto nos 24 capítulos (≈5,8 MB), mais 126 arquivos `_pistas-mod-*.md` (≈3.300 linhas).

#### Cortado (scripts `pesquisa/ferramentas/base/lc-mod-*.py`)
- `sermoes`: Agostinho 98–116 (19, 11 caps) e o 190 do Natal; Leão 21–30 (cap. 2); Gregório (17, 14); Crisólogo (52, 10); Máximo (17, 8); Beda (70, 23); Aelredo (5, 3); Bernardo, séries inteiras (*Super Missus est*, Anunciação, Batista, Purificação, Natal, Assunção; caps. 1, 2, 10).
- `inteiros`: Bossuet, *Élévations* (caps. 1–3); Bríndisi, *Mariale* (caps. 1–2).
- `latinos`: passagens dos Padres, teto 8.
- `tomas`: Suma III q. 30 (cap. 1); trechos e pistas por versículo.
- `santos`: Sales, Bossuet, Belarmino, Newman, Granada, João da Cruz, Montfort, Vianney, Afonso (OCR), Teresinha (1).
- `igreja`: Papas (*Redemptoris Mater*, *Dives in misericordia*, *Marialis cultus*, *Misericordiae vultus*, *Lumen gentium*), Catecismo, liturgia, Escrivá; pista de *Dives* sobre Lc 15.

#### Arquivos por capítulo
1: 24 · 2: 25 · 3: 17 · 4: 15 · 5: 14 · 6: 19 · 7: 19 · 8: 16 · 9: 17 · 10: 20 · 11: 19 · 12: 21 · 13: 17 · 14: 19 · 15: 17 · 16: 22 · 17: 18 · 18: 18 · 19: 15 · 20: 10 · 21: 16 · 22: 14 · 23: 14 · 24: 18

#### Falhou ou ficou de fora
- Antônio de Pádua, Boaventura (sermões), Pedro Damião, Guerrico: sem os sermões no cache.
- Agostinho 95–97: são sobre Marcos; a série de Lucas é 98–116.
- Teresinha sobre o filho pródigo: só 1 trecho achado pela sigla. Teresa: nada.
- Santo Afonso, *Glórias de Maria*: só 2 capítulos com trecho; concordância do IntraText não tentada.
- Bossuet, semanas XVII e XIX (Mt 2): só pista.
- Bríndisi: só Missus est, Saudação, Magnificat, Visitação e Purificação.
- Papas: não é varredura do magistério.

#### Aproximado ou não conferido
- Corte e escolha por máquina; miolo não lido; OCR sem correção; passagens podem só citar.
- Sermões: perícope pelo título ou lema; medida pela Vulgata certa na grande maioria (fracos: Crisólogo 103, 141, 148, 167; Máximo 99, 116; Agostinho 102).
- Bossuet e Bríndisi: limites pelos títulos do OCR.
- Máximo e Beda: número = ordem no arquivo, não o da PL; há peças espúrias.
- Volumes e colunas da PL, números do Catecismo nas pistas e festas na liturgia: de memória, a conferir.
- Links do Corpus Corporum não abertos (fora do ar).

#### Nomes
Conferido: nenhum nome de arquivo, título ou cabeçalho com «Mateus» ou «João» por engano.

#### Correção posterior
Os nomes «São João da Cruz» e «São João Maria Vianney» tinham saído como «São Lucas …» (troca automática). Corrigido em `lc-mod-santos.py` e regravado (22 arquivos); conferido: nenhum restante.

