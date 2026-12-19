# Tobias: mapa das fontes (pré-pesquisa de 2026-12-19)

Mapa de Tobias (14 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `tobias-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/tobias/relatorios/`.

- **Onde estão os textos**: `tobias/<ccc>/base/<autor>-<obra>.md`; índice `tobias/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/tb-{lat,gregos,ori,mod}-*.py`. Módulos: `_tobias_comum.py` (Nova Vulgata «Liber Thobis»,
  LXX `TobS` (longa, a que seguimos) e `TobBA` (breve), `KW_LAT` dos 14, gravação; o `baixar` reusa os caches de Neemias, Esdras,
  Crônicas, Reis e Samuel), `tb-lat-comum.py`, `_tobias_gregos.py` e `_tobias_mod_passagens.py`. `tb-gregos-relatorio.py` fecha o
  grupo grego. Refazer tudo: `tb-tudo.py` (não rodado inteiro; num cache limpo, antes o `ne-tudo.py` e os anteriores).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.

## 1. Texto e numeração

Sem original hebraico (fragmentos aramaicos e hebraicos em Qumran). A nossa tradução segue o grego longo (Sinaítico, GII) com a
versificação da Nova Vulgata, que acompanha essa forma. A **Vulgata de Jerônimo** é mais curta, tem passagens próprias (3,16-23;
6,16-22, as três noites; 8,4-10) e numera os versículos de outro modo; os capítulos quase coincidem. **Os latinos antigos comentam e
citam pela Vg**: conferir o versículo pelo conteúdo. Os gregos citam a LXX breve (BA) ou longa (S).

## 2. Quantos textos por capítulo

189 textos (45 gregos e orientais), contados em `base/` (sem os `_ausentes`/`_pistas`).

| Tb | textos | orient. | Tb | textos | orient. |
|---|---|---|---|---|---|
| 1 | 24 | 8 | 8 | 11 | 3 |
| 2 | 12 | 0 | 9 | 9 | 1 |
| 3 | 16 | 4 | 10 | 8 | 2 |
| 4 | 20 | 7 | 11 | 15 | 3 |
| 5 | 9 | 0 | 12 | 19 | 6 |
| 6 | 12 | 4 | 13 | 10 | 0 |
| 7 | 14 | 6 | 14 | 10 | 1 |

Comentário corrido em todos os 14: Lápide e Dionísio (os mais longos; OCR a conferir na imagem), Glosa (quase toda de Beda) e Comestor;
Beda em 13 (Tb 4 misturado ao 3). Fortes: 4 (a esmola; Ambrósio *De Tobia*, Cipriano) e 12 (Rafael; a esmola e a oração). Fracos: 10, 5,
9, 13 (nenhum grego), 2.

## 3. Latinos (`tb-lat-*`)

- **Beda**, *In librum beati patris Tobiae allegorica interpretatio* (PL 91, Corpus 8460): alegórico (Tobit = Israel; Tobias = Cristo;
  o peixe = o diabo vencido). Não separa capítulos: janelas pelas remissões de Migne e DP; Tb 4 dentro do 3; 12 e 13 curtos.
- **Glossa ordinaria**, *Liber Tobiae* (PL 113, Corpus 8970): corte exato pelos 14 CAPUT (Vg). Curtos: 13, 4, 12 e outros.
- **Santo Ambrósio**, *De Tobia* (PL 14, Corpus 6951): o tratado da usura; Tb 4 (o grosso), 1 e 2.
- **Lápide**, *Commentaria in Tobiam* (Lyon t. II, OCR no cache): 14 caps. pelos CAPUT/SYNOPSIS; OCR médio.
- **Dionísio Cartuxo**, *Enarratio in Tobiam* (ed. 1551, OCR): 14 caps. pelos «Elucidatio Cap. N»; OCR ruim.
- **Comestor**, *Historia scholastica*, «Historia libri Tobiae» (PL 198, Corpus 11575): narrativa, por DP e âncoras «(Tob. N)».
- Pistas: `_pistas-lat-citacoes` (199 remissões «Tob.» de Migne em 108 obras do cache), paralelos e extras. **Sem comentário**: Rábano
  (nada em PL 109), Caetano (1533: julga Tobias, Judite e Macabeus apócrifos e não os comenta), Hugo, Angelomo, Alcuíno, Isidoro.
  Não baixados: Lira, Aurora, Prólogo de Jerônimo (está no grupo moderno, `tb-mod-jeronimo-prologo`).

## 4. Gregos e orientais (`tb-gregos-*`, `tb-ori-*`)

Nenhum Padre grego comentou Tobias: só **passagens** achadas por nome, frase típica e LXX (falsos positivos prováveis). Origem dos PDFs:
cache de outros livros ou Wayback do khazarzar (falhas anotadas em cada script).
- Com arquivos: Padres apostólicos (Policarpo, 2 Clemente etc.; Tb 4 e 12), Atanásio (12 arquivos), Orígenes (*Ep. ad Africanum* sobre
  o cânon, *De oratione* sobre Rafael; 7), Crisóstomo (6), Clemente (*Strom.* I 21), Eusébio, Damasceno, Cirilo de Jerusalém, Dídimo,
  Epifânio, Anfilóquio.
- Sem nada (só ausentes e pistas): Basílio, os dois Gregórios, Cirilo de Alexandria, Teodoreto, Pseudo-Dionísio, catenas (não há catena
  grega editada).
- **Siríaco** (`tb-ori-siriaco`): só por nome no Digital Syriac Corpus (sem Peshitta de Tobias para citação); 7 arquivos (Tb 1 e 7),
  muitos fora da comunhão («só pista») e falsos positivos (Tobias de Edessa).

## 5. Passagens e modernos (`tb-mod-*`)

72 arquivos: Cipriano (*De opere et eleemosynis*, *Testimonia*), Agostinho, Pedro Damião (a esmola, Tb 4 e 12), Ambrósio fora do
*De Tobia*, Jerônimo (cartas e o *Prologus*), Gregório (magro), Bernardo (3 caps.), Suma (13 peças em 5 caps.), Catena (só Tb 1),
`livro` (102 trechos no Tb 1: muito ruído), medievais.
- **Liturgia**: Tb 8,4b-8 na Missa do matrimônio e Tb 12 nos Arcanjos/São Rafael só como indicação («conferir» no Lecionário);
  Tb 1–13 nas férias da 9.ª semana do Tempo Comum, ano ímpar; o cântico de Tb 13 nas Laudes.
- **Magistério**: Catecismo 336, 2214, 2447, 2573 (aproximados, pelas notas), 2362 (no texto); João Paulo II, audiências sobre o cântico
  de Tb 13 (25/7/2001 e 13/8/2003, link). Bento XVI, Francisco e Leão XIV: nada achado (vatican.va não varrido).
- São Josemaria: 7 pistas (caps. 5–9, 12, 14).

## 6. Para a pesquisa de cada capítulo

- Ler primeiro Lápide e Dionísio (completos) e conferir o versículo pela Vg ↔ NV.
- Buscar na pesquisa da hora o que falta: Gregório Magno (o cão de Tobias, *Moralia*), Bernardo, Francisco de Sales e outros santos
  modernos sobre o matrimônio (Tb 8), o Anjo da Guarda (Tb 5 e 12), a esmola (Tb 4 e 12); Bento XVI e Francisco no vatican.va.
- Paralelos: Gn 24 (casamento de Isaac), Jó (Tb 2), Eclo 3 e 29 (esmola), Mt 6 e 25, Ap 8,3-4 e 21 (Tb 12 e 13), Jonas e Naum (Tb 14).
