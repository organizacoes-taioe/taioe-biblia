"""Pistas e ausências gregas para Rute (só referência: nada baixado além do que já está no cache).

    python3 -I -X utf8 pesquisa/ferramentas/base/rt-gregos-pistas.py

Ausências conferidas por busca de «Ῥούθ/Ῥοὺθ/Ρουθ/Βοὸζ» nos textos já extraídos (cache/rute e cache/juizes, josue, levitico): Cirilo de Alexandria, Glaphyra (só o Pentateuco;
cirilo-glaphyra.pdf.txt, 0 achados), De adoratione (0), Collectio dictorum veteris testamenti (PG 77; 0), Fragmenta in libros Regum (0); Gregório de Nissa (Vida de Moisés, In diem
luminum, Contra os usurários; 0); Dídimo, extrato do Octateuco (0, é de Gênesis); Crisóstomo, In Hebraeos e as outras 396 obras (só In Matthaeum e a Synopsis; ver rt-gregos-crisostomo.py).
Gregório de Nazianzo, Carmina dogmatica (PG 37; nazianzo-dogm.pdf, khazarzar «Gregory of Nazianzus_PG 35-38/Carmina dogmatica.pdf»): só a lista dos livros do cânon (1,1,12: «Ῥοὺθ ὀγδόη»);
Carmina moralia e de se ipso: 0.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

G = 'gregos-pistas'
for cap in C.CAPS:
    C.ausente(cap, G, 'Cirilo de Alexandria: sem Rute (Glaphyra só vai até o Deuteronômio; De adoratione, Collectio dictorum veteris testamenti e Fragmenta in libros Regum: 0 achados de Ῥούθ).')
    C.ausente(cap, G, 'Gregório de Nissa (Vida de Moisés, In diem luminum, Contra os usurários) e Dídimo (extrato do Octateuco): 0 achados de Ῥούθ/Βοὸζ.')
    C.ausente(cap, G, 'Gregório de Nazianzo (Carmina dogmatica, moralia, de se ipso): só a lista do cânon (Carm. 1,1,12, PG 37, 474: «Ῥοὺθ ὀγδόη»); nada sobre o conteúdo de Rute.')
C.pista(1, G, 'Catena do Octateuco de Nicéforo Teotoques (Leipzig 1772–1773, 2 vols.: Gênesis a Rute): a catena inclui Rute; não está no khazarzar; a conferir no Google Books/archive.org (identificar Rt 1–4: Orígenes, Procópio, Teodoreto, Cirilo…).')
C.pista(1, G, 'Isidoro de Pelúsio (PG 78, cartas; ~2000 cartas): possíveis cartas sobre Rute e Booz/Noemi; não conferido (o PDF de PG 78 não está no khazarzar; Migne no archive.org «patrologiaecurs…78»).')
C.pista(1, G, 'Teodoreto de Ciro, Interpretatio in Psalmos / Cirilo de Alexandria, Expositio in Psalmos: menções a Rute como tipo da Igreja dos gentios; a conferir (ex.: Sl 44(45), Sl 107(108)).')
C.pista(4, G, 'Eusébio de Cesareia, Demonstratio evangelica VII e Historia ecclesiastica I (genealogia de Cristo, Rute): conferir (khazarzar «Eusebius Caesariensis_PG 19-24»; no corpus siríaco, ver rt-ori-siriaco.py).')
C.pista(4, G, 'Júlio Africano, Carta a Aristides (genealogias de Cristo, em Eusébio, HE I,7): a conferir; Mt 1,5 (Rute) como tema da genealogia: Crisóstomo hom. 3 (ver rt-gregos-crisostomo.py).')
C.pista(1, G, 'Nestorianos e miafisitas, só pista: Isho`dad de Merv (comentário a Rute, ed. Gibson), Teodoro bar Koni (Livro dos Escólios), Teodoro de Mopsuéstia e Diodoro de Tarso (possíveis fragmentos de catena sobre Rute, não localizados); Jacó de Sarug (memre de Bedjan) e Dionísio bar Salibi (comentário a Rute).')
C.gravar_extras(G)
C.finalizar()
print('pistas e ausências gravadas')
