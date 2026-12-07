# Levítico: gregos e orientais (pré-pesquisa de 2026-12-07)

Seção para o `levitico.md` (mapa das fontes). Scripts em `pesquisa/ferramentas/base/` (ordem em `lv-tudo-gregos.txt`); módulo novo `_levitico_gregos.py`.
Numeração: a LXX da base (Rahlfs, eliranwong) usa a numeração do hebraico (5,26 e 6,23 versículos), por isso `C.pontuar` serve sem conversão; já o latim de Procópio
(lemas de Clauser) segue a Vulgata/LXX (6,1-7 = NV 5,20-26; 6,8-30 = NV 6,1-23) e foi convertido à mão.

## Obras

| Obra | O que é e como se divide → Lv NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Teodoreto de Ciro**, *Quaestiones in Octateuchum*: In Leviticum | 38 perguntas (tabela abaixo); a I (razão dos sacrifícios) entra inteira em Lv 1–4 | PG 80, 297 ss.; o PDF segue Fernández Marcos–Sáenz-Badillos 1979 (sem colunas: **citação curta**) | khazarzar `Theodoretus of Cyrrhus_PG 80-84/Quaestiones in Octateuchum.pdf` | `lv-gregos-teodoreto.py` | 26: Lv 1–8, 10–27 (menos 9) |
| **São Cirilo de Alexandria**, *Glaphyra in Leviticum* | 4 partes: sacrifícios (o texto inteiro cortado por pontuação LXX em Lv 1–2 / 3 / 6 / 17), purificação do leproso (14,1-32), a Sinagoga e a lepra da casa (14,33 ss.), o Dia da Expiação (16) | PG 69, 539–590 (colunas pelos marcadores «69.NNN») | khazarzar `Cyril of Alexandria_PG 68-77/Glaphyra in Pentateuchum.pdf` | `lv-gregos-cirilo.py` | 7: Lv 1, 2, 3, 6, 14, 16, 17 |
| **São Cirilo de Alexandria**, *De adoratione* (falas que citam o Levítico) | falas {ΚΥΡ.}/{ΠΑΛΛ.} com ≥ 12 4-gramas da LXX e ≥ 40% do mais citado: **aproximado** (pode misturar paralelos do Êx, Nm e Dt) | PG 68, 133–1125 | mesmo site, `De adoratione et cultu in spiritu et veritate.pdf` | `lv-gregos-cirilo.py` | 25: Lv 1–15, 17, 19–27 (menos 16 e 18) |
| **Procópio de Gaza**, *Commentarii in Octateuchum*: In Leviticum | catena com o latim de Clauser; **fronteiras (BORDAS) lidas à mão** nos lemas latinos; Lv 13 e 14 em dois trechos cada (Procópio trata 14,1-32 antes de 13,47-59); o prólogo vai em Lv 1 | PG 87/1, 691–794 (colunas estimadas) | https://archive.org/details/patrologiaecurs267unkngoog (OCR, linhas 41945–47448) | `lv-gregos-procopio.py` | 27: Lv 1–27 |
| **Orígenes** (grego), *Selecta*, *Adnotationes* in Leviticum + fragmentos gregos das *Homiliae in Leviticum* | Selecta cortada à mão por lemas (Lv 1; 4; 5; 6; 10; 11; 13; 14); Adnotationes em Lv 4, 12, 13, 23, 27 (pelo marcador «ΚΕΦ.») + o trecho sobre a lepra (13); Homiliae: pp. 332–334 (prólogo, Lv 1), 395 (Lv 12), 402–409 (Lv 13), 409–416 (Lv 14) | PG 12, 397–405; PG 17, 17–22; GCS 29, pp. 332–416 | khazarzar `Origenes_PG 11-17/` (Adnotationes, Homiliae, Selecta in Leviticum) | `lv-gregos-origenes.py` | 11: Lv 1, 4, 5, 6, 10–14, 23, 27 |
| **Santo Efrém**, *Explanatio in Leviticum* | comentário em siríaco, latim de Assemani (resumo, sem versículos); curto e seletivo; faixas de linha lidas à mão (OVERRIDES) + palavras-chave: **aproximado**; a ordem do OCR de colunas troca trechos | Assemani, Opera Syriaca et Latina I, Roma 1737, pp. ~250–285 (estimadas) | https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 (OCR, linhas 44612–47009) | `lv-orientais-efrem.py` | 22: Lv 1–8, 10–14, 16, 18–24, 26 |
| **Afraates** e outros siríacos pelo Digital Syriac Corpus | busca por 4-gramas da Peshitta do Levítico (ETCBC); só blocos com ≥ 2 versículos do capítulo; Afraates (Dem. 2, 4, 12, 14, 19, 20), Liber Graduum (Memra 22), Tito de Bostra, João Solitário | Parisot, PS I (1894) etc. | https://syriaccorpus.org/<n> | `lv-ori-siriaco.py gravar` | 10 arquivos em 6 capítulos (Lv 10, 13, 22, 24, 25, 27) |
| **Pistas gregas** (só referência) | Pseudo-Barnabé, Justino, Crisóstomo, Basílio, Gregório de Nissa e de Nazianzo, Clemente, Atanásio, Epifânio, Eusébio, Hesíquio, Isidoro de Pelúsio, Cirilo | de memória, a CONFERIR | — | `lv-gregos-pistas.py` | `_pistas-gregos-pistas.md` em 20 capítulos |

