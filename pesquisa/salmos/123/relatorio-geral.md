# Sl 123: relatório da pesquisa geral (Pesquisador A, 04/12/2026)

**10 excertos** em `achados-geral.json` (trecho 1; Sl 122 da Vulgata); relevância 3: 4, 2: 5, 1: 1. Autores: Santo Agostinho 2; São João Crisóstomo 2; Teodoreto de Ciro 1; Cassiodoro 1; Santo Hilário de Poitiers 1; São Roberto Belarmino 1; São Bruno, o Cartuxo 1; Bento XVI 1.

## O que entrou

| v. | autor e obra | tema |
|---|---|---|
| 1 | Santo Agostinho, *Comentários aos Salmos (Enarrationes in Psalmos)* (Sl 122 (Vulgata), nº 3) | Quem progride deve levantar os olhos a Deus e não olhar para si: só o desagrado de si mesmo abre o lugar para o agrado de Deus, e quem se encara com verdade deixa de esconder os próprios pecados. |
| 1-2 | São Bruno, o Cartuxo, *Exposição dos Salmos (Expositio in Psalmos)* (Sl 122 (Vulgata), vv. 1-2) | O servo olha a mão do senhor para obedecer ao primeiro aceno; assim os olhos interiores do orante estão atentos à vontade de Deus até que ele tenha piedade. |
| 2 | São João Crisóstomo, *Exposição dos Salmos (Expositiones in Psalmos)* (Sl 122 (LXX), vv. 2-3) | Os servos não esperam um salário, mas uma misericórdia: quem reza deve permanecer, receba ou não receba, e entregar-se só a Deus. |
| 2 | Teodoreto de Ciro, *Interpretação dos Salmos (Interpretatio in Psalmos)* (Sl 122 (LXX), v. 2) | A serva é mencionada para mostrar maior intensidade: vive junto da senhora e espera o seu favor; assim a esperança em Deus não tem prazo, dura até a compaixão. |
| 2 | Cassiodoro, *Exposição dos Salmos (Expositio Psalmorum)* (Sl 122 (Vulgata), v. 2) | A mão do senhor dá o sustento e dá o castigo; o cristão olha para Deus tanto na necessidade quanto na correção. |
| 2 | Santo Hilário de Poitiers, *Tratado sobre os Salmos (Tractatus super Psalmos)* (Sl 122 (Vulgata), nº 6) | A «mão» do senhor são as obras: o servo fiel olha para o que Deus faz e quer; o servo do pecado tem os olhos presos nas obras do mal. |
| 2 | São Roberto Belarmino, *Explicação dos Salmos (Explanatio in Psalmos)* (Sl 122 (Vulgata), v. 2-3) | Os açoites de Deus incluem as tentações ocultas, os temores e as tristezas de todos; por isso se olha para ele sem interrupção, até a pátria. |
| 3-4 | Santo Agostinho, *Comentários aos Salmos (Enarrationes in Psalmos)* (Sl 122 (Vulgata), nº 9) | O felizardo insulta o crente porque tem o que vê; o crente suporta, porque Cristo ressuscitado lhe garantiu o que dará, e mantém os olhos em Deus até que ele tenha piedade. |
| 3-4 | Bento XVI, *Catequese sobre os Salmos e cânticos das Vésperas, audiência geral de 15 de junho de 2005 (Salmo 122[123])* (Audiência geral de 15/06/2005, nº 3) | Na Bíblia, estar saciado de alimento e de anos é bênção; o salmo conhece a saciedade contrária, a de humilhações, e a entrega ao Senhor. |
| 4 | São João Crisóstomo, *Exposição dos Salmos (Expositiones in Psalmos)* (Sl 122 (LXX), vv. 4-5) | Nada é pior que a soberba; por isso Deus põe freios na alma, e quem recebe a tentação e a doença como remédio alcança alívio maior. |

## Como se procurou

- Lidos o `BASE.md` e o `base/` do salmo (Agostinho, Hilário, Cassiodoro, Crisóstomo, Teodoreto, Belarmino, Bruno, o Cartuxo; Bruno de Segni, Lombardo, Haimo e as glosas curtas só conferidos).
- Cada `original` foi cortado por script do arquivo-fonte (começo e fim do trecho), sem retoque além de tirar os números de coluna e de página e as variantes de edição entre parênteses; assim bate letra a letra. Tradução nossa, do original, sem mesóclise.
- Fora do `base/`: a catequese de Bento XVI de 15/06/2005 veio de vatican.va (HTML italiano, `a/b20050615.txt`; citação curta, 1 frase). A busca na web (WebSearch) por Padres e santos que comentem «como os olhos dos servos» (Bernardo, Gregório Magno, Cassiano, Isidoro, Francisco de Sales, Teresa, Teresinha, João da Cruz) não achou nada utilizável: só traduções da Bíblia e sermões modernos.
- Conferido com `dup.py`: nenhum excerto repete outro de `pesquisa/salmos/*/achados-*.json` nem de `conteudo/`.

## O que não existe / ficou de fora

João Paulo II não tem catequese sobre este salmo (Bento XVI tem uma, a de 15/06/2005); o Catecismo não o cita. Escrivá: a única pista (*Em diálogo com o Senhor*, 86) só cita o salmo, sem comentá-lo, e ficou de fora. Teodoreto, Atanásio e Bruno de Segni têm glosas curtas. Dídimo, Hesíquio e Eutímio: sem fonte aberta cortável (ver `BASE.md`). Pedro Lombardo, Haimo, pseudo-Beda e pseudo-Jerônimo só resumem.

## Para outros salmos

- Agostinho, En. in Ps 122, § 5 (servo e serva: o povo é servo, a Igreja é serva, e Cristo é «virtude e sabedoria de Deus», senhor e senhora) e § 6 (Adão açoitado, a vida inteira como pancada): em `base/`, não usados por serem alegoria ou gramática do açoite.
- Crisóstomo, Sl 122 (LXX), nº 1: o salmo lido como oração dos exilados na Babilônia («o ganho do cativeiro»): serve para os outros cânticos das subidas.
- Bento XVI, audiência de 15/06/2005, nº 4, cita Ambrósio, *De virginitate* 99 («Cristo é tudo para nós»), em italiano: o latim de Ambrósio pode ser achado para um capítulo sobre Cristo médico e fonte.
