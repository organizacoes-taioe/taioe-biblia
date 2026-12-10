# Gregos e orientais: relatório de 1 Sm 10

6 achados em `achados-gregos.json`.

## O que entrou
- trecho 1, v. 1: Teodoreto de Ciro, Quaest. in I Reg., q. 18 (PG 80, 549–552): Teodoreto: Samuel beija Saul depois de ungi-lo para comunicar-lhe a graça que havia nele, como o Senhor soprou sobre os apóstolos. [`teodoreto-quaest-1reg-18-10.1-o-beijo`, relevância 2]
- trecho 2, v. 10,11,12,13: Teodoreto de Ciro, Quaest. in I Reg., q. 21 (PG 80, 552): Teodoreto: Saul não recebeu a profecia como dom permanente, mas como sinal do dom espiritual naquele momento, como os setenta anciãos de Moisés. [`teodoreto-quaest-1reg-21-10.13-terminou-de-profetizar`, relevância 3]
- trecho 3, v. 20,21,22,23,24: Teodoreto de Ciro, Quaest. in I Reg., q. 22 (PG 80, 552–553): Teodoreto: Samuel faz lançar sortes para que ninguém atribua a escolha a favor humano; Saul tenta esconder-se porque vê o poder maior que o seu valor. [`teodoreto-quaest-1reg-22-10.20-24-as-sortes`, relevância 3]
- trecho 2, v. 10,11,12: São Gregório Nazianzeno, Or. 2, 8 (PG 35, 417): Gregório Nazianzeno: usa o provérbio «Também Saul entre os profetas?» contra os que se fazem mestres sem formação nem vocação. [`nazianzeno-or-2-8-10.11-saul-entre-os-profetas`, relevância 2]
- trecho 3, v. 22: São Gregório Nazianzeno, Or. 2, 111 (PG 35, 509): Gregório Nazianzeno, ordenado contra a vontade, lembra Saul escondido entre as bagagens: recusar o chamado também é desobediência. [`nazianzeno-or-2-111-10.22-saul-nas-bagagens`, relevância 3]
- trecho 2, v. 10,11,12: São Gregório de Nissa, C. Eun. III, 1, 91 (GNO II (Jaeger)): Gregório de Nissa: Saul, irado contra os profetas, é vencido pela graça e profetiza com eles; o espírito quis corrigir por meio dele o apóstata. [`nissa-c-eun-3-1-91-10.11-saul-entre-os-profetas`, relevância 2]

## Como se procurou
- Partiu-se de `base/` e do mapa `fontes/1samuel.md`. Corpus grego da PG digital («Ψηφιακή Πατρολογία», Univ. do Egeu; 911 textos de Crisóstomo, Cirilo de Alexandria, Nazianzeno, Nissa, Basílio, Atanásio, Clemente, Eusébio, Máximo, Macário, Anfilóquio) já baixado em `PRINC/pesquisa/cache/genesis/gregos/corpus4/`; varrido por script com 4-gramas das palavras da LXX de 1 Sm 6–10 (agrupados por proximidade) e por padrões de nomes e frases (sem acentos, sem espaços). Scripts em `~/.cache/taioe-cont-1sm6-10/gregos/` (`scan.py`, `lib.py`, `specs.py`, `final.py`).
- Web: busca por comentários patrísticos gregos a 1 Sm 6 e a 1 Sm 10,22 (Ancient Christian Commentary, sites gerais): nada de patrístico além do que o corpus já dava. Teodoreto vem do texto digital da PG 80 (colunas marcadas), tirado de `base/`.
- Os `original` foram conferidos letra a letra (sem acento, espaços e marcas) contra o texto de origem; só se corrigiram espaços de digitação no meio de palavras e se restauraram acentos perdidos nelas; `∆` virou `Δ`. Marcas de coluna e rodapé do projeto grego removidos.

## Quem não comenta (ou ficou de fora)
- Teodoreto, q. 19 (os sinais de 10,2-6) e q. 20 («Deus lhe mudou o coração»: Saul, rústico, recebeu pensamento de rei) ficaram fora só para não passar de um terço do capítulo; são boas reservas (relevância 2).
- Cirilo, *Comm. Jo.* (sobre Jo 7,39): cita 10,6 («o Espírito do Senhor se apoderará de ti… outro homem») como prova de que os santos eram portadores do Espírito; frase de passagem, não usada. Cirilo, *In XII proph.* e *Exp. in Ps.*: citam «Também Saul…?» só de passagem.
- Basílio, Atanásio, Máximo: nada achado. Efrém (Assemani): lê 10,9 e 10,22 em chave judaica/cristológica, OCR ruim; não usado.

## Autores novos
- Nenhum: todos já estão em `autores.json` (ids usados: `teodoreto`, `cirilo-alexandria`, `crisostomo`, `clemente-alexandria`, `nazianzeno`, `nissa`).
