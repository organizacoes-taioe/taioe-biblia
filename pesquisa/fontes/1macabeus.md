# I Macabeus: mapa das fontes (pré-pesquisa de 2026-12-22)

Mapa de I Macabeus (16 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `1macabeus-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/1macabeus/relatorios/`.

- **Onde estão os textos**: `1macabeus/<ccc>/base/<autor>-<obra>.md`; índice `1macabeus/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/1mc-{lat,gregos,ori,mod}-*.py`. Módulos: `_1macabeus_comum.py` (Nova Vulgata «Liber I
  Maccabaeorum», LXX `1Mac`, `KW_LAT` dos 16, gravação; o `baixar` reusa os caches de Ester, Judite, Tobias, Neemias, Esdras,
  Crônicas, Reis e Samuel), `1mc-lat-comum.py`, `_1macabeus_gregos.py` e `_1macabeus_mod_passagens.py`. `1mc-gregos-relatorio.py`
  fecha o grupo grego. Refazer tudo: `1mc-tudo.py` (não rodado inteiro; num cache limpo, antes o `est-tudo.py` e os anteriores).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.

## 1. Texto e numeração

O original hebraico se perdeu; a nossa tradução segue o grego (LXX), com a versificação da Nova Vulgata. A Vulgata do livro não é
de São Jerônimo (é a Vetus Latina revista) e segue o grego de perto: os 16 capítulos coincidem com os nossos, e os versículos
diferem, quando muito, de um ou dois números. Os latinos citam pela Vulgata; os gregos, pela LXX.

**O maior risco é o II Macabeus**: quase tudo o que os Padres dizem dos «Macabeus» é sobre os sete irmãos e o velho Eleazar
(2 Mc 6–7), e Nicanor, Timóteo, Lísias e Antíoco aparecem nos dois livros. Os scripts descartam o que é claramente de 2 Mc (contado
nas pistas), mas o que sobrou pode ainda ser dele: conferir pelo conteúdo.

## 2. Quantos textos por capítulo

199 textos (42 gregos e 19 siríacos), contados em `base/` (sem os `_ausentes`/`_pistas`).

| 1 Mc | textos | gregos | siríacos | 1 Mc | textos | gregos | siríacos |
|---|---|---|---|---|---|---|---|
| 1 | 43 | 10 | 16 | 9 | 10 | 4 | 0 |
| 2 | 24 | 7 | 3 | 10 | 7 | 0 | 0 |
| 3 | 9 | 1 | 0 | 11 | 8 | 1 | 0 |
| 4 | 19 | 7 | 0 | 12 | 9 | 1 | 0 |
| 5 | 6 | 0 | 0 | 13 | 13 | 4 | 0 |
| 6 | 13 | 3 | 0 | 14 | 5 | 0 | 0 |
| 7 | 11 | 3 | 0 | 15 | 5 | 0 | 0 |
| 8 | 8 | 0 | 0 | 16 | 9 | 1 | 0 |

Comentário corrido nos 16: Rábano, Lápide, Dionísio e Comestor (este, reconto). Fortes: 1 (Antíoco Epífanes, o cânon, os resumos
do livro), 2 (Matatias, o zelo, o sábado) e 4 (a Dedicação; Jo 10,22). Fracos: 14, 15, 5 e 10 (só os comentários corridos e os
medievais).

## 3. Latinos (`1mc-lat-*`)

- **Rábano Mauro**, *Commentaria in libros Machabaeorum*, livro I (PL 109; Corpus 8904): o comentário principal, alegórico. Corte
  exato pelos 16 «CAPUT»; o cap. 1 leva os dois prólogos; curtos os caps. 7 e 8.
- **Lápide**, *Commentaria in I Machabaeorum* (Lyon t. II, OCR no cache `1samuel`): os 16 capítulos, pelos CAPUT/SYNOPSIS (±1
  página); o cap. 1 inclui o Argumentum e os Prolegomena; o OCR perde os números de versículo.
- **Dionísio Cartuxo**, *Enarratio in I Machabaeorum* (1551, OCR no cache `esdras`): os 16 capítulos; OCR ruim. Início fixado pelo
  marcador nos caps. 4, 5, 6, 7, 9, 12 e 14; nos outros, corte por pontuação (conferir as divisas na imagem do archive.org).
  Curtos: 15, 16, 7 e 11.
- **Comestor**, *Historia scholastica*, «Liber I Machabaeorum» (PL 198; Corpus 11575): reconto com Josefo, não comentário; corte
  aproximado pelas remissões de Migne; o cap. 1 tem só 9 linhas (ele começa em Matatias).
- **Ruperto de Deutz**, *De victoria Verbi Dei* IX, 11–27, X, 3 e X, 26 (PL 169; Corpus 10885): três trechos, nos caps. 1, 4 e 8
  (escolha do script, a conferir). **Isidoro**, *Prooemia*, «De Machabaeis»: cinco linhas, cap. 1.
- Pistas: `_pistas-lat-citacoes` (88 remissões «I Machab. N» de Migne em 44 obras do cache; caps. 1–7, 12 e 13),
  `_pistas-lat-paralelos` (Dn 8 e 11, Nm 25, 2 Sm 1) e `_pistas-lat-extras`.
- **Não comentam** (`_ausentes-lat-obras`): a Glossa ordinária (a PL 113 não traz os Macabeus), Caetano (tem o livro por apócrifo),
  Beda, Alcuíno, Angelomo, Walafrido, Haimo. **Sem texto acessível**: Nicolau de Lira, Hugo de São Caro, o Josefo latino.

## 4. Gregos e orientais (`1mc-gregos-*`, `1mc-ori-siriaco`)

Nenhum Padre grego comentou o livro; há só passagens, achadas por nome, frase típica e LXX (janelas aproximadas; capítulo por
palavra-chave; as que resumem o livro foram ao cap. 1). 42 arquivos gregos, nenhum nos caps. 5, 8, 10, 14 e 15:

- Eusébio: 1, 2, 4, 7, 9, 12, 13, 16. Atanásio e pseudo-Atanásio (Carta festal 39; *Synopsis*): 1, 4, 6, 7, 9, 11.
- Teodoreto (*In Danielem*): 1, 2, 4, 6, 9, 13. Crisóstomo: 1, 3, 4, 6, 13. Epifânio, Dídimo, Anfilóquio, Cirilo de Jerusalém: 1,
  2, 4, 9, 13.
- Um ou dois capítulos cada: Orígenes (1, 4), Damasceno (1, 4), Clemente e Cirilo de Alexandria (1), Basílio e Nissa (2),
  Nazianzeno (2, 7), Constituições Apostólicas (1, 2).
- Sem ocorrência: pseudo-Dionísio, Policarpo, 1–2 Clemente, Barnabé. **Hipólito**, *In Danielem* (PG 10), e Metódio (PG 18): sem
  captura no Wayback; pista, com o *Chronicon* de Eusébio.
- Siríaco: o livro não está na Peshitta antiga; a busca foi só por nome (Macabeus, Matatias, Antíoco Epifânio) e deu 19 arquivos
  (16 no cap. 1, 3 no cap. 2), quase todos falso positivo provável (os «Macabeus» de Afraates, Dem. 5 e 21, devem ser os sete
  irmãos). Os autores fora da comunhão com Roma (Bar Salibi etc.) saem com «Uso: só pista».

## 5. Passagens e modernos (`1mc-mod-*`)

- **Jerônimo**: *In Danielem* 8 e 11 (Antíoco, Matatias, Judas), *Prologus galeatus* (viu o I Macabeus em hebraico), *Praefatio in
  libros Salomonis*; 34 trechos em 1, 2, 4, 6, 11, 13. Não escreveu prólogo ao livro.
- **Ambrósio**: *De officiis* I, 40–41 (Judas; Eleazar e o elefante, 1 Mc 6) e o *De excidio* (Josefo em latim, sem distinguir os
  dois livros): 1, 2, 6, 7, 8, 12, 13, 16. **Agostinho**: *De civitate Dei* XVIII, 36 e 45, *De doctrina christiana* II, 8,
  *Contra Cresconium* (1 Mc 2,62): 1 e 2. **Gregório Magno**: 1, 6, 9 (pouco).
- **Outros Padres latinos** (Tertuliano, Cipriano, Lucífer de Cagliari, com longas citações de 1 Mc 1–2, Isidoro, Cassiodoro): 51
  trechos em 1–5, 7, 8, 10, 16. **Sulpício Severo**, *Chronica* II, 18–26: reconta o livro; 9 capítulos, por sequência.
- **Medievais** (Ruperto, Gerhoh, Hugo de São Vítor, Pedro Damião, Pedro Cantor, Pedro Venerável): 269 trechos nos 16, com muito
  ruído no cap. 1. **Bernardo**: 2, 4, 13; a carta 98 (por que só os Macabeus têm festa) está inteira no cap. 1, com o aviso de que
  trata de 2 Mc 6–7.
- **Suma de Tomás**: caps. 2, 3 e 12 (II-II q. 40 a. 4, o sábado e a guerra, 1 Mc 2,41; q. 188 a. 3; I-II q. 100 a. 8); pista:
  II-II q. 64 a. 4. *Catena aurea*: caps. 1, 2 e 4 (Jo 10,22, as Encênias).
- **Liturgia**: Lecionário, 33ª semana do Tempo Comum (1 Mc 1; 2; 4; 6) e Dedicação do altar. A Liturgia das Horas não foi varrida.
- **Só pistas**: Escrivá (o índice não cita 1 Mc), Catecismo (n. 120, o cânon), papas recentes, Afonso de Ligório, Francisco de Sales.
- Falhou: Pedro Damião, *Sermones* (erro do Corpus Corporum). Não buscados: Orósio, a *Crônica* de Eusébio-Jerônimo, Boaventura.
