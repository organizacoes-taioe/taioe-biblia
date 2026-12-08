# Juízes: relatório do grupo `gregos` (gregos e orientais), pré-pesquisa de 2026-12-08

Scripts `jz-gregos-*.py` e `jz-ori-siriaco.py` em `pesquisa/ferramentas/base/`; módulo comum `_juizes_comum.py` (nenhum auxiliar novo foi preciso). Cada script baixa uma vez
para `pesquisa/cache/juizes/` (os PDFs do khazarzar, o OCR do archive.org de Procópio e de Efrém e o clone do Digital Syriac Corpus foram copiados do cache de Josué; Orígenes
e Peshitta de Juízes baixados) e grava `juizes/<ccc>/base/<autor>-<obra>.md`. Progresso por obra: `progresso-gregos.md`. A pré-pesquisa só corta; nada foi traduzido nem escolhido.

## Obras

| Obra | O que é e como se divide → Jz | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Teodoreto de Ciro**, *Quaestiones in Octateuchum*: *In Judices* | 28 perguntas curtas (resposta de 1–3 parágrafos). Mapa pergunta → Jz, lido do conteúdo: I–VI → 1 (título do livro; Jerusalém; Axa; Jobab; cidade das palmeiras; Judá e Recab); VII → 1 e 2 (por que as nações ficaram; o anjo em Bocim); VIII → 3; IX → 1 e 3 (Otoniel); X–XII → 4 (Jabin; Hasor; Débora profetisa); XIII–XV → 6 (a «força» de Gedeão; o novilho de Baal; o velo); XVI → 7; XVII → 8 (o efod); XVIII → 9 e 10 («semeou-a de sal»; os amonitas); XIX → 12 (Chibolet); XX → 11 (a filha de Jefté); XXI → 13 e 14; XXII → 14 (o mel no leão); XXIII → 15 (as raposas); XXIV–XXV → 17; XXVI → 18; XXVII → 20; XXVIII → 21 (as moças de Silo) | PG 80, ~485 ss.; o PDF segue Fernández Marcos–Sáenz-Badillos, Madri 1979 (sem colunas da PG; **citação curta**) | khazarzar `Theodoretus of Cyrrhus_PG 80-84/Quaestiones in Octateuchum.pdf` | `jz-gregos-teodoreto.py` | 18: Jz 1–4, 6–15, 17, 18, 20, 21 |
| **Procópio de Gaza**, *Commentarii in Octateuchum*: *In Judices* | catena (Orígenes, Cirilo, Teodoreto…) com o latim de Clauser em colunas paralelas; seletiva. Fronteiras lidas à mão nos lemas latinos «[V, 17.]» e nos assuntos: prefácio e Jz 1 → 1; 2 → 2; 3 → 3; 4 → 4; Jz 5 (o cântico de Débora lema a lema, 41 KB) → 5; 6 → 6; 7 → 7; 8 → 8; 9 → 9; Jefté → 11; Abdon (só uma nota) → 12; Manoé → 13; **peça única sobre Sansão (c. 1073–1079) → 14, 15 e 16** (entra inteira nos três); o levita → 19; a guerra contra Benjamim → 20. **Aproximado** nas pontas | PG 87/1, c. 1041–1081 (colunas estimadas pelos cabeçalhos do OCR) | https://archive.org/details/patrologiaecurs267unkngoog (OCR `_djvu.txt`, linhas 63427–66279) | `jz-gregos-procopio.py` | 17: Jz 1–9, 11–16, 19, 20 |
| **Orígenes** (grego), *Adnotationes in Judices* e *Selecta in Judices* | escólios de cadeia. Adnotationes (PG 17, 37 e 40): Jz 15,19 (a fonte na queixada), 20,21 (por que Israel é vencido) e 21,20-21 (o rapto de Silo). Selecta (PG 12, 949–952): 11,30 (voto de Jefté), 12,6 (Chibolet), 13,2 e 13,5/16,17 (o nazireu), 17,5 (efod e terafim), 20,21 | PG 17, 37 e 40; PG 12, 949–952 | khazarzar `Origenes_PG 11-17/Adnotationes in Judices.pdf` e `Selecta in Judices.pdf` | `jz-gregos-origenes.py` | 8: Jz 11, 12, 13, 15, 16, 17, 20, 21 |
| **São João Crisóstomo**, *In epistulam ad Hebraeos* hom. 27 e hom. 3 | hom. 27 sobre Hb 11,32 («Gedeão, Barac, Sansão, Jefté»: a fé, não a vida inteira) → Jz 4, 6, 11 e 13 (o mesmo corte); hom. 3 sobre Hb 2,2 (anjos «em Bocim, nos Juízes, em Sansão») → Jz 2 e 13 | PG 63, 186–187 (hom. 27) e ~35 (hom. 3) | khazarzar `John Chrysostom_PG 47-64/In epistulam ad Hebraeos.pdf` | `jz-gregos-crisostomo.py` | 6 arquivos: Jz 2 (hom. 3), 4, 6, 11 (hom. 27), 13 (hom. 3 e hom. 27) |
| **Santo Efrém** (atribuído), *In librum Judicum Explanatio* | comentário latino de Assemani (a partir do siríaco), por versículos, com leitura alegórica (Cristo, a Igreja); tudo o que o OCR traz. Fronteiras (BORDAS) lidas à mão nos lemas: 1 → 1; 2 → 2; Cusã/Otoniel/Aod/Samgar → 3; Jabin, Jael → 4; cântico de Débora → 5; 6; 7; 8; 9; Jefté → 11; efraimitas → 12; Manoé → 13; Sansão: 14, 15, 16; Micas → 17; os danitas → 18; o levita → 19; Benjamim → 20; moças de Silo → 21. **Sem Jz 10**. **Aproximado** nas pontas e em Jz 12–16 (várias páginas só em siríaco, sem latim no OCR) | Assemani, *Opera Syriaca et Latina* I, Roma 1737, pp. ~307–331 (estimadas) | https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 (OCR, linhas 58280–62996) | `jz-gregos-efrem.py` | 20: Jz 1–9, 11–21 |
| **Afraates**, Rabbula, outros siríacos (pelo Digital Syriac Corpus) | busca por 4-gramas e 3-gramas raros da Peshitta de Juízes em ~630 textos, filtrada: só entra bloco com nome próprio (Gedeão, Sansão, Débora, Sísara, Abimeleque, Otoniel, Dalila, Manoé, Jefté) ou com 3+ versículos reconhecidos. Passou: Afraates Dem. 7, 11, 14, 15, 23; Rabbula (carta a Gamalino); Anton de Tagrit (*Sobre a Providência*); João o Solitário (*Diálogo sobre a Alma*); memra anônimo 28. **Falso positivo possível**: confira o bloco | Parisot, PS I (1894) e as edições do corpus | https://syriaccorpus.org/<n>; Peshitta ETCBC `Judges.txt` | `jz-ori-siriaco.py gravar` | 16 arquivos `…-juizes.md`: Jz 2, 4, 5, 6 (2), 7 (2), 9 (2), 10, 11 (2), 15 (2), 18, 19 |
| Pistas gregas e siríacas (só referência) | ver «Pistas» abaixo | — | — | `jz-gregos-pistas.py`, `jz-ori-siriaco.py` | `_pistas-gregos-pistas.md` (Jz 1–21) e `_pistas-jz-ori-siriaco.md` |

