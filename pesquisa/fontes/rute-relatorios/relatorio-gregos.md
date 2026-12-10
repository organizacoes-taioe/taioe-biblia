# Relatório: gregos e orientais (Rute)

Todos os arquivos têm «Oriental: sim». Nada commitado. Scripts em `pesquisa/ferramentas/base/`; progresso em `gregos/progresso.md`.

## Textos por capítulo (base/)
- Rt 1: 5 (Teodoreto I; Orígenes, escólio; Crisóstomo Mt hom. 3; pseudo-Crisóstomo, Sinopse; Procópio, Dt 23)
- Rt 2: 4 (Teodoreto I; Crisóstomo hom. 3; pseudo-Crisóstomo; Procópio, Lv 19)
- Rt 3: 4 (Teodoreto II; Crisóstomo hom. 70; pseudo-Crisóstomo; Efrém, Natividade 1)
- Rt 4: 6 (Teodoreto II; Crisóstomo hom. 1, 3 e 70; pseudo-Crisóstomo; Procópio Gn 11, Dt 23, Dt 25; Afraates Dem. 16 e Dem. 23)
- Total 19 arquivos (todos orientais).

## Obras e scripts
- `rt-gregos-teodoreto.py`: Quaestiones in Ruth I e II (PG 80). A I vai a Rt 1–2, a II a Rt 3–4 (cortes por frase, aproximados). Edição de 1979 do khazarzar: citação curta.
- `rt-gregos-origenes.py`: um escólio (PG 12, 989) sobre Rt 1,4. Só Rt 1. Não há homilias gregas sobre Rute.
- `rt-gregos-crisostomo.py`: In Matthaeum hom. 1 (as mulheres da genealogia), hom. 3 (Rute e Raab, a Igreja; entra inteira em Rt 1, 2 e 4) e hom. 70 (levirato, Mt 22; Rt 3–4). Mais a Synopsis scripturae sacrae (espúria): resumo de Rute, igual nos 4 capítulos. As 399 obras de Crisóstomo (cache do ex6-10) foram varridas: nada mais.
- `rt-gregos-procopio.py`: Procópio NÃO tem comentário a Rute em PG 87/1 (Juízes passa direto a 1 Reis). Achados em outros livros do volume: Gn 11 (Rt 4), Lv 19,34 (Rt 2), Dt 23 (Rt 1 e 4), Dt 25 (Rt 4); OCR com grego ruim; colunas não determinadas.
- `rt-gregos-efrem.py`: ausente confirmado (Assemani salta de Juízes a Samuel). Pistas nos hinos.
- `rt-ori-siriaco.py gravar`: Digital Syriac Corpus por 4/3-gramas da Peshitta de Rute (ETCBC) e por nomes (ܪܥܘܬ + Booz, Noemi, Tamar, Raab, Obed…). Passaram: Afraates Dem. 16 e 23 (Rt 4), Efrém, Natividade 1 (Rt 3, Rute e Booz). Filtrados: Evangelhos/Atos (Mt 1,5) e Romance de Juliano (falso positivo, ܪܥܘܬ comum).
- `rt-gregos-pistas.py`: ausências e pistas gerais.

## Só pista
- Crônica de Zuqnin pt. 1 (miafisita; genealogia). Dionísio bar Salibi (só tem Juízes no corpus), Isho`dad, Teodoro bar Koni, Teodoro de Mopsuéstia, Diodoro, Jacó de Sarug: não conferidos, só pista.
- Pseudo-Crisóstomo In Psalmos 101–107 (Sl 107,8, «Moab»; leitura de «um hebreu»): pista Rt 1.
- Catena de Nicéforo Teotoques (Leipzig 1772; Gênesis–Rute, inclui Rute): não baixada; é a melhor lacuna aberta. Isidoro de Pelúsio (PG 78): não conferido (sem PDF acessível). Efrém, Hinos da Natividade (Beck, CSCO) e Comentário ao Diatessaron (Leloir): pista. Eusébio/Africano (genealogia): pista.

## Ausentes confirmados (busca por Ῥούθ/Βοὸζ nos textos)
Cirilo de Alexandria (Glaphyra só Pentateuco; De adoratione; Collectio dictorum VT; Fragmenta in Reges), Gregório de Nissa (3 obras), Dídimo (extrato), Gregório de Nazianzo (só a lista do cânon, Carm. 1,1,12), Procópio (comentário a Rute), Efrém (comentário a Rute), Orígenes (Rt 2–4).

## Armadilhas
- Teodoreto: só duas perguntas para o livro todo; o corte por capítulo é meu (frases-âncora no código). Números soltos (313, 314…) são páginas da edição de 1979.
- Procópio: OCR intercala grego (ruim) e latim; cortes por linha, pontas imprecisas.
- Crisóstomo hom. 3: peça única, cortar à mão por capítulo. Texto de Mt vem do `.txt` do cache de ex6-10 (∆/µ normalizados para Δ/μ).
- Siríaco: achado por máquina; ܪܥܘܬ também é palavra comum («pastoreio, vontade»); capítulo atribuído por nomes é aproximado.
- `cache/rute/orientais` é link para `cache/juizes/orientais` (clone do corpus, Judges.txt, TSV de Juízes); o TSV desta rodada é `siriaco-achados-rute.tsv` e `Ruth.txt`.

## Origem dos .txt no cache (`pesquisa/cache/rute/`)
- `teodoreto-qoct.pdf(.txt)`, `proc_lat_djvu.txt`, `efrem_djvu.txt`, `cris-heb.pdf.txt`: copiados de `cache/juizes/`.
- `cirilo-glaphyra.pdf.txt`: de `cache/levitico/`; `cirilo-deadoratione.pdf.txt`: de `cache/josue/`.
- `cris-mt.txt`: de `~/.cache/taioe-cont-ex6-10/gregos/crisos/In_Matthaeum.txt`; também lidos de lá Synopsis_scripturae_sacrae.txt e In_Psalmos_101_107.txt.
- Baixados agora (khazarzar): `origenes-in-ruth.pdf`, `cirilo-collectio.pdf`, `cirilo-reg.pdf`, `nazianzo-{dogm,mor,se}.pdf`. Peshitta de Rute: raw.githubusercontent.com/ETCBC/peshitta (Ruth.txt).
