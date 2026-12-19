# Neemias: mapa das fontes (pré-pesquisa de 2026-12-19)

Mapa de Neemias (13 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `neemias-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/neemias/relatorios/`.

- **Onde estão os textos**: `neemias/<ccc>/base/<autor>-<obra>.md`; índice `neemias/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/ne-{lat,gregos,ori,mod}-*.py`. Módulos: `_neemias_comum.py` (Nova Vulgata `nehemiae`,
  LXX `2Esdr` 11–23 renumerada como Ne 1–13, `KW_LAT` dos 13, gravação; o `baixar` reusa os caches de Esdras, Crônicas, Reis e
  Samuel), `ne-lat-comum.py`, `_neemias_gregos.py` e `_neemias_mod_passagens.py`. `ne-gregos-relatorio.py` fecha o grupo grego.
  Refazer tudo: `ne-tudo.py` (não rodado inteiro; num cache limpo, antes o `esd-tudo.py`).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **Paralelos**: Ne 7,6-72 ≈ Esd 2 (base de lá); Ne 8,1-12 ≈ 1 Esdr 9,37-55 (Esdras A, só pista); Ne 9 relê Gn–Js e os Salmos
  históricos; Ne 11 ≈ 1 Cr 9; Ne 13 com Dt 23 e Esd 9–10; Ne 2,1 nas setenta semanas de Dn 9 (Eusébio). Is, Jr, Dn, Ml, 2 Mac
  ainda sem pasta (os `_pistas-*-paralelos.md`).

## 1. Numeração

Nova Vulgata = hebraico (Ne 3 com 38 vv., 4 com 17, 10 com 40). A Vulgata antiga («II Esdrae») difere: NV 3,33-38 = Vg 4,1-6;
NV 4,1-17 = Vg 4,7-23; NV 10,1 = Vg 9,38. **Os latinos antigos citam e se dividem pela Vg**: a Glosa, Lápide e Caetano estão
cortados pelos capítulos da Vg (a nota de cada arquivo avisa); o `_neemias_mod_passagens.py` já converte as remissões. LXX:
Ἔσδρας Β 11–23 (Esd + Ne num livro só). Esdras A (Vg «III Esdrae») 9,37-55 ≈ Ne 7,72–8,13: só pista (a Suma o cita duas vezes).

## 2. Quantos textos por capítulo

178 textos (~74 gregos e orientais), contados em `base/` (sem os `_ausentes`/`_pistas`).

| Ne | textos | orient. | Ne | textos | orient. |
|---|---|---|---|---|---|
| 1 | 18 | 8 | 8 | 17 | 7 |
| 2 | 15 | 6 | 9 | 15 | 7 |
| 3 | 14 | 6 | 10 | 15 | 7 |
| 4 | 13 | 5 | 11 | 8 | 3 |
| 5 | 17 | 7 | 12 | 11 | 5 |
| 6 | 12 | 4 | 13 | 13 | 6 |
| 7 | 10 | 3 | | | |

Comentário corrido em todos os 13: Beda (*In Ezram et Neemiam*, l. III), Glosa, Lápide, Caetano e Dionísio. Mais fracos: 11
(listas; sem Comestor nem modernos), 7, 12, 10 (Glosa 8 linhas; Caetano só a partir de Vg 10,28). Os gregos e siríacos são todos
**passagens** achadas por palavra-chave/LXX (nenhum Padre grego comentou Neemias): falsos positivos prováveis.

## 3. Latinos (`ne-lat-*`)

- **Beda**, *In Ezram et Neemiam* l. III (PL 91, Corpus 8457), caput XV–XXXVII: o comentário principal (alegórico: a cidade e o
  muro = a Igreja). Mapa fixo caput→capítulo; Ne 6/7, 7/8, 11/12 e 12/13 cortados por DP (aproximado).
- **Glossa ordinaria**, *Liber II Esdrae* (PL 113, Corpus 8962): corte exato pelos 13 CAPUT (Vg). Curtos: 10, 11, 6, 9.
- **Lápide**, *Commentaria in Nehemiam* (Lyon t. II, OCR no cache de 1samuel): 13 caps. pelas SYNOPSIS (o 5 pelo «CAPUT QUINTUM»);
  o cap. 1 leva o *Argumentum*, que o `esd-lat-lapide.py` também pôs em Esd 10 (corrigir o recorte de lá quando for refeito).
- **Caetano** 1533, *In librum Nehemiae* (OCR gótico ruim): 13 caps.; Ne 3 e 10 curtos.
- **Dionísio Cartuxo**, *Enarratio in Nehemiam* (ed. 1551, cache de Esdras): Ne 3–13 pelos marcadores «Expositio cap. N»; Ne 1/2 por
  DP. Curtos: 7, 11, 10.
- **Comestor**, *Historia scholastica* CAP. VI–X: narrativa, por DP; sem Ne 10 e 11; o CAP. VIII («De inventione ignis», 2 Mac 1)
  cai em Ne 7/8 e não é de Neemias.
- Só pistas: Ruperto (Ne 1 e 4) e Rábano (*In Paralip.*, Ne 3) pelas remissões de Migne. Sem nada sobre Neemias: Isidoro,
  Pseudo-Jerônimo. Sem script: Rábano, Hugo, Angelomo, Alcuíno, Ruperto, Pseudo-Beda, Aurora, Lira (fora do Corpus).

## 4. Gregos e orientais (`ne-gregos-*`, `ne-ori-*`)

68 arquivos, todos passagens: Eusébio (*Demonstratio* VIII e *Eclogae*: Neemias copeiro e o 20.º ano de Artaxerxes, Ne 2,1, como
início das setenta semanas), Cirilo (*In XII proph.*: o «segundo livro de Esdras» sobre Sanabalat e Tobias, Ne 4), Crisóstomo
(*Adv. Judaeos*: o muro sob Artaxerxes), Orígenes e Atanásio (listas do cânon, de máquina), Pseudo-Atanásio *Synopsis* (frases
mapeadas à mão), Teodoreto (1 trecho, Ne 8). Catenas, Procópio e Efrém: nada. Siríaco (Peshitta ETCBC `Nehemia.txt`): 0 arquivos,
só pistas de 1–2 versículos. Os arquivos ancorados só em «Esdras» podem ser de Esd e não de Ne (a nota avisa).

## 5. Passagens e modernos (`ne-mod-*`)

Agostinho 4 arquivos (1, 4, 5, 10); Ambrósio 2 (o *De Tobia* sobre a usura, Ne 5, é o bom); Gregório 1; Jerônimo 5 (ruído dos
comentários a Ageu, Zacarias, Isaías; o Prólogo da Vulgata não varrido); Padres latinos 5; Medievais 11 (1–10 e 13, ruído em 2, 3,
7); Bernardo 3 (5, 8, 9); `padres-sobre-neemias-o-livro-e-a-pessoa.md` em Ne 1 (29 trechos de 19 obras). Catena aurea e Suma: nada
de Neemias (a Suma só cita «III Esdr.», pista em Ne 8). Escrivá: Ne 1,6 (*Em diálogo com o Senhor*, n. 46), pista. Liturgia: Ne 2,1-8
e 8,1-12 (26.ª semana do Tempo Comum, ano ímpar), Ne 8,2-10 (3.º domingo do Tempo Comum, ano C). Não varridos: Papas, santos
modernos, Catecismo.