## Correspondências e cortes que conferem

- **Teodoreto q. XXVIII = Orígenes, Adnotationes, ΚΕΦ. ΚΑʹ (Jz 21,20-21)**: é o mesmo texto (o escólio é tomado da obra de Teodoreto). Também **Orígenes, Selecta (Jz 20,21) = Adnotationes (ΚΕΦ. Κʹ)**.
- **Procópio** (c. 1073–1081) retoma Teodoreto q. XXI–XXIII (Sansão) e a pergunta de Jefté; o fim (c. 1079–1080) é a justiça de Deus nos dois lados da guerra contra Benjamim, em paralelo com o escólio de Orígenes (Jz 20,21).
- **Efrém (atribuído)** repete a leitura alegórica de Sansão como Cristo (o leão, o mel, a queixada, as portas de Gaza) que aparece em Isidoro/pseudo-Beda (grupo dos latinos).

## Ausências conferidas (também em `_ausentes-gregos-*.md` e `_ausentes-gregos-pistas.md`)

- Teodoreto: nada em Jz 5, 16, 19. Procópio: nada em Jz 10, 17, 18, 21 (seletivo). Efrém: nada em Jz 10. Orígenes grego: nada em Jz 1–10 (exceto o que está nas homilias latinas), 14, 18, 19.
- **Orígenes, *Homiliae in Judices***: não há PDF grego no khazarzar (404); o texto completo é o latim de Rufino (grupo dos latinos).
- Conferidos por palavras-chave de Juízes, **sem achado**: Cirilo de Alexandria, *De adoratione* (PG 68); Gregório de Nissa, *Vida de Moisés* e *In diem luminum*; Crisóstomo, *In Jordanem*, *In sanctam theophaniam*, *De baptismo Christi*; Dídimo, extrato do PDF de PG 39 (3 KB, de Gênesis). A *Glaphyra* de Cirilo só vai até o Deuteronômio.

