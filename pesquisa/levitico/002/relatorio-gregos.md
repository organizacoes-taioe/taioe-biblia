# Lv 2: relatório do grupo gregos

## O que entrou (6 achados)

- `cirilo-adoracao-lv2-11-13-fermento-mel-sal`: São Cirilo de Alexandria, Sobre a adoração e o culto em espírito e verdade, livro XV (PG 68, 957) (trecho 2; rel. 2): O fermento e o mel, que figuram tanto o mal como o bem, podem ser dom e primícia, mas não sobem ao altar em aroma agradável.
- `cirilo-adoracao-lv2-1-oferta-do-pobre-alma`: São Cirilo de Alexandria, Sobre a adoração e o culto em espírito e verdade, livro XVI (PG 68, 1021–1024) (trecho 1; rel. 3): A oblação de flor de farinha é a de quem não tem notoriedade: Deus chama «alma» quem a oferece e não faz acepção de pessoas, nem pesa a grandeza do dom.
- `cirilo-glaphyra-lv2-14-primicias-cristo`: São Cirilo de Alexandria, Glafiras sobre o Levítico, livro do Levítico, I, 1 (PG 69, 540–544) (trecho 3; rel. 3): As espigas tostadas das primícias figuram Cristo: grão de trigo morto e multiplicado, primícia dos que adormeceram, alimento e pão descido do céu.
- `teodoreto-questoes-lv-i-fermento-mel-sal`: Teodoreto de Ciro, Questões sobre o Levítico, I, pergunta I (trecho 2; rel. 2): Teodoreto: o fermento é a malícia envelhecida, o mel é o prazer, e o sal é o discernimento que faltou ao sacrifício de Caim.
- `efrem-explanatio-lv2-11-13-mel-e-sal-caridade`: Santo Efrém, o Sírio (atribuído), Comentário ao Levítico, sobre Lv 2,11-13 (trecho 2; rel. 3): Efrém: o mel não se oferece porque não se salga, porque as abelhas pousam em cadáveres e porque figura os prazeres vãos; o sal ensina a temperar as ações com a caridade, que torna imortal o que é mortal.
- `efrem-explanatio-lv2-14-16-primicias-e-incenso`: Santo Efrém, o Sírio (atribuído), Comentário ao Levítico, sobre Lv 2,14-16 (trecho 3; rel. 2): Efrém: o feixe das primícias é Cristo, primícia dos que morrem; o incenso sobre ele figura a divindade unida à humanidade, sem divisão, na oferta da morte.

## Como se procurou
- Base: `base/` do capítulo (Cirilo, *De adoratione* e *Glaphyra*; Teodoreto, *Quaestiones*; escólios gregos de Orígenes; Procópio; Efrém em latim) e o mapa `pesquisa/fontes/levitico.md`.
- Texto grego lido por inteiro: *Selecta* e *Adnotationes in Leviticum* e *Homiliae in Leviticum* (fragmento grego) de Orígenes; Crisóstomo, *In Hebraeos* (inteira); Eusébio, *Demonstratio evangelica* I, 3 e I, 10, e *Comm. in Psalmos* (Sl 68); Pseudo-Justino, *Quaestiones et responsiones ad orthodoxos*; Cirilo, *De adoratione* (inteira, em `ca.txt`) e a *Hom.* 12 (Apresentação).
- Varredura por frases da LXX (fermento e mel, sal da aliança, rolas, mão sobre a cabeça, sacerdote ungido, um quinto, confissão, fora do acampamento, sangue sete vezes…) em Atanásio, Basílio, Clemente de Alexandria, Cirilo de Jerusalém, Eusébio, Nazianzeno, Nissa, Ireneu, Justino, Máximo, Damasceno, Orígenes, Hipólito, Crisóstomo (todas as ~400 obras) e Cirilo de Alexandria (todas as obras), no khazarzar (texto digital da PG; scripts e saída em `~/.cache/taioe-cont-lv1-5/gregos/`).
- Não se conferiu a coluna da PG na imagem; as colunas citadas vêm dos marcadores do texto digital. Palavras partidas ou coladas pelo texto digital foram corrigidas à mão (anotado na `edicao` só quando muda o sentido).
- Já publicado e por isso evitado: Crisóstomo, *In Hebr.* 33, 2 («Os corpos dos animais… fora do acampamento») está em `conteudo/exodo/029.json`; usei outro trecho da mesma homilia (33, 3–4).

## Quem não comenta ou só de passagem
- Orígenes grego: nada de Lv 2 nos escólios; as homilias (latim de Rufino) ficam com os latinos.
- Crisóstomo, Basílio, Atanásio, Clemente: nenhuma passagem sobre fermento, mel, sal ou primícias do Levítico localizada na varredura.
- Procópio de Gaza: o escólio ao Lv 2 repete Cirilo e Teodoreto (e acrescenta, em latim de Clauser, a leitura do forno e da chapa como provação pelo fogo, de autor não identificado); não citado.
- Ireneu, *Adv. haer.* IV, 17-18: sobre a oblação pura (Ml 1,11), mas sem ligação direta com o Lv 2; só em latim, OCR com aparato; não usado.

## Observações
- Capítulo fraco em grego: Cirilo (3 de 6) passa de um terço; o motivo é que Orígenes grego, Crisóstomo e os demais não comentam Lv 2. Teodoreto: citação curta.
- Efrém: tradução latina de Assemani (1737), pelo OCR do archive.org com «s longo» e colunas misturadas; o latim foi refeito à mão a partir do OCR e **não foi conferido na imagem**; as páginas do volume são estimadas. Texto resumido de Assemani, sem os versículos.

## Autores novos
Nenhum: todos já estão em `ferramentas/autores.json` (Orígenes, Eusébio, Cirilo de Alexandria, Teodoreto, Crisóstomo, Efrém atribuído, Pseudo-Justino).

## Para o `proximos.md` (outros capítulos do Levítico)
- Lv 8: Cirilo de Jerusalém, *Catequese* 18, 24 (a palavra «ekklesiason», Lv 8,3).
- Lv 10 e 21: Crisóstomo, *De sacerdotio* VI-VII (Nadab e Abiú; os que se apossam do sacerdócio); Orígenes, *Exhortatio ad martyrium* 30 (os defeitos dos sacerdotes, Lv 21).
- Lv 13-14: Orígenes, *Selecta* (a lepra como figura da alma; o passarinho e a água viva); Crisóstomo, *In Matthaeum* e *In centurionem* (o leproso mostrar-se ao sacerdote; o sacerdote entra na casa).
- Lv 16: Atanásio, *De sabbatis et circumcisione* (o dia da expiação); Orígenes, *Contra Celsum* VI (o bode de Azazel); Cirilo, *Glaphyra* (os dois bodes) e *Hom. pasch.*
- Lv 18: Basílio, *Ep.* 160 (Lv 18,18, a irmã da esposa).
- Cirilo, *Homilias pascais* (PG 77, 436): fermento velho e mel como prazer (Lv 2,11); (PG 77, 441): o sacrifício de comunhão de Êx 24,5 com novilhinhos.
- Cirilo, *Comm. in Lucam* (a varredura achou «rolas» nele; a conferir): Lc 2,24, as rolas, ligadas a Lv 12,8.
