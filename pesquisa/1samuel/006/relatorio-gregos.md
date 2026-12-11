# Gregos e orientais: relatório de 1 Sm 6

3 achados em `achados-gregos.json`.

## O que entrou
- trecho 1, v. 2,3,4,5,6,7: Teodoreto de Ciro, Quaest. in I Reg., q. 10 (PG 80, 541–545): Teodoreto: os sacerdotes dos filisteus, lembrando o faraó, aconselham devolver a arca, e propõem uma prova para saber se o golpe vem mesmo de Deus. [`teodoreto-quaest-1reg-10-6.2-9-conselho-dos-sacerdotes`, relevância 2]
- trecho 1, v. 7,8,9,10,11,12: Teodoreto de Ciro, Quaest. in I Reg., q. 10 (PG 80, 541–545): Teodoreto: as vacas, contra o instinto, desprezam os bezerros e vão direto à terra de Israel, e assim os próprios filisteus têm a prova de que o golpe vinha de Deus. [`teodoreto-quaest-1reg-10-6.10-12-as-vacas`, relevância 3]
- trecho 1, v. 6: São João Crisóstomo, Hom. 8 in Matth., 2 (PG 57, 84): Crisóstomo: os filisteus feridos lembram o faraó e põem a zombaria de Deus contra o Egito entre as provas do seu poder e da sua grandeza. [`crisostomo-in-mt-hom-8-6.6-farao-e-ascalon`, relevância 2]

## Como se procurou
- Partiu-se de `base/` e do mapa `fontes/1samuel.md`. Corpus grego da PG digital («Ψηφιακή Πατρολογία», Univ. do Egeu; 911 textos de Crisóstomo, Cirilo de Alexandria, Nazianzeno, Nissa, Basílio, Atanásio, Clemente, Eusébio, Máximo, Macário, Anfilóquio) já baixado em `PRINC/pesquisa/cache/genesis/gregos/corpus4/`; varrido por script com 4-gramas das palavras da LXX de 1 Sm 6–10 (agrupados por proximidade) e por padrões de nomes e frases (sem acentos, sem espaços). Scripts em `~/.cache/taioe-cont-1sm6-10/gregos/` (`scan.py`, `lib.py`, `specs.py`, `final.py`).
- Web: busca por comentários patrísticos gregos a 1 Sm 6 e a 1 Sm 10,22 (Ancient Christian Commentary, sites gerais): nada de patrístico além do que o corpus já dava. Teodoreto vem do texto digital da PG 80 (colunas marcadas), tirado de `base/`.
- Os `original` foram conferidos letra a letra (sem acento, espaços e marcas) contra o texto de origem; só se corrigiram espaços de digitação no meio de palavras e se restauraram acentos perdidos nelas; `∆` virou `Δ`. Marcas de coluna e rodapé do projeto grego removidos.

## Quem não comenta (ou ficou de fora)
- Teodoreto, q. 11 (Bet-Sames): fora, porque gira nos «filhos de Jeconias» da LXX (6,19); só a frase final, sobre Abinadab, foi para 1 Sm 7,1.
- Procópio: copia Teodoreto (catena), sem texto próprio. Efrém (Assemani, latim): comentário de tipo ocidental, com OCR ruim e alegoria anti-judaica; não usado. Afraates, *Dem.* 14 e 23 (siríaco): só pista, sem tradução confiável.
- Não achei, no corpus grego varrido, Crisóstomo, Cirilo, Nissa ou Nazianzeno comentando as vacas (6,12), a alegria dos ceifeiros ou o castigo de Bet-Sames (6,19-20) com o texto do versículo.

## Autores novos
- Nenhum: todos já estão em `autores.json` (ids usados: `teodoreto`, `cirilo-alexandria`, `crisostomo`, `clemente-alexandria`, `nazianzeno`, `nissa`).