## Pistas (a CONFERIR; nada baixado)

- Catena de Nicéforo Teotoques (Leipzig 1772–1773, 2 vols.): não está no khazarzar; precisa de Google Books / archive.org.
- Josefo, *Antiquitates* V (contexto, não é Padre). Clemente de Alexandria, *Strom.* I, 21 (cronologia dos Juízes); Eusébio, *Onomasticon* (lugares).
- Jefté: Crisóstomo, *De statuis* hom. 14–15 (juramentos), a conferir. Gedeão e o velo: Romano o Melode, Proclo de Constantinopla (hinografia e homilias marianas), a conferir.
- Siríacos fora da comunhão com Roma (só pista): Dionísio bar Salibi, *Comentário literal a Juízes* (https://syriaccorpus.org/235, ~16 KB); Narsai, *Sobre Sansão* (https://syriaccorpus.org/101); Isho`dad de Merv (Gibson, vol. de Juízes: **sem tradução acessível no corpus**, não conferido); Teodoro bar Koni; Jacó de Sarug (memre de Bedjan não conferidos).
- Teodoro de Mopsuéstia e Diodoro de Tarso: possíveis fragmentos de catena sobre Juízes, não localizados.

## Scripts na ordem de rodar

```
cd wt   # worktree
systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-teodoreto.py
systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-procopio.py
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-origenes.py
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-crisostomo.py      # precisa de cache/juizes/cris-heb.pdf.txt (copiado de cache/josue; o PDF baixa de novo se faltar)
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-efrem.py
python3 -I -X utf8 pesquisa/ferramentas/base/jz-ori-siriaco.py gravar     # clona o Digital Syriac Corpus (48 MB) se não houver
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-pistas.py
```

## Capítulos fracos (poucos textos gregos/orientais)

- **Jz 10**: só Teodoreto (q. XVIII, parte do capítulo) e achados siríacos de Afraates (falso positivo provável); Procópio e Efrém não comentam.
- **Jz 18**: Efrém (curto, 1 KB) e Teodoreto (q. XXVI); nenhum Procópio.
- **Jz 12**: Efrém, Teodoreto q. XIX, Orígenes (Chibolet) e uma nota de Procópio (Abdon).
- **Jz 5**: só Procópio (41 KB, o cântico) e Efrém; nada de Teodoreto (pergunta sobre Débora está em Jz 4).
- **Jz 17, 19, 21**: Teodoreto/Efrém/Orígenes em trechos curtos.

## Armadilhas

- **Procópio**: o OCR intercala o grego (ruim: letras trocadas) e o latim (bom); as colunas são estimadas; o comentário a Jz 14–16 é uma peça só (entra nos três capítulos, cortar à mão); as fronteiras de Jz 2–3 e 6–8 são ±poucas linhas.
- **Efrém**: «s longo» no OCR (f = s) e o siríaco em colunas vira lixo (cortado por proporção de letras latinas ≥ 90%); em Jz 12–16 há páginas só em siríaco: o latim daquelas faltou. «CAP. N.» do OCR não vale. Atribuição incerta («atribuído»).
- **Teodoreto (khazarzar)**: edição moderna (1979), possível direito autoral: citação curta. Números soltos no texto (290, 301…) são páginas da edição, não colunas da PG.
- **Orígenes (khazarzar)**: escólios de cadeia, atribuição incerta; o PDF tem marcas «17.37», «12.949» de coluna da PG.
- **Peshitta ETCBC `Judges.txt`**: tem muitos versículos «comuns» («os filhos de Israel disseram…»); por isso o filtro do script é por nome próprio ou 3+ versículos; falsos positivos mesmo assim (Dem. 14 em Jz 2/4–6, *Diálogo sobre a Alma* em Jz 11/18). Jz 1,10-15 = Js 15,13-19 e Jz 2,6-9 = Js 24,28-31 são paralelos de Josué: citações podem ser de lá.
- **khazarzar**: o texto do `pdftotext` vem em Unicode não normalizado: NFC antes de procurar frases gregas; rodapé do projeto («Ερευνητικό έργο…») no meio do texto.
- **Crisóstomo hom. 3**: o corte começa na primeira ocorrência de «Εἰ γὰρ ὁ δι᾽ ἀγγέλων λαληθεὶς» (4 KB), maior do que a passagem de Juízes; cortar à mão.
