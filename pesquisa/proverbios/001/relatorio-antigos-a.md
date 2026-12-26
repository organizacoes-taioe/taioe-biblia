# Pr 1: relatório do grupo antigos-a (gregos, orientais e latinos até o séc. XII)

Arquivo: `001/achados-antigos-a.json`: **15 achados** (trecho 1: 5; trecho 2: 3; trecho 3: 7).

## O que entrou (uma linha cada)
- Basílio, Hom. 12 (1,1): o que é um provérbio: palavra útil que encobre um sentido mais fundo (relev. 3).
- Basílio, Hom. 12 (1,2): a disciplina dói e limpa; os justos pedem só que venha sem ira (3).
- Basílio, Hom. 12 (1,3): a justiça humana e a justiça do céu, que é Cristo (3).
- Cirilo de Alexandria, Doze Profetas, sobre Os 14,10 (1,6): entender a parábola e o enigma exige a luz que Cristo faz descer (2).
- Basílio, Hom. 12 (1,7): o temor purifica a alma e prende os membros ao mal como cravos; o perfume em vaso sujo (3).
- Beda, Hom. sobre Lc 2,42 (1,8-9): Jesus menino ouve os mestres; escutar o pai e guardar a lei da mãe, a Igreja (2).
- Clemente de Alexandria, Pedagogo I,10 (1,10-12): o convite dos pecadores prefigura também a paixão do Senhor (2).
- Bernardo, Sermões sobre o Cântico 52,4 (1,17): a alma elevada em oração voa acima dos laços (2).
- Pascásio Radberto, Exposição de Mateus (1,20-21): a Sabedoria que clama nas praças é o Verbo, que fala por João Batista (2).
- Ruperto de Deutz, De glorificatione Trinitatis I,17 (1,23): derramar o espírito é o sopro do Cristo ressuscitado (3).
- Eusébio de Cesareia, Salmos (1,24-26): quem quer ser ouvido na oração começa por ouvir a Deus (2).
- Gregório Magno, Hom. Ev. 12,5 (1,24-28): as virgens tolas diante da porta fechada; o tempo da penitência (3).
- Bernardo, In psalmum Qui habitat, sermão 8 (1,26): o riso da Sabedoria não é crueldade, é o agrado da ordem justa (3).
- Agostinho, Sermão 93,11 (1,26): as virgens prudentes riem das tolas porque nelas habita a Sabedoria (2).
- Bernardo, In Dominica Palmarum, sermão 2 (1,32): a prosperidade mata mais que a adversidade (2).

Nenhum autor passa de 4/15 (Basílio, 27%); Bernardo 3/15. Orientais: Basílio, Cirilo, Eusébio, Clemente (4 gregos); o resto é latino.

## Como se procurou
Base `001/base/` e, para o texto inteiro (a base só traz ~700 caracteres de contexto), os textos completos do cache `PRINC/pesquisa/cache/proverbios/` (cc_*.txt = Corpus Corporum/PL; `*.pdf.txt` = PG digital). Varredura por frases da Vulgata sobre 1,7, 1,10, 1,14, 1,17, 1,23, 1,26, 1,32, 1,33 (script próprio em `~/.cache/taioe-cont-pr1-5/antigos-a/`). O excerto vem cortado do texto digital por padrões (`original` = trecho exato, sem números de nota nem marcas de coluna; `[...]` onde se cortou). Corpus Corporum na web: a busca não respondeu (mesmo problema dos lotes anteriores); usei só o que já estava no cache.

## Cuidados e limites
- 1,7: Basílio cita «Ἀρχὴ σοφίας, φόβος Κυρίου» (forma de Sl 110,10/Pr 9,10 e da LXX), mas o comentário é sobre o temor como princípio; serve ao nosso «princípio do conhecimento».
- 1,6: Cirilo cita a LXX («parábola e discurso obscuro»); o sentido (enigma, entender) bate com o nosso «provérbio e a alegoria… enigmas».
- Eusébio, Clemente, Cirilo e Basílio: citam a LXX (1,10-12 «escondamos sob a terra», 1,24-26 «rirei da vossa perdição»); mantive só o que ilumina o nosso texto.
- Colunas da PG (Basílio, Cirilo, Clemente, Eusébio): só Basílio tem coluna confirmada (31, 388–424); nos outros deixei só o volume. Texto grego conferido no texto digital da «Psifiaki Patrologia», não nas imagens da PG; a grafia `∆` (U+2206) do texto digital foi trocada por Δ.
- Latim conferido no texto do Corpus Corporum (PL), não nas imagens da PL.
- Sermões «de diversis» de Bernardo (1,14: a bolsa comum, Sermo 72) ficaram fora: autenticidade duvidosa.

- Direitos: o texto digital do *Pedagogo* de Clemente traz a numeração de Stählin (GCS) e o de Nisseno a de Jaeger; por segurança ficaram com `"direitos": "citação curta"` (excerto de 2 a 3 frases; Clemente em Pr 1, Nisseno em Pr 2).

## Quem não entrou (e por quê)
- 1,22 (infância), 1,15-16, 1,18-19, 1,29-31, 1,33: nada que valesse; 1,33 só em citações de passagem (Agostinho *Speculum*, Clemente *Strom.* II,22 gira em «ἐλπίς», palavra da LXX).
- Jerônimo (*Comentário a Isaías*: 1,6 só de passagem; *Comentário a Amós*: 1,17 gira no «injustamente» da LXX), Ambrósio (*Sl 118* e *Cântico*: 1,28 «Quaerent me mali», de passagem), Cassiodoro (*Salmos*: 1,25-26 repete Bernardo/Gregório), Hilário (*Tratado sobre os Salmos*: 1,24-26 só de passagem; 1,17 e 1,20 giram na LXX, «saídas» e «rede»), Basílio sobre 1,20-21 (gira em «exodoi/muros» da LXX).
- Orígenes (fragmentos e *Expositio*): OCR ruim e mistura com Evágrio: só pista. Procópio: OCR ilegível. Dídimo (*Comentário aos Salmos*, papiro de Tura): edição moderna, sem texto limpo. Crisóstomo: só catena atribuída.
- Beda/Rábano (comentário alegórico), Salônio, Glosa, Hugo, Lápide, Dionísio, Caetano, Bossuet: não usados neste lote (alegóricos, repetidos ou do grupo modernos).
- Siríacos e Evágrio: só pista, nada citado.

## Autores novos
Nenhum: todos os `autor_id` já estão em `ferramentas/autores.json`.

## Pistas para outros capítulos de Provérbios
- Pr 2,4: Agostinho, *De disciplina Christiana* 11 («Ama illum tanquam pecuniam») e *Contra Iulianum* (PL 44, 747: «quaerendam sicut pecuniam»): ver Pr 2 (usei o primeiro).
- Pr 5,9-11 («Ne des alienis honorem tuum…»): Gregório Magno, *Regra Pastoral* III,12 (PL 77, 67A): lê Pr 5,9 («Ne des alienis honorem tuum») com os espíritos malignos como os «estranhos»; para o grupo antigos-b (Pr 5).
- Pr 30,8: Bernardo, *In Dominica Palmarum* II,2 (já usado em 1,32, contém a citação de «Divitias et paupertatem ne dederis mihi»).
- Pr 11,21: Cromácio, *Tratado sobre Mateus* (Mt 5,4) cita Pr 11,21, não 2,21 (a nota de Migne está certa: Pr 11,21).