## Correspondências

#### Teodoreto, *Quaestiones in Leviticum* (pergunta → Lv NV)
I (os sacrifícios) → 1–4 · II → 5 · III–V → 6 · VI–VII → 7 · VIII (unção do ouvido, mão e pé) → 8 · IX–X (fogo estranho, vinho) → 10 · XI–XIII → 11 · XIV → 12 · XV–XVIII (lepra; XVIII também a casa) → 13 (XVIII também 14) · XIX → 14 · XX–XXI → 15 · XXII → 16 · XXIII → 17 · XXIV–XXVI → 18 · XXVII–XXVIII → 19 · XXIX (ventríloquo) → 19, 20 · XXX → 21 · XXXI → 22 · XXXII → 23 · XXXIII–XXXIV → 24 · XXXV → 25 · XXXVI–XXXVII → 26 · XXXVIII → 27. Nenhuma pergunta sobre Lv 9. Lidas pelo conteúdo, conferidas em parte pela pontuação LXX (impressa no log do script).

#### Cirilo, *Glaphyra in Leviticum* (parte → Lv NV; PG 69)
a Paixão e os sacrifícios (539–548): abertura → 1, 2 · o sacrifício de comunhão, gordura e rins → 3 · o sacrifício pelo pecado e a parte dos sacerdotes → 6 · o sangue e a gordura → 17 · «Περὶ τοῦ καθαρισμοῦ τῆς λέπρας» (c. 553–561) → 14 · «Περὶ τῆς τῶν Ἰουδαίων Συναγωγῆς» (c. 564–585 aprox.) → 14 · «Περὶ τοῦ μὴ εἰσέρχεσθαι τὸν Ἀαρὼν διὰ παντός» (c. 584–590) → 16. O livro não trata 4–5, 7–13, 15, 18–27.

#### Procópio, *In Leviticum* (linha do OCR → Lv NV; linhas 1-based do grep)
41945 → 1 (prólogo e 1) · 42434 → 2 · 42641 → 3 · 42691 → 4 · 42894 → 5 · 43152 → 6 · 43192 → 7 · 43328 → 8 · 43412 → 9 · 43532 → 10 · 43820 → 11 · 44002 → 12 · 44093 → 13 · 44437 → 14 (a purificação) · 44601 → 13 (as roupas, 13,47 ss.) · 44630 → 14 (a casa) · 44735 → 15 · 44772 → 16 · 44862 → 17 · 45075 → 18 · 45190 → 19 · 45888 → 20 · 46158 → 21 · 46235 → 22 · 46432 → 23 · 46623 → 24 · 46789 → 25 · 47125 → 26 · 47180 → 27 (fim na linha 47448; Números começa em 47449).

#### Orígenes grego, Selecta (lemas) e fragmentos
Selecta: «Καὶ ἀνεκάλεσε Μωϋσῆν» e o sentido dos sacrifícios → 1 · «Ἐὰν δὲ ψυχὴ μία ἁμάρτῃ ἀκουσίως» → 4 · «Ἡ ψυχὴ ἐκείνη ἥτις ἐὰν ἅψηται» → 5 · «Πᾶς ὃς ἐὰν ἅψηται αὐτῶν ἁγιασθήσεται» → 6 · «Καὶ οὐ μὴ ἀποθάνητε», Nadab e Abiú → 10 · «Ταῦτα τὰ κτήνη ἃ φάγεσθε» → 11 · «Ἀνθρώπῳ ἐάν τινι γένηται ἐν δέρματι» → 13 · «Καὶ σφάξουσι τὸ ὀρνίθιον» → 14.

## Armadilhas

