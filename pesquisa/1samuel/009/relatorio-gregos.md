# Gregos e orientais: relatório de 1 Sm 9

3 achados em `achados-gregos.json`.

## O que entrou
- trecho 2, v. 7,8: Teodoreto de Ciro, Quaest. in I Reg., q. 16 (PG 80, 549): Teodoreto: a pergunta de Saul sobre o que levar ao homem de Deus mostra a suspeita de Saul, não a cobiça de Samuel. [`teodoreto-quaest-1reg-16-9.7-o-presente`, relevância 2]
- trecho 1, v. 9: Teodoreto de Ciro, Quaest. in I Reg., q. 17 (PG 80, 549): Teodoreto: o profeta é chamado vidente porque vê o futuro, não com os olhos do corpo, mas pela contemplação espiritual. [`teodoreto-quaest-1reg-17-9.9-o-vidente`, relevância 2]
- trecho 1, v. 2: Teodoreto de Ciro, Quaest. in I Reg., q. 24 (PG 80, 553): Teodoreto: o povo queria um rei guerreiro e admirava a estatura; por isso recebeu o maior de todos, e não o mais virtuoso. [`teodoreto-quaest-1reg-24-9.2-o-mais-alto`, relevância 2]

## Como se procurou
- Partiu-se de `base/` e do mapa `fontes/1samuel.md`. Corpus grego da PG digital («Ψηφιακή Πατρολογία», Univ. do Egeu; 911 textos de Crisóstomo, Cirilo de Alexandria, Nazianzeno, Nissa, Basílio, Atanásio, Clemente, Eusébio, Máximo, Macário, Anfilóquio) já baixado em `PRINC/pesquisa/cache/genesis/gregos/corpus4/`; varrido por script com 4-gramas das palavras da LXX de 1 Sm 6–10 (agrupados por proximidade) e por padrões de nomes e frases (sem acentos, sem espaços). Scripts em `~/.cache/taioe-cont-1sm6-10/gregos/` (`scan.py`, `lib.py`, `specs.py`, `final.py`).
- Web: busca por comentários patrísticos gregos a 1 Sm 6 e a 1 Sm 10,22 (Ancient Christian Commentary, sites gerais): nada de patrístico além do que o corpus já dava. Teodoreto vem do texto digital da PG 80 (colunas marcadas), tirado de `base/`.
- Os `original` foram conferidos letra a letra (sem acento, espaços e marcas) contra o texto de origem; só se corrigiram espaços de digitação no meio de palavras e se restauraram acentos perdidos nelas; `∆` virou `Δ`. Marcas de coluna e rodapé do projeto grego removidos.

## Quem não comenta (ou ficou de fora)
- Só Teodoreto comenta 1 Sm 9 no corpus grego varrido: **faltam autores** (3 achados, todos dele; a regra de um terço não se cumpre). Teodoreto, q. 15 («como chama Saul de bom?», a LXX diz «bom», o nosso texto «belo») ficou fora por girar no «ἀγαθός» da LXX; q. 17 (a coxa, 9,24) também fora (depende da palavra «κωλέα»).
- João Damasceno, *Sacra parallela*, só junta versículos (9,7-8 e 9,6), sem comentário; Cirilo, *Frag. in Reg.* põe um parágrafo do *Comm. Mt.* sobre a gratidão ao lado de 9,7 (princípio geral, sem o versículo). Nazianzeno, *Or.* 2: sem 9,21 nem 9,2.

## Autores novos
- Nenhum: todos já estão em `autores.json` (ids usados: `teodoreto`, `cirilo-alexandria`, `crisostomo`, `clemente-alexandria`, `nazianzeno`, `nissa`).
