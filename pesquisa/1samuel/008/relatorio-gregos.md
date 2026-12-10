# Gregos e orientais: relatório de 1 Sm 8

7 achados em `achados-gregos.json`.

## O que entrou
- trecho 1, v. 1,2,3: Teodoreto de Ciro, Quaest. in I Reg., q. 13 (PG 80, 548): Teodoreto: os filhos de Samuel só são acusados de suborno, e o pai, que morava longe, nem o sabia; por isso não foi castigado como Heli. [`teodoreto-quaest-1reg-13-8.1-3-os-filhos`, relevância 2]
- trecho 1, v. 6,7: Teodoreto de Ciro, Quaest. in I Reg., q. 14 (PG 80, 548): Teodoreto: o povo, ao pedir um rei, contraria a Lei, porque o próprio Deus já era o seu Deus e o seu rei, e o profeta era apenas servidor. [`teodoreto-quaest-1reg-14-8.6-a-aflicao`, relevância 3]
- trecho 1, v. 4,5,6,7,22: São Cirilo de Alexandria, Hom. pasc. 17, 4 (PG 77, 784–785): Cirilo de Alexandria: ao rejeitar o reinado de Deus, Israel recebeu Saul como rei dado em ira, segundo Os 13,11. [`cirilo-hom-pasc-17-8.5-22-rei-na-ira`, relevância 3]
- trecho 1, v. 5,7: São Cirilo de Alexandria, Quod unus sit Christus (PG 75, 1253–1361): Cirilo de Alexandria: o desprezo pelo profeta Samuel é desprezo pelo próprio Deus, que reinava sobre Israel por meio dos profetas. [`cirilo-quod-unus-8.7-desprezo-de-deus`, relevância 2]
- trecho 1, v. 7: São Cirilo de Alexandria, Comm. in Io., sobre Jo 16,2-3 (texto digital da «Ψηφιακή Πατρολογία» (Univ. do Egeu), segundo a ed. de P. E. Pusey (Oxford, 1872)): Cirilo de Alexandria: o que Deus disse a Samuel vale para os apóstolos e os pastores: quem os desonra desonra aquele que os enviou. [`cirilo-in-jo-16-8.7-quem-despreza-o-enviado`, relevância 2]
- trecho 1, v. 1,3,5,6,7: São João Crisóstomo, Ad Stagirium III (PG 47, 478–479): Crisóstomo: os filhos que o desonram e o povo que lhe pede um rei afligem Samuel; Deus o consola, e ele continua a rezar por quem o rejeitou. [`crisostomo-ad-stagirium-3-8.7-a-dor-de-samuel`, relevância 3]
- trecho 2, v. 11,12,13: Clemente de Alexandria, Paed. III, 4, 27 (GCS 12 (Stählin)): Clemente de Alexandria: o Verbo, por Samuel, em vez de um Senhor amigo dos homens, anuncia ao povo um tirano luxuoso que usará o direito de guerra. [`clemente-paed-3-27-8.13-o-tirano`, relevância 1]

## Como se procurou
- Partiu-se de `base/` e do mapa `fontes/1samuel.md`. Corpus grego da PG digital («Ψηφιακή Πατρολογία», Univ. do Egeu; 911 textos de Crisóstomo, Cirilo de Alexandria, Nazianzeno, Nissa, Basílio, Atanásio, Clemente, Eusébio, Máximo, Macário, Anfilóquio) já baixado em `PRINC/pesquisa/cache/genesis/gregos/corpus4/`; varrido por script com 4-gramas das palavras da LXX de 1 Sm 6–10 (agrupados por proximidade) e por padrões de nomes e frases (sem acentos, sem espaços). Scripts em `~/.cache/taioe-cont-1sm6-10/gregos/` (`scan.py`, `lib.py`, `specs.py`, `final.py`).
- Web: busca por comentários patrísticos gregos a 1 Sm 6 e a 1 Sm 10,22 (Ancient Christian Commentary, sites gerais): nada de patrístico além do que o corpus já dava. Teodoreto vem do texto digital da PG 80 (colunas marcadas), tirado de `base/`.
- Os `original` foram conferidos letra a letra (sem acento, espaços e marcas) contra o texto de origem; só se corrigiram espaços de digitação no meio de palavras e se restauraram acentos perdidos nelas; `∆` virou `Δ`. Marcas de coluna e rodapé do projeto grego removidos.

## Quem não comenta (ou ficou de fora)
- Orígenes, fragmento 12 (catena): «Saul traz a figura do espírito mau, tendo Israel dito: não temos rei»; 2 linhas, alegoria; não usado (nota para o principal).
- Cirilo, *In XII proph.* sobre Os 13,10-11 (PG 71, 261) e *Frag. in Reg.* repetem o mesmo argumento da *Hom. pasc.* 17 (Israel sacode o jugo do reinado de Deus); usei só a homilia.
- Efrém (Assemani) e Procópio: não usados (ver 1 Sm 6). Afraates, *Dem.* 23 (siríaco): lista dos juízes, sem comentário.
- 8,16 (bois/jovens): nada usado.

## Autores novos
- Nenhum: todos já estão em `autores.json` (ids usados: `teodoreto`, `cirilo-alexandria`, `crisostomo`, `clemente-alexandria`, `nazianzeno`, `nissa`).