- **Teodoreto (PDF do khazarzar)**: edição moderna de 1979, sem colunas da PG: citação curta; números soltos no texto (154–190) são páginas. A pergunta I é geral e entra inteira em 1–4 (cortar).
- **Cirilo, *Glaphyra***: o PDF é o Pentateuco todo; o Levítico vai de «ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΟ ΛΕΥΙΤΙΚΟΝ ΒΙΒΛΙΟΝ» à do livro dos Números (69.540–589); só 4 partes. A divisão da 1.ª parte (sacrifícios) é pelos 4-gramas da LXX e pode errar uma unidade (~900 caracteres).
- **Cirilo, *De adoratione***: falas que citam o Levítico junto com Êxodo e Números (tabernáculo, sacrifícios): a pontuação pela LXX do Lv confunde paralelos (Lv 1–7 × Êx 29; Lv 23 × Nm 28–29). Conferir antes de citar.
- **Procópio**: OCR com grego quebrado e latim legível; as marcas «[V, 17.]» de Clauser só aparecem em ~25 lemas e seguem a numeração LXX/Vulgata. O lema da maioria dos blocos é apenas «etc.»; **Procópio não é monotônico em Lv 13–14**. Colunas estimadas (691–794).
- **Orígenes grego**: escólios de cadeia (atribuição incerta); as Homiliae gregas são fragmentos de Hom. Lev. (a homilia de cada um não foi conferida); o texto completo é o latim de Rufino (grupo latinos).
- **Efrém**: «s longo» no OCR; o siríaco sai como lixo; o latim de Assemani é paráfrase curta; a ordem do OCR por colunas mistura trechos (p. ex. Lv 5 antes de Lv 2); faltam, no OCR ou no comentário, Lv 9, 15, 17, 25 e 27. O Efrém do corpus (Digital Syriac Corpus) pode ser outro texto.
- **Siríaco do corpus**: resultado de máquina; falso positivo (Lv × Dt/Nm/Sl). **Joseph Hazzaya** (Igreja do Oriente) foi desviado para pista. Dionísio bar Salibi, *Literal Commentary on Leviticus* (corpus nº 230) comenta o livro inteiro, mas está fora da comunhão: **só pista, não vai ao site** (o mesmo para Isho`dad, bar Koni, Narsai, Filoxeno, Moshe bar Kepha, Gregório bar Hebreu). Afraates e Tito de Bostra: em comunhão (ou anteriores à ruptura). *Liber Graduum* («Book of Steps», Memra 22): tratado como em Êx (texto anônimo). João Solitário (Dialogue on the Soul): anterior a Calcedônia, mas a conferir antes de usar.
- **Hesíquio de Jerusalém** (*Interpretatio in Leviticum*, PG 93, 787–1180) existe só em latim e não está no khazarzar: coberto, se for o caso, pelo grupo dos latinos; aqui só pista.
- **LXX × NV**: a base LXX já usa a numeração hebraica; o latim e os Padres antigos (Vulgata/LXX) usam 6,1-7 = 5,20-26. Para Procópio, a conversão foi lida à mão.

## Contagem de arquivos por capítulo (gregos e orientais; sem as pistas)

| Lv | gregos | siríaco | pistas | | Lv | gregos | siríaco | pistas | | Lv | gregos | siríaco | pistas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 0 | 2 | | 10 | 5 | 2 | 1 | | 19 | 4 | 0 | 2 |
| 2 | 5 | 0 | 2 | | 11 | 5 | 0 | 2 | | 20 | 4 | 0 | 2 |
| 3 | 5 | 0 | 1 | | 12 | 5 | 0 | 2 | | 21 | 4 | 0 | 2 |
| 4 | 5 | 0 | 2 | | 13 | 5 | 1 | 2 | | 22 | 4 | 2 | 1 |
| 5 | 5 | 0 | 2 | | 14 | 6 | 0 | 2 | | 23 | 5 | 0 | 2 |
| 6 | 6 | 0 | 2 | | 15 | 3 | 0 | 2 | | 24 | 4 | 1 | 2 |
| 7 | 4 | 0 | 2 | | 16 | 4 | 0 | 2 | | 25 | 3 | 3 | 2 |
| 8 | 4 | 0 | 1 | | 17 | 4 | 0 | 1 | | 26 | 4 | 0 | 1 |
| 9 | 2 | 0 | 1 | | 18 | 3 | 0 | 2 | | 27 | 4 | 1 | 1 |

Total: 128 arquivos (118 gregos e Efrém, 10 siríacos do corpus) em 27 capítulos; mais fracos: Lv 9 (2: só Cirilo De adoratione e Procópio), Lv 15, 18, 25 (3 gregos cada).
