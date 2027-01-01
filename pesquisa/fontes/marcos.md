# Marcos: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Marcos (16 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-marcos`), com os relatórios dos três
grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/marcos/relatorios/`).

- **Onde estão os textos**: `marcos/<ccc>/base/<autor>-<obra>.md`; índice `marcos/<ccc>/BASE.md`. 509 textos ao todo, 117 orientais (por capítulo: 29, 31, 31, 29, 25, 29, 36, 37, 34, 38, 30, 35, 28, 32, 29, 36).
- **Scripts**: `pesquisa/ferramentas/base/mc-{lat,gregos,ori,mod}-*.py`; módulo `_marcos_comum.py` (NV, Vulgata, e o grego do NT em `lxx()`/`pontuar()`).
- **Marcos é o Evangelho menos comentado**: quase tudo o que os Padres dizem das suas perícopes está nas bases de Mateus e de Lucas (os `_pistas-*` apontam o paralelo). Ao preparar um
  capítulo de Marcos, **ler também a base do capítulo paralelo de Mateus** e usar de lá o que valer para o texto de Marcos.
- **Comentários corridos**: latinos, nos 16 capítulos, Beda, o pseudo-Jerônimo, a Glosa ordinária, a **Catena aurea** de Tomás, Alberto Magno, Glosa com Lira, Hugo de São Caro, Dionísio,
  Maldonado, Lápide e Knabenbauer; a *Expositio quatuor evangeliorum* (12); Bruno de Segni (7). Gregos: Teofilato (grego), Eutímio (só latim) e Vítor de Antioquia (na versão latina de Poussines)
  nos 16; Clemente, *Quis dives salvetur* (inteiro, no cap. 10); Eusébio, *Ad Marinum* (no 16).
- **Inteiros, por perícope**: Agostinho, sermões 95–97; Gregório Magno, homilias 21 e 29; Crisólogo, Beda, Máximo, Bernardo.
- **Não conferido**: miolo não lido, OCR sem correção; na Glosa (PL 114) muitos arquivos medem mais Mateus ou Lucas (lemas comuns); Maldonado 5 mede o 6; santos, Papas, Catecismo e Escrivá
  entraram pela sigla, sem medida contra os paralelos; Trento e Vaticano I de memória. Jerônimo, *Tractatus in Marci evangelium*: fora do cache, só pista.
- **Jerônimo, *Tractatus in Marci evangelium*: achado em 01/01/2027** (Morin, *Anecdota Maredsolana* III, 2, OCR): `pesquisa/cache/marcos-1-5/antigos-a/anecdotamaredsol03unse.txt`; a homilia sobre Mc 5,30-43 começa perto da linha 31200, e há outras sobre Mc 8, 9 e 11.

---

## Relatório do grupo lat (latinos)

### Grupo lat, Marcos: relatório (2026-12-28)

14 obras cortadas, 199 arquivos `pesquisa/marcos/<ccc>/base/*.md`. Auditoria: `auditoria-lat.md`.

#### Textos cortados
| Obra | Caps | Script (`pesquisa/ferramentas/base/`) |
|---|---|---|
| Santo Tomás de Aquino (1225–1274), Catena aurea in Marcum | 16 | `mc-lat-tomas.py` |
| São Beda (c. 672–735), In Marci Evangelium expositio, libri IV | 16 | `mc-lat-curtos.py` |
| Pseudo-Jerônimo (irlandês, séc. VII), Commentarius in Evangelium secundum Marcum | 16 | `mc-lat-curtos.py` |
| Pseudo-Jerônimo (séc. VII–VIII), Expositio quatuor Evangeliorum: in Marcum | 12 | `mc-lat-curtos.py` |
| São Bruno de Segni (c. 1045–1123), Commentaria in Marcum | 7 | `mc-lat-curtos.py` |
| Pedro Comestor († c. 1178), Historia scholastica, Historia evangelica | 4 | `mc-lat-curtos.py` |
| Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão), Glossa ordinaria, Evangelium secundum Marcum | 16 | `mc-lat-curtos.py` |
| Santo Alberto Magno (c. 1200–1280), Enarrationes in Evangelium Marci | 16 | `mc-lat-ocr.py` |
| Glosa ordinaria com Nicolau de Lira († 1349), Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Marcum | 16 | `mc-lat-ocr.py` |
| Hugo de São Caro (c. 1200–1263), Postilla super Marcum | 16 | `mc-lat-ocr.py` |
| Dionísio Cartuxo (1402–1471), Enarratio in Evangelium secundum Marcum | 16 | `mc-lat-ocr.py` |
| João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Marcum | 16 | `mc-lat-ocr.py` |
| Cornélio a Lápide (1567–1637), Commentaria in Marcum | 16 | `mc-lat-ocr.py` |
| Joseph Knabenbauer SJ (1839–1911), Commentarius in Evangelium secundum Marcum | 16 | `mc-lat-ocr.py` |

#### Arquivos por capítulo
1: 13, 2: 11, 3: 14, 4: 13, 5: 11, 6: 11, 7: 14, 8: 14, 9: 13, 10: 12, 11: 12, 12: 12, 13: 13, 14: 11, 15: 12, 16: 13

#### O que é aproximado
- OCR sem correção: Glosa (PL 114 e com Lira), Alberto, Hugo, Dionísio, Maldonado, Lápide, Knabenbauer. Fronteiras com folga, não lidas.
- Dionísio, Lápide, Maldonado: comentários brevíssimos; blocos pequenos, a folga pesa mais.
- Maldonado cap. 5: a medida aponta o 6.
- Expositio quatuor evangeliorum e Bruno: sem divisão por capítulo; fronteiras por citações. A Expositio não tem medida nos caps. 3, 11 e 12.
- Glosa PL 114: o texto citado bate mais com Mateus e Lucas (lemas comuns); o corte é o da seção de Marcos.

#### Problemas registrados pelos scripts
- João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Marcum: cap 5: dominante medido 6 (28 × 24)

#### Pistas e não feito
- Jerônimo, *Tractatus in Marci evangelium*: não está no cache (Corpus Corporum fora do ar); pista nos 16 capítulos.
- Comestor: só 4 capítulos com trechos em que Marcos predomina.
- Alberto: o fim do cap. 16 vai até a l. 88000 do t. 21 e pode levar índices.

#### Downloads
Em `pesquisa/cache/marcos/`: `knab_mc_djvu.txt`, `tomas_cmc*.html`. O resto vem dos caches de Mateus e Jeremias. A PL 30 não baixou (pseudo-Jerônimo veio do cache do Corpus Corporum).


---

## Relatório do grupo gregos (gregos e orientais)

### Pré-pesquisa de Marcos: grupo gregos e orientais (2026-12-28)

Scripts: `pesquisa/ferramentas/base/mc-gregos-*.py` e `mc-ori-*.py`. Saída em `pesquisa/marcos/<ccc>/base/`. Sem commit.
117 arquivos, 1,2 MB, nos 16 capítulos.

#### Textos cortados
| Obra | Caps | Observação |
|---|---|---|
| Teofilato (PG 123, OCR, só o grego) | 1–16 | pelos lemas; miolo medido em todos |
| Eutímio (Matthaei t. 2), **só o latim de Henten** | 1–16 | bordas **aproximadas** (há sobra dos capítulos vizinhos); sem medida |
| Vítor de Antioquia, catena (**latim de Poussines**, 1673) | 1–16 | pelos títulos correntes, vários lidos à mão; bordas aproximadas; sem medida |
| Clemente, Quis dives salvetur | 10 | inteiro |
| Eusébio, Ad Marinum e os dois suplementos | 16 | inteiros |
| Efrém, Diatessaron (latim) | 4, 12, 15 | só onde a frase de Marcos vence Mateus e Lucas |
| Afraates (siríaco) | 7, 9, 10, 14 | frases só de Marcos; não conferido |
| Passagens: Atanásio, Basílio, Cirilo de Jerusalém, Clemente, Damasceno, Epifânio, Ireneu, Justino, Máximo, Nisseno, Orígenes | vários | teto de 8; acima de Mt, Lc e Jo; muitas só citam |

#### Pistas, ausentes, o que falhou
- Vítor em grego (Cramer t. I) e Eutímio em grego (PG 129): OCR ilegível.
- Crisóstomo e pseudo-Crisóstomo: não achada homilia de perícope própria de Marcos no khazarzar.
- Tiago de Sarug: sem memrá própria de Marcos no corpus siríaco. Narek: sem texto no cache.
- Sinopses: não cortadas.

#### Arquivos por capítulo (só os deste grupo)
1:5 2:9 3:6 4:6 5:4 6:5 7:10 8:8 9:6 10:13 11:7 12:10 13:6 14:9 15:6 16:7

#### Fontes baixadas (em `pesquisa/cache/marcos/`)
`CatenaMarkPossinus.txt`, `eus-Marinum*.pdf.txt`; `bub_gb_sf62pkrRoPUC.txt` (outra digitalização, sem uso).

#### Para o coordenador: erro em Lucas
Em `lc-gregos-eutimio.py` (worktree de Lucas), `INI[0]=15500` está errado: Lucas começa perto da linha 12500 de `commentariusinqu02euth.txt`.
Falta, portanto, o começo de Lc 1 no `eutimio-in-lucam.md`. Correção: trocar 15500 por 12500 e rodar de novo. Não mexi.


---

## Relatório do grupo mod (sermões e passagens latinas, modernos, Magistério e liturgia)

### Marcos, pré-pesquisa: grupo mod (2026-12-28)

193 arquivos de texto nos 16 capítulos (≈1,3 MB), mais 75 arquivos `_pistas-mod-*.md` (≈1.270 linhas).

#### Cortado (scripts `pesquisa/ferramentas/base/mc-mod-*.py`)
- `sermoes`: Agostinho 95–97 (3; caps. 8, 13); Gregório 21 e 29 (cap. 16); Crisólogo (11; 5 caps); Beda (18; 12 caps); Máximo (1, cap. 8); Bernardo (1 série, cap. 8).
- `latinos`: passagens dos Padres, teto 8; só as que medem Marcos pelo menos tanto quanto Mateus e Lucas (poucas: 20).
- `inteiros`: pistas do *De consensu* (46 páginas do Tomás à parte).
- `tomas`: trechos (10 caps.) e pistas por versículo.
- `santos`: Sales, Bossuet, Belarmino, Newman, Granada, João da Cruz, Montfort, Afonso (OCR).
- `igreja`: Papas, Catecismo, liturgia (ano B e féria), Escrivá.

#### Arquivos por capítulo
1: 11 · 2: 11 · 3: 11 · 4: 10 · 5: 10 · 6: 13 · 7: 12 · 8: 15 · 9: 15 · 10: 13 · 11: 11 · 12: 13 · 13: 9 · 14: 12 · 15: 11 · 16: 16

#### Falhou ou ficou de fora
- Leão: sem sermão sobre perícope de Marcos.
- Teresa, Teresinha, Vianney: nada achado pela sigla.
- Trento e Vaticano I (16,15-16): só pista, de memória.
- *Catena aurea*, comentários e gregos: de outros grupos.

#### Aproximado ou não conferido
- Corte e escolha por máquina; miolo não lido; OCR sem correção; passagens podem só citar.
- Santos, Papas, Catecismo e Escrivá: entram pela sigla de Marcos, **sem medida** contra Mateus e Lucas.
- Sermões: perícope pelo título ou lema; medida fraca em Agostinho 95 e Crisólogo 35.
- Máximo e Beda: número = ordem no arquivo, não o da PL; há peças espúrias. Beda 3 traz «Marc. XIV» no lema, mas é o Batista (Mc 1).
- Volumes da PL e números do Catecismo nas pistas: de memória, a conferir.

#### Conferência de nomes
O mesmo erro de troca automática (nomes de santos) foi corrigido aqui e em Lucas; conferido: nenhum restante.

