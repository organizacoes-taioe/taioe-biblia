# Eclesiástico: mapa das fontes (pré-pesquisa de 2026-12-27)

Mapa do Eclesiástico (51 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `eclesiastico-base`), com os
relatórios dos três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/eclesiastico/relatorios/`).

- **Onde estão os textos**: `eclesiastico/<ccc>/base/<autor>-<obra>.md`; índice `eclesiastico/<ccc>/BASE.md`; em cada `base/`, os
  `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`. 1265 textos ao todo, 317 orientais (gregos quase todos).
- **Scripts**: `pesquisa/ferramentas/base/eo-{lat,gregos,ori,mod}-*.py`; módulos `_eclesiastico_comum.py` (NV, Vulgata antiga com `cap_vg`,
  LXX `Sir`) e `eo-*-comum.py`. Refazer: `eo-tudo.py` (não rodado inteiro; no grupo mod a ordem é latinos → santos → frases → miolo).
- **Numeração**: nossa = NV. Os capítulos coincidem na NV, na Vulgata antiga (a que os latinos citam) e na LXX em ordem latina; nos
  manuscritos gregos e na PG, 30,25–33,13a e 33,13b–36,16a estão trocados de lugar. Os versículos diferem muito (acréscimos latinos):
  conferir pelo conteúdo. «Eccli.» é este livro, «Eccl.» é o Eclesiastes; os antigos dizem também «Sapientia» e «Salomão».
- **Comentários corridos** (os 51 capítulos, todos latinos): Rabano Mauro (PL 109, o único antigo), Glosa com Lira, Hugo de São Caro,
  Dionísio Cartuxo, Lápide (Vivès IX–X, enorme: 68 a 304 mil caracteres por capítulo, ler por lema), Paulo de Palácio (1593) e Bossuet (notas).
  Parciais: Patério (18 capítulos) e o *Speculum* de Agostinho (41, quase só texto bíblico).
- **Gregos**: nenhum comentário corrido; passagens de Clemente, Crisóstomo, Basílio, Orígenes, Antíoco Monge (20 capítulos, OCR), *Sacra
  parallela* e outros, e as duas sinopses. Dionísio bar Salibi comentou o livro, mas é só pista (não vai ao site).
- **Modernos e Igreja**: Afonso, Granada, Sales, Bossuet, Belarmino, Montfort (24); Tomás (trechos e pistas); Papas; liturgia; Escrivá.
- **Textos por capítulo**: 1: 40 · 2: 38 · 3: 40 · 4: 35 · 5: 27 · 6: 34 · 7: 36 · 8: 20 · 9: 25 · 10: 32 · 11: 30 · 12: 24 · 13: 29 · 14: 23 · 15: 36 · 16: 20 · 17: 22 · 18: 34 · 19: 30 · 20: 23 · 21: 26 · 22: 27 · 23: 27 · 24: 31 · 25: 24 · 26: 20 · 27: 30 · 28: 29 · 29: 25 · 30: 25 · 31: 28 · 32: 25 · 33: 17 · 34: 27 · 35: 20 · 36: 17 · 37: 19 · 38: 24 · 39: 24 · 40: 22 · 41: 21 · 42: 18 · 43: 17 · 44: 20 · 45: 17 · 46: 14 · 47: 12 · 48: 16 · 49: 12 · 50: 14 · 51: 19.
  Mais fracos: 47, 49, 46, 50, 48, 33.
- **Conferido por script** (capítulo dominante e bordas, `continuo/ferramentas/auditar-cortes-vg.py`): certos Lápide, Bossuet, Rabano e Hugo; Palácio 1 traz
  a Praefatio; sem medida útil, por OCR ruim, cerca de metade de Dionísio e um terço da Glosa (valem os títulos e os lemas; os incertos trazem
  «APROXIMADO» no campo «Cobre»). Vários cortes levam no fim o começo do capítulo seguinte (folga). Amostra de 10 passagens lida: certas.
- **Não feito**: Jansênio de Gand e Holcot (não achados), prolegômenos de Lápide; Teresa e Teresinha (nada no cache, sem busca na web); Efrém,
  Afraates e Tiago de Sarug só pelo nome do livro; Narek; Missal antigo próprio; audiências de Bento XVI; parte das páginas de Afonso.


## Relatório do grupo lat (Eclesiástico, 2026-12-27)

### Cortado (scripts `pesquisa/ferramentas/base/eo-lat-*.py`; arquivos em `eclesiastico/<ccc>/base/`)
- Nos 51 capítulos: Lápide (Vivès IX e X), Rabano Mauro (PL 109), Hugo de São Caro (1754), Dionísio Cartuxo (1555), Glosa com Lira (1603), Bossuet (1732) e, além do pedido, Paulo de Palácio (1593, archive.org).
- Curtos: Patério (18 capítulos), Agostinho, Speculum «De Ecclesiastico» (41; quase só texto bíblico), Isidoro, Prooemia (cap. 1).

### Fronteiras e medida (capítulo dominante por trigramas da Vulgata antiga)
| Obra | Como cortou | Medida |
|---|---|---|
| Lápide | títulos CAPUT; 25, 30 e 50 pelo «Synopsis capitis» | 51/51 |
| Rabano | pelo lema (os CAPUT dele não são os da Bíblia) | 51/51 |
| Hugo, Glosa, Bossuet, Palácio | pelo lema | 51/51 |
| Dionísio | pelo lema e títulos «Expositio cap.»; 15, 16, 23 e 32 à mão | 48; ver abaixo |

- Dionísio: o 15 mede 16 (seção curta mais a folga); 23 e 32 sem medida (OCR péssimo), fixados pelo conteúdo, aproximados.
- A medida dos cortes pelo lema não é independente (o mesmo critério cortou e mediu). Títulos ou marcas do próprio livro a até 120 linhas confirmam: Bossuet 41/51, Glosa 39/51, Hugo 33/51, Rabano só 12/51; Palácio não foi conferido por título.

### Aproximado / não conferido
- Miolo não lido; OCR sem correção. Nos cortes pelo lema sobram linhas do capítulo vizinho (folga).
- Glosa e Hugo com colunas misturadas; Dionísio pode errar em até uma página.
- Lápide: 68 a 304 mil caracteres por capítulo (cerca de 7 MB no total); grego e hebraico ilegíveis.
- Patério: capítulo pela nota de rodapé de cada seção; XIII, XV e XXI fixados pelo lema. Speculum: «LXIII» lido como XLIII.
- Coluna da PL de Rabano por capítulo: não marcada.

### Pistas (`base/_pistas-lat.md`)
- Jansênio de Gand e Holcot (In Ecclesiasticum 1–7): não achados no archive.org.
- Prolegômenos de Lápide e prefácio geral de Bossuet: não cortados (cap. 1).

### Ausentes (`base/_ausentes-lat.md`)
- Isidoro, Allegoriae e De ortu et obitu: sem menção do livro.

## Grupo lat: segunda passada, fronteiras (2026-12-27)

### Mudou (começos fixados no dicionário `MAO` de cada script; folga de 3 linhas nessas bordas)
- Rabano: 15, 16, 44, 45, 47, 48, 51.
- Hugo: 3, 4, 8, 9, 14, 15, 16, 42, 43 (títulos «Expositio cap.» ou lema).
- Dionísio: 10–14, 18–22, 30, 31, 35, 36, 43–47.
- Glosa: 12, 13, 15, 16, 18, 19, 25, 26, 29, 30, 33, 34, 36, 37, 47, 48.
- Palácio: 1 (agora começa na Praefatio; saíram dedicatória e índices), 2, 20, 21, 32, 33, 39, 40.
- Lápide 5: sem mudança; o corte acaba no título do cap. 6.

### Aproximado (marcado «APROXIMADO» no campo «Cobre»)
- Rabano 50 e 51: o OCR troca a ordem das colunas na passagem.
- Hugo 9: título ilegível; começo pelo lema.
- Dionísio 20, 21, 30, 31, 35, 36, 43, 44: OCR péssimo, começo estimado pelo lema.
- Glosa 25, 26, 33, 34: colunas misturadas.
- Palácio 1 e 20.
- Dionísio 23 e 32 seguem sem medida (como no 1º relatório).

### Suspeitos que ficam na auditoria (`auditar-cortes-vg.py`)
- «!!» Dionísio 15: a Vulgata usada na medida põe 15,22 no cap. 16; o título «Expositio cap. 16» confirma a borda.
- «!!» Palácio 1: a Praefatio cita muito o cap. 51.
- Os «?» são poucos trigramas exclusivos (OCR ruim), sem outro capítulo claramente dominante; o miolo não foi lido.

## Eclesiástico: pré-pesquisa, grupo gregos (gregos e orientais), 2026-12-27

Scripts em `pesquisa/ferramentas/base/`: `eo-gregos-{comum,frases,citacoes,sinopses,latinos,gcs,pistas}.py` e `eo-ori-siriaco.py`.
Nenhum comentário grego corrido: só passagens e sinopses. Cabeçalhos com `Oriental: sim`.

### Cortado (292 arquivos, 51 capítulos)
- `<autor>-passagens.md`: varredura de ~558 textos PG do cache (um por nome); no máximo 12 trechos por capítulo e autor, o resto em `_pistas-gregos-citacoes.md`.
- *Sacra parallela* em separado (`damasceno-sacra-parallela-passagens`, 44 caps.).
- `ps-maximo-loci-communes-passagens` (31 caps.; florilégio espúrio, PG 91, baixado do khazarzar com o resto do PG 91 de Máximo).
- Sinopses: pseudo-Atanásio (49 caps.; faltam 21 e 35) e pseudo-Crisóstomo (35 caps.).
- `origenes-latino-passagens` (1, 3, 7, 10, 14, 43), `metodio-passagens` (GCS 27), `hipolito-passagens` (GCS 1, cap. 1).
- `barnabe` e `const-apost` no cap. 4 (dito da Didaqué, paráfrase).
- Orientais: `liber-graduum-passagens` (caps. 2 e 38, em siríaco).

### Só pista / não vai ao site
- Dionísio bar Salibi, comentário corrido ao Ben Sira (syriaccorpus 258): em `_pistas-ori.md` de todos os capítulos.
- Evágrio: nada cortado.

### Fraco
- Caps. 44–50: só a sinopse do pseudo-Atanásio (nenhuma citação grega achada pela LXX).
- Cap. 24: só Sacra parallela, ps-Macário e sinopse. Caps. 35 e 36: quase só Sacra parallela e ps-Máximo/sinopse.

### Não abriu / não procurado
- Antíoco Monge (PG 89) e Doroteu (PG 88): não estão no khazarzar; archive.org não tentado.
- Didaqué (texto grego): sem cópia no cache.
- Efrém, Afraates, Tiago de Sarug: só busca pelo nome «Bar Sira»; alusões sem nome não varridas. Narek não varrido.
- Ireneu: nenhuma citação achada (grego pela varredura; no Harvey latino só busca pelo nome do livro).

### Aproximado / não conferido
- Passagens: capítulo por sequências da LXX ou frase exclusiva (197 frases, ≥2 por capítulo); citações livres escapam. Versículo e contexto não conferidos (amostra de 12: todas certas).
- Capítulo não dominante em `C.pontuar`: origenes 22 (bloco cita também o 23), ps-máximo 10 e 41 (florilégio mistura); barnabe e const-apost 4 sem pontos (paráfrase).
- Sinopses: fronteiras postas à mão; não mensuráveis. Ordem grega (30–36 trocados).
- Latim de Orígenes, Metódio, Hipólito: OCR com aparato; 12 + 8 notas sem trecho localizado (pistas).
- Colunas da PG aproximadas («~col.»); em ps-Máximo e Máximo a parte do PDF vem no título do bloco. Autoria dos corpus de Crisóstomo, Atanásio, Basílio: há espúrios.

## Eclesiástico: grupo gregos, 2.ª leva (lacunas), 2026-12-27

### Cortado
- Cap. 24: `nisseno-louvor-passagens` (24,21) e `damasceno-sacra-parallela-louvor-passagens` (24,20-22).
- Cap. 46: `maximo-louvor-passagens` (46,4; cita «Jesus, filho de Sirac, no hino dos Pais»; atribuição do volume a conferir).
- Cap. 49: `severiano-louvor-passagens` (49,4).
- Cap. 4: `didaque-passagens` (Didaqué 4,5, Wikisource grega; conferir em edição). Barnabé 19,9 já estava.
- Antíoco Monge, *Pandectes* (PG 89): `antioco-pandectes-passagens` nos caps. 1 2 3 5 6 7 8 9 11 14 16 18 21 23 27 28 29 30 31 34 
  (OCR de archive.org/details/PatrologiaGraeca, grego legível com a coluna latina misturada).
- Scripts: `eo-gregos-lacunas.py` (`gravar`), `eo-gregos-didaque.py`; `eo-gregos-citacoes.py` passou a ler Antíoco e Doroteu.

### Sem achado
- Caps. 44, 45, 47, 48 e 50: só a sinopse do pseudo-Atanásio. Os outros candidatos eram Números, Reis ou coincidência, e foram recusados.
- Doroteu (PG 88): obtido e varrido; nenhuma janela passou o critério (pista).
- «Πανάρετος»: nada nestes capítulos.

### Conferência
- Amostra de 25 passagens, um capítulo cada, à vista do texto: 0 falhas; critério mantido.
- Versículo conferido só nos 4 trechos das lacunas. No OCR de Antíoco, citações mal lidas escapam.

## Eclesiástico, pré-pesquisa: grupo mod (2026-12-27)

### Cortado (`pesquisa/eclesiastico/<ccc>/base/`)
- Latinos, por SIGLA e por FRASE/5 palavras, numa só varredura de 1237 textos do Corpus Corporum em cache (`eo-mod-latinos.py`, depois `eo-mod-miolo.py`): agostinho (37 caps, 197 trechos), ambrosio (23/61), jeronimo (16/31), gregorio-magno (30/108), cipriano (15/44), cassiano-isidoro (15/24), bento (10/14), bernardo (32/121), padres (41/170), medievais (51/563), poetas (5/6). Teto 12 por arquivo; o resto em `_pistas-mod-latinos.md`.
- Inteiros: `agostinho-gratia-libero-arbitrio-2-3` (cap. 15), `agostinho-civ-xiv-13` (cap. 10).
- Tomás: 646 pistas por versículo (teto de 6); trechos em 28 caps (52), de 350 páginas do Corpus Thomisticum em cache (104 da Suma).
- Santo Afonso: concordância «eccli» das Opera omnia italiane do IntraText (cópia no web.archive): 169 citações; trechos em 33 caps (97). `afonso-ocr` (Glorie di Maria, OCR ruim): caps. 1 e 24.
- Santos e modernos no cache: Granada (41 caps), Francisco de Sales (28), Bossuet (18), Belarmino t. 6 (13), Montfort (6), Vianney (2), João da Cruz (1).
- Papas e Magistério (`papas-sobre-eclesiastico`, 23 caps), inclui a audiência de 23-1-2002 (Eclo 36), GE, Laudato si', Amoris laetitia, Veritatis Splendor (15,14).
- Liturgia (`liturgia.md`, 23 caps; `liturgia-comuns.md`, 13 caps: comuns, defuntos, santos, rituais e comuns do Ofício antigo). São Josemaria: 22 caps.

### Pistas
- Catecismo, por número: caps. 1, 3, 5, 7, 11, 15, 17, 18, 21, 27, 30, 36, 43, 48, 50.
- Trento VI (cap. 15): paralelo doutrinal; o texto inglês visto não cita o Eclesiástico. patristica.net deu 403 e a Wikisource latina 404.
- Autores fora da comunhão e trechos acima do teto.

### O que falhou
- IntraText não respondeu; o web.archive limita: 31 das 105 páginas de Afonso não baixaram (viraram pista com link; repetir `eo-mod-afonso.py`).
- Santa Teresa e Santa Teresinha: nada achado nos textos em cache (sigla ou frase). Não busquei além.
- Sales t. 21–26: os arquivos em cache são páginas de erro; não rebaixados. O índice bíblico do t. XXVII (donboscosanto) não abriu.
- Não vistos na web: outras obras de Belarmino, Montfort além do Traité e de ASE, Vianney fora dos Sermons.
- Missal antigo (epístolas e graduais próprios) não conferido; só os comuns do Ofício.
- Catequeses: de Francisco só 2015 (idosos) e 2022 (velhice); de Bento XVI nada em geral.

### Aproximado ou não conferido
- Cortes latinos, de santos e de Tomás feitos por máquina (parágrafo ou janela); OCR não corrigido; conferir versículo e autoria (espúrios da PL).
- Versículo latino pela Vulgata antiga de Stuttgart; a Sisto-Clementina e a NV numeram diferente.
- Miolo conferido por medida só nos latinos (157 trechos sem texto do capítulo saíram, 35 mudaram de capítulo). Santos, Tomás e Papas: sem medida.
- Tomás: «trecho que explica» escolhido por fórmula (respostas «ad» e corpo com explicação); conferir.
