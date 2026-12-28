# João: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de João (21 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-joao`), com os relatórios dos três
grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/joao/relatorios/`).

- **Onde estão os textos**: `joao/<ccc>/base/<autor>-<obra>.md`; índice `joao/<ccc>/BASE.md`. 1021 textos ao todo, 243 orientais (por capítulo: 61, 45, 56, 56, 52, 54, 48, 49, 39, 50, 46, 52, 43, 53, 49, 50, 49, 38, 42, 49, 40).
- **Scripts**: `pesquisa/ferramentas/base/joao-{lat,gregos,ori,mod}-*.py` (**`joao-`, não `jo-`**, que é Jó); módulo `_joao_comum.py` (NV, Vulgata, e o grego do NT em `lxx()`/`pontuar()`).
- **Numeração**: a mesma na NV, na Vulgata e no grego. Jo 5,3b-4 falta no texto crítico; Jo 7,53–8,11 (a adúltera) não é comentado por Crisóstomo, Cirilo nem Orígenes.
- **Comentários corridos**: latinos, nos 21 capítulos, Agostinho (os 124 *Tractatus*), o pseudo-Beda, Alcuíno, Ruperto, a Glosa ordinária, Tomás (a lectura e a **Catena aurea**),
  Boaventura (o comentário e as *Collationes*), Alberto Magno, Glosa com Lira, Hugo de São Caro, Dionísio, Maldonado, Toledo, Lápide e Knabenbauer; Escoto Erígena (o Prólogo).
  Gregos: Crisóstomo, as 88 homilias, e Cirilo de Alexandria, nos 21; Orígenes (os tomos que restam: Jo 1, 2, 4, 8, 11, 13) e fragmentos; Teofilato (grego); Eutímio (só latim).
- **Inteiros, por perícope**: Agostinho, sermões 117–147; Gregório Magno, Beda, Crisólogo, Bernardo, Máximo; Ambrósio (o lava-pés); Bossuet, a Ceia (Jo 6 e 13–17); Teresinha sobre Jo 17.
- **Não conferido**: miolo não lido, OCR sem correção; **Maldonado com corte fraco, e Jo 18–20 num bloco só** (o mesmo arquivo nos três capítulos); Toledo 15 e 17 medem o capítulo seguinte;
  as *Collationes* de Boaventura seguem temas, não capítulos; nas passagens, muitas só citam; números dos sermões de Máximo e de Beda são a ordem no arquivo; Trento e Vaticano I de memória.
  João da Cruz sobre Jo 17 não foi achado pela máquina (procurar à mão). Sem texto: Antônio de Pádua, Lourenço de Bríndisi, Romano, Amônio, a catena.

---

## Relatório do grupo lat (latinos)

### Grupo lat, João: relatório (2026-12-28)

20 obras cortadas, 371 arquivos `pesquisa/joao/<ccc>/base/*.md`. Auditoria: `auditoria-lat.md`.

#### Textos cortados
| Obra | Caps | Script (`pesquisa/ferramentas/base/`) |
|---|---|---|
| Santo Tomás de Aquino (1225–1274), Catena aurea in Ioannem | 21 | `joao-lat-tomas.py` |
| Santo Tomás de Aquino (1225–1274), Super Evangelium Ioannis lectura | 21 | `joao-lat-tomas.py` |
| Santo Agostinho (354–430), In Iohannis evangelium tractatus CXXIV | 21 | `joao-lat-curtos.py` |
| Pseudo-Beda (atribuído a São Beda, † 735), In S. Joannis Evangelium expositio | 21 | `joao-lat-curtos.py` |
| Alcuíno de York (c. 735–804), Commentaria in S. Joannis Evangelium, libri VII | 21 | `joao-lat-curtos.py` |
| Ruperto de Deutz (c. 1075–1129), Commentaria in Evangelium S. Joannis, libri XIV | 21 | `joao-lat-curtos.py` |
| Pedro Comestor († c. 1178), Historia scholastica, Historia evangelica | 9 | `joao-lat-curtos.py` |
| Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão), Glossa ordinaria, Evangelium secundum Joannem | 21 | `joao-lat-curtos.py` |
| São Boaventura (c. 1217–1274), Commentarius in Evangelium S. Ioannis | 21 | `joao-lat-ocr.py` |
| São Boaventura (c. 1217–1274), Collationes in Evangelium S. Ioannis | 21 | `joao-lat-ocr.py` |
| Cornélio a Lápide (1567–1637), Commentaria in Ioannem | 21 | `joao-lat-ocr.py` |
| Joseph Knabenbauer SJ (1839–1911), Commentarius in Evangelium secundum Ioannem | 21 | `joao-lat-ocr.py` |
| João Escoto Erígena (séc. IX), Homilia in prologum Evangelii secundum Ioannem | 1 | `joao-lat-ocr.py` |
| João Escoto Erígena (séc. IX), Commentarius in Evangelium secundum Ioannem (fragmentos) | 4 | `joao-lat-ocr.py` |
| Dionísio Cartuxo (1402–1471), Enarratio in Evangelium secundum Ioannem | 21 | `joao-lat-ocr.py` |
| Hugo de São Caro (c. 1200–1263), Postilla super Ioannem | 21 | `joao-lat-ocr.py` |
| Santo Alberto Magno (c. 1200–1280), Enarrationes in Ioannem | 21 | `joao-lat-ocr.py` |
| João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Ioannem | 21 | `joao-lat-ocr.py` |
| Glosa ordinaria com Nicolau de Lira († 1349), Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Ioannem | 21 | `joao-lat-ocr.py` |
| Francisco de Toledo SJ (1532–1596), In sacrosanctum Ioannis Evangelium commentarii | 21 | `joao-lat-ocr.py` |

#### Arquivos por capítulo
1: 20, 2: 18, 3: 19, 4: 19, 5: 18, 6: 19, 7: 17, 8: 17, 9: 17, 10: 17, 11: 17, 12: 18, 13: 17, 14: 17, 15: 17, 16: 18, 17: 17, 18: 17, 19: 17, 20: 18, 21: 17

#### O que é aproximado
- OCR sem correção: Glosa (PL 114 e com Lira), Boaventura, Toledo, Lápide, Knabenbauer, Maldonado, Dionísio, Hugo, Alberto, Escoto. As fronteiras têm folga e não foram lidas.
- Maldonado (ed. 1617): OCR fraco em duas colunas; a medida por citações não serve (ver auditoria). Corte pelos títulos correntes, conferidos por palavras (caps. 4, 6, 10, 11, 13). **Jo 18–20 estão juntos** (o mesmo bloco nos três).
- Toledo: títulos correntes; dois volumes de edições diferentes, anotações longas. Caps. 15 e 17: a medida aponta o seguinte (conferir o fim do bloco).
- Boaventura, Collationes: comentam por temas; nos caps. 7, 17 e 18 citam mais o 15 ou o 17.
- Alcuíno e Ruperto: fronteiras por citações (e títulos CAP. no Ruperto).
- Escoto: só Jo 1 (homilia) e fragmentos do comentário (1, 3, 4, 6); o 6 sem medida.
- Agostinho: cada tractatus inteiro, pelo cabeçalho; os sem «Cap.» no cabeçalho, por citações (L em 11 e 12; LVII em 13, postos à mão).
- Comestor: harmonia; só 9 capítulos têm trechos em que João predomina.
- Tomás, lectura: o prólogo (cih00) está no cap. 1.

#### Problemas registrados pelos scripts
- Santo Agostinho (354–430), In Iohannis evangelium tractatus CXXIV: tract. II: sem «Cap.» no cabeçalho; capítulo por citação (1); tract. LVII: cabeçalho diz [13], citações apontam 3; ficou o cabeçalho; tract. LXVIII: sem «Cap.» no cabeçalho; capítulo por citação (14); tract. LXXII: sem «Cap.» no cabeçalho; capítulo por citação (14); tract. LXXIII: sem «Cap.» no cabeçalho; capítulo por citação (14); tract. LXXXIX: sem «Cap.» no cabeçalho; capítulo por citação (15); tract. XC: sem «Cap.» no cabeçalho; capítulo por citação (15); tract. XCVII: sem «Cap.» no cabeçalho; capítulo por citação (16); tract. XCVIII: sem «Cap.» no cabeçalho; capítulo por citação (16); tract. CVIII: sem «Cap.» no cabeçalho; capítulo por citação (17); tract. CXXII: sem «Cap.» no cabeçalho; capítulo por citação (21)
- São Boaventura (c. 1217–1274), Collationes in Evangelium S. Ioannis: cap 7: dominante medido 15 (30 × 18); cap 17: dominante medido 15 (8 × 7); cap 18: dominante medido 17 (22 × 18)
- João Escoto Erígena (séc. IX), Commentarius in Evangelium secundum Ioannem (fragmentos): cap 6: sem medida (2 trigramas; dominante 6 com 2)
- João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Ioannem: cap 1: sem medida (2 trigramas; dominante 1 com 2); cap 2: sem medida (0 trigramas; dominante None com 0); cap 3: dominante medido 4 (8 × 3); cap 6: dominante medido 7 (21 × 4); cap 7: dominante medido 8 (19 × 5); cap 9: dominante medido 10 (17 × 14); cap 12: dominante medido 13 (9 × 8); cap 13: sem medida (0 trigramas; dominante 14 com 6); cap 14: sem medida (0 trigramas; dominante 15 com 4); cap 15: sem medida (1 trigramas; dominante 16 com 10); cap 16: dominante medido 17 (11 × 7); cap 17: sem medida (1 trigramas; dominante 17 com 1); cap 18: sem medida (0 trigramas; dominante 19 com 25); cap 20: dominante medido 19 (25 × 19)
- Francisco de Toledo SJ (1532–1596), In sacrosanctum Ioannis Evangelium commentarii: cap 15: dominante medido 16 (105 × 73); cap 17: dominante medido 18 (90 × 61)

#### Falhas
- Toledo, ed. de 1614: o OCR do archive.org saiu em letras gregas; usadas as de 1603 e 1589.
- Maldonado, t. II de 1602: OCR incompleto; usada a de 1617.
- Nada ficou só como pista neste grupo, salvo o excedente do Comestor.

#### Downloads
Em `pesquisa/cache/joao/`: `*_djvu.txt` (archive.org) e `tomas_*.html`. Glosa com Lira e Hugo vêm de `cache/mateus/`. Não usados: `boaventura6b_djvu.txt`, `maldonado_1597_djvu.txt`.

#### Para Marcos e Lucas
- `maldonado_1617_djvu.txt` traz os quatro Evangelhos (melhor que o t. II de 1602).
- `dionisio_opera12_djvu.txt`: antes da l. 29883 é Lucas. `glossa_1603_05_djvu.txt`: João é l. 140510–178900; daí em diante, índice.
- Catena: `cmc*.html` (Mc), `clc*.html` (Lc).


---

## Relatório do grupo gregos (gregos e orientais)

### Pré-pesquisa de João: grupo gregos e orientais (2026-12-28)

Scripts: `pesquisa/ferramentas/base/joao-gregos-*.py` e `joao-ori-*.py`. Saída em `pesquisa/joao/<ccc>/base/`. Sem commit.
Cerca de 244 arquivos (12 MB), nos 21 capítulos.

#### Textos cortados
| Obra | Caps | Observação |
|---|---|---|
| Crisóstomo, 88 homilias | 1–21 | 88/88, por perícope; miolo medido em todos |
| Cirilo de Alexandria, In Joannem (ed. Pusey, khazarzar) | 1–21 | cortado pelos lemas; miolo medido; 10,18–12,48 (livros VII–VIII) só em fragmentos |
| Orígenes, Commentarii in Joannem, tomos 1, 2, 4, 5, 6, 10, 13, 19, 20, 28, 32 | 1, 2, 4, 8, 11, 13 | miolo medido |
| Orígenes, fragmentos das catenas | 1–4, 9–12, 14, 18 | 125 fragmentos; capítulo por script, aproximado |
| Teofilato (OCR da PG 123 e 124, só o grego) | 1–21 | bordas aproximadas; 6 e 7 começam no título corrente |
| Eutímio Zigabeno (Matthaei 1792, t. 2), **só o latim de Henten** | 1–21 | o grego saiu ilegível; corte por títulos correntes, com a primeira página do capítulo seguinte; sem medida |
| Efrém, Diatessaron (latim de Mösinger) | 1–4, 6–8, 11–12, 14, 16, 20 | **amostra** por script |
| Afraates | 3, 10, 13–15, 19 | por frases da Peshitta; não conferido um a um |
| Passagens: Atanásio, Basílio, Cirilo de Jerusalém, Clemente, Damasceno, Epifânio, Ireneu, Justino, Máximo, Nazianzeno, Nisseno | 1–21 | teto de 8 (12 no cap. 1); achadas pelo grego, acima dos sinóticos; muitas só citam |

#### Pistas, ausentes, o que falhou
- Amônio e a catena de Cramer (t. II): não baixados; o OCR grego do t. I saiu ilegível.
- Romano, o Melodista, Narek e Inácio: sem texto no cache; não varridos.
- Tiago de Sarug: o corpus siríaco não tem memrá sobre perícope de João.
- Narsai (caps. 1 e 11), Teodoro de Mopsuéstia, Apolinário, Heracleão e Nono: só pista.
- Sinopses: não cortadas.
- Jo 7,53–8,11: não há declaração em `_ausentes` (Crisóstomo, Cirilo e Orígenes não a comentam; Teofilato e Eutímio, conferir).
- Heracleão aparece citado dentro do texto de Orígenes.

#### Arquivos por capítulo (só os deste grupo)
1:17 2:10 3:16 4:17 5:13 6:12 7:14 8:11 9:7 10:12 11:12 12:15 13:7 14:13 15:10 16:10 17:13 18:8 19:9 20:11 21:7

#### Para o coordenador
- Em `pesquisa/joao/*/base/` há arquivos do grupo mod chamados `catecismo-sobre-mateus.md` e `papas-sobre-mateus.md`: conferir o nome.

#### Fontes (em `pesquisa/cache/joao/`)
`kh/orig-*` (khazarzar), `pg123.txt`, `patrologicursus37migngoog.txt` (PG 124), `patrologiaecurs49hopfgoog.txt` (outra digitalização, sem uso). De Mateus: `../mateus/commentariusinqu02euth.txt`, `../mateus/efrem-moesinger.txt`.


---

## Relatório do grupo mod (sermões e passagens latinas, modernos, Magistério e liturgia)

### João, pré-pesquisa: grupo mod (2026-12-28)

407 arquivos de texto nos 21 capítulos (≈4,6 MB), mais 139 arquivos `_pistas-mod-*.md` (≈4.000 linhas). Contagem feita antes de acrescentar as pistas de Trento e Vaticano I.

#### Cortado (scripts `pesquisa/ferramentas/base/joao-mod-*.py`)
- `sermoes`: Agostinho 117–147 (32, 12 caps), Gregório (10, 8), Beda (23, 13), Crisólogo (7, 4), Bernardo (3, 2), Máximo (2, cap. 4), Ambrósio *De sacramentis* III, 1 (cap. 13).
- `inteiros`: Bossuet, a Ceia (caps. 6, 13–17); Teresinha, fim do Ms C (cap. 17); pistas do *De Trinitate* (Jo 1; 14–17) e do *Adversus Praxean*.
- `latinos`: passagens dos Padres, teto 8 (12 no cap. 1).
- `tomas`: trechos (20 caps.) e pistas por versículo. Sem artigos inteiros.
- `santos`: Sales, Bossuet, Belarmino, Newman, Granada, João da Cruz, Montfort, Vianney, Afonso (OCR).
- `igreja`: Papas (com *Redemptor hominis*, *Dominum et vivificantem*, *Mysterium fidei*, *Dei Verbum*), Catecismo, liturgia, Escrivá.

#### Arquivos por capítulo
1: 24 · 2: 17 · 3: 21 · 4: 21 · 5: 21 · 6: 23 · 7: 17 · 8: 21 · 9: 15 · 10: 21 · 11: 17 · 12: 19 · 13: 19 · 14: 23 · 15: 22 · 16: 22 · 17: 19 · 18: 13 · 19: 16 · 20: 20 · 21: 16

#### Falhou ou ficou de fora
- Antônio de Pádua, Boaventura (deste grupo), Lourenço de Bríndisi: sem texto no cache.
- João da Cruz: só 20 trechos (10 caps.), nenhum no cap. 17; o *Cântico* cita João sem sigla reconhecível. Procurar à mão.
- Teresa: nenhuma citação de João achada pela sigla.
- *Adversus Praxean* 21–25: só pista e passagens, não cortado inteiro.
- Trento e Vaticano I: só pista, com sessões de memória.
- Leão: só passagens (os sermões da Paixão harmonizam os Evangelhos).
- Papas: não é varredura do magistério.
- Santo Afonso: concordância do IntraText não tentada.

#### Aproximado ou não conferido
- Corte e escolha por máquina; miolo não lido; OCR sem correção; passagens podem só citar.
- Sermões: medida pela Vulgata certa, salvo Agostinho 124–126 (perícope pelo título; citam pouco).
- Bossuet: dias repartidos pelo começo de cada meditação (cap. 6: dias sobre a Eucaristia).
- Máximo e Beda: número = ordem no arquivo, não o da PL; há peças espúrias.
- Festas na liturgia e números do Catecismo nas pistas: de memória, marcados.
- *Dei Verbum*: baixada; se entrou nos capítulos não foi conferido.
- Links do Corpus Corporum não abertos (fora do ar).

#### Ocorrido
- O modo automático bloqueou um comando meu que terminava apagando arquivos pequenos da pasta `cache/joao/modernos/papas/`. Refiz só o download, sem apagar nada.

