# Js 2: relatório do grupo latinos

20 achados em `achados-latinos.json`: trecho 1 (vv. 1–7) 7; trecho 2 (vv. 8–14) 5; trecho 3 (vv. 15–24) 8.
Autores: Agostinho 4, Ruperto 3, Ambrósio 2, Fulgêncio 2, Hilário 2, e 1 de Paulino de Nola, Cassiano, Beda, Ambrosiaster, Cipriano, Jerônimo e Prudêncio.

## O que entrou (uma linha cada)
- T1 `agostinho-enps86-6…`: Raab = Igreja das nações; o fio, sinal do sangue (relev. 3).
- T1 `ruperto-josue-x…`: Raab pelo nome (largura), pela vida e pelo ato.
- T1 `ambrosio-ps37-24…`: Raab perdeu tudo por Josué; lição ao cristão.
- T1 `agostinho-contramend-17-34…`: imitar a hospitalidade e a fé, não a mentira (relev. 3).
- T1 `paulino-poema26…`: em versos, «fraude boa»; Raab troca tudo por Deus.
- T1 `fulgencio-remissao-i-21-os-espioes…`: o terraço = o alto do coração (relev. 3).
- T1 `cassiano-coll17-17…`: defesa da mentira como remédio extremo (relev. 1, é o contraponto de Agostinho; o principal decide se entra).
- T2 `hilario-…-peccatrix-ecclesia-confessa-deus`: a confissão «em cima no céu, embaixo na terra».
- T2 `ruperto-josue-xii…`: Raab ouve, crê e confessa (2Cor 4,13).
- T2 `agostinho-contramend-15-32…`: Deus premiou a misericórdia, não a mentira (relev. 3).
- T2 `beda-tg2-25…`: Raab justificada pela hospitalidade (Tg 2,25).
- T2 `ambrosiaster-rm10-18…`: a fama das obras de Deus chegou às nações (relev. 1).
- T3 `ruperto-josue-xi…`: fuga lícita do pastor, a janela e o cesto de Paulo.
- T3 `agostinho-contrafaustum-xii-31…`: o fio pela janela = a confissão pela boca (relev. 3).
- T3 `cipriano-deunitate-8…`: só se salva quem fica na casa; uma só Igreja (relev. 3).
- T3 `fulgencio-…-o-fio-escarlate-na-janela`: ter o fio na janela = confessar o sangue de Cristo.
- T3 `hilario-…-coccinum-sangue…`: escarlate = realeza e sangue; quem sai da casa.
- T3 `jeronimo-ep22-38…`: casa de Raab, Páscoa e arca (relev. 1).
- T3 `prudencio-dittochaeon-16…`: quatro versos, a casa em pé entre as ruínas.
- T3 `ambrosio-defide-v-128…`: o fio como bandeira da Paixão.

## Como se procurou
Busca por frase no Corpus Corporum (todas as ocorrências de Raab, Rahab, Rhaab, Rachab, «funiculum coccineum», «coccum in fenestra» etc.; ~630 trechos até o séc. XII), depois leitura dos textos inteiros baixados por `download.php` (em `~/.cache/taioe-js002/latinos/t/`) e dos caches de `PRINC/pesquisa/cache/josue/`. O `original` foi extraído por script do texto do Corpus (sem notas de rodapé nem apêndice de aparato) e conferido contra `conteudo/` (nenhum repetido de outro capítulo).
Achado novo: o *Contra Faustum* XII, 31 (a pista do BASE vinha cortada), Fulgêncio, Cipriano (*Ep.* 69,4 repete o *De unitate* 8), Paulino, Prudêncio, Ruperto XI (fuga) e XII, Beda e Ambrosiaster.

## Cuidados
- **Hilário**: usado o texto limpo do CSEL 65 (Corpus Corporum, `cps_19.HilPic.TrMystCSEL`), não o OCR do BASE. No § 9 o aparato crítico se intromete no meio da frase («meretrix domi [aparato] suscepit»): o `original` junta as duas pontas sem o aparato. A ortografia é a da edição («Hiesu», «susum»). Cortei a frase com «Manasses» (§ 9, «et Manasses accepit in signo»), que não entendi.
- **Paulino**: a numeração é a de Migne («Poema 26, natalício 8»); o número do verso na edição crítica (CSEL 30) não foi conferido.
- **Prudêncio**: conferido só no Corpus (Latinitas antiqua); a coluna da PL 60 não foi anotada.
- **Ambrósio, Ps 37** (`PL 14, 1020D`): a coluna é a que o Corpus marca; o CSEL 64 dá 4.24. Conferir se for citar a coluna.
- Edições com coluna da PL tiradas das marcas `[page …]` do Corpus; o Corpus Corporum é a fonte (`fonte_url`).

## Autores novos (não estão em `autores.json`)
- **Prudêncio** (`prudencio`): Aurélio Prudêncio Clemente, 348–depois de 405, poeta cristão da Hispânia; não oriental. «sobre»: «poeta cristão da Hispânia (348–depois de 405), autor do *Dittochaeon*, quatro versos para cada cena bíblica».
- `ambrosiaster` e `fulgencio`, `paulino-de-nola`, `cassiano`: já existem.

## Quem não comenta (ou nada serve)
- Isidoro, pseudo-Beda e Cesário S35 (§ 2): só o esquema Raab = Igreja, espiões = Lei e Evangelho; copiam-se entre si e dizem menos que Agostinho e Fulgêncio. Rábano: cópia de Orígenes («Ex Adamantio»).
- Gregório Magno, *Moralia* XVIII, 3: não está no Corpus Corporum e não achei o texto; não conferido.
- Ambrósio, *De virginibus* II, 24 e *De Elia* 74; Jerônimo, *Ep.* 52 (o fio, uma frase); Ep. 69 e 108: só de passagem.
- Leão Magno, Crisólogo, Máximo de Turim: nada sobre Raab no Corpus.
- Primásio (Hb 11,31): parafrase Crisóstomo; deixei para o grupo grego.
- Gerhoh de Reichersberg (*Comm. aureus* Sl 8, «magna veritas praesignificata est in verbis Rahab»: os apóstolos «partiram» e estão conosco): fica como reserva, alegoria longa.
- Lucifer de Cagliari: cismático, não usei. Tomás de Cister e Garnerius de Langres (séc. XII, sermão do Advento: o linho = corrupção do corpo): alegoria solta, não usei.

## Para outros capítulos
- Js 6: Agostinho *Contra Faustum* XII, 31 (os muros e a arca), Ambrósio *Lc* VII, 71–72 (Jericó, cada um no seu ofício) e *De fide* V, 128; Fulgêncio *De remiss.* I, 20 (quem está fora da casa, como fora da arca); Prudêncio (Dittochaeon 16); Paulino (poema 26, a queda de Jericó); Ruperto XIX–XX.
- Js 6: Cassiano XVII, 17 e Agostinho, *Contra mend.*, também falam de Js 6,25.
- Js 1,11 / 2,22: Agostinho *QH* VI, 2 (os três dias), já em Js 1.
