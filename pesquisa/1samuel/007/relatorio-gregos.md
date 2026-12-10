# Gregos e orientais: relatório de 1 Sm 7

4 achados em `achados-gregos.json`.

## O que entrou
- trecho 1, v. 1: Teodoreto de Ciro, Quaest. in I Reg., q. 11 (PG 80, 545): Teodoreto: enquanto os de Bet-Sames, assustados, expulsam a arca, Abinadab a acolhe com presteza e a sua casa fica cheia de bênção. [`teodoreto-quaest-1reg-11-7.1-abinadab`, relevância 1]
- trecho 2, v. 6,8,9,10: São Cirilo de Alexandria, Hom. pasc. 18, 3 (PG 77, 812–813): Cirilo de Alexandria: em Masfa, Israel venceu sem exército, por jejum e oração; Deus trovejou contra os filisteus. [`cirilo-hom-pasc-18-7.6-10-jejum-e-oracao`, relevância 3]
- trecho 2, v. 9: São Cirilo de Alexandria, Hom. pasc. 18, 4 (PG 77, 816): Cirilo de Alexandria: o cordeiro de leite que Samuel oferece é figura de Cristo, o Cordeiro de Deus, cujo sangue nos salvou. [`cirilo-hom-pasc-18-7.9-o-cordeiro`, relevância 2]
- trecho 2, v. 9,17: Teodoreto de Ciro, Quaest. in I Reg., q. 12 (PG 80, 548): Teodoreto: Samuel pôde construir um altar porque o templo ainda não existia; Deus limitou o culto a um só lugar por causa da inclinação do povo à impiedade. [`teodoreto-quaest-1reg-12-7.17-o-altar-de-samuel`, relevância 2]

## Como se procurou
- Partiu-se de `base/` e do mapa `fontes/1samuel.md`. Corpus grego da PG digital («Ψηφιακή Πατρολογία», Univ. do Egeu; 911 textos de Crisóstomo, Cirilo de Alexandria, Nazianzeno, Nissa, Basílio, Atanásio, Clemente, Eusébio, Máximo, Macário, Anfilóquio) já baixado em `PRINC/pesquisa/cache/genesis/gregos/corpus4/`; varrido por script com 4-gramas das palavras da LXX de 1 Sm 6–10 (agrupados por proximidade) e por padrões de nomes e frases (sem acentos, sem espaços). Scripts em `~/.cache/taioe-cont-1sm6-10/gregos/` (`scan.py`, `lib.py`, `specs.py`, `final.py`).
- Web: busca por comentários patrísticos gregos a 1 Sm 6 e a 1 Sm 10,22 (Ancient Christian Commentary, sites gerais): nada de patrístico além do que o corpus já dava. Teodoreto vem do texto digital da PG 80 (colunas marcadas), tirado de `base/`.
- Os `original` foram conferidos letra a letra (sem acento, espaços e marcas) contra o texto de origem; só se corrigiram espaços de digitação no meio de palavras e se restauraram acentos perdidos nelas; `∆` virou `Δ`. Marcas de coluna e rodapé do projeto grego removidos.

## Quem não comenta (ou ficou de fora)
- Orígenes, Basílio, Nissa, Nazianzeno, Atanásio: nada de próprio sobre 7,1-17 achado. Cirilo, *Hom. pasc.* 18, §3, também trata a água derramada em Masfa (7,6) como figura da encarnação do Verbo (alegoria peça por peça; deixei de fora). Cirilo, *Frag. in Reg.* (PG 69, 680) repete o cordeiro de 7,9 em duas linhas (não usado: o trecho da homilia é melhor).
- Ebenézer (7,12) e a Pedra do Socorro: nenhum Padre grego varrido cita o versículo.

## Autores novos
- Nenhum: todos já estão em `autores.json` (ids usados: `teodoreto`, `cirilo-alexandria`, `crisostomo`, `clemente-alexandria`, `nazianzeno`, `nissa`).
