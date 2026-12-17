"""Santo Efrém, o Sírio (atribuído): NÃO há comentário a Paralipômenos no tomo I do Assemani (Opera Syriaca et Latina, Roma 1737; OCR do archive.org, cache efrem_djvu.txt em cache/1samuel).

    python3 -I -X utf8 1cr-ori-efrem.py

O tomo traz explicações a Gênesis…Deuteronômio, Juízes, 2 Samuel, 2 Reis e outros; confere-se no OCR que não há título «PARALIPOMENON» nem «CHRONIC». Grava só ausentes e pistas.
Os achados de Efrém por citação da Peshitta (Hinos, Discursos a Hipácio etc.) estão em 1cr-ori-siriaco.py.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_gregos as G, _1cronicas_comum as C

t = C.ler(C.baixar('https://archive.org/download/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1/Assemani%20et%20alii%201732-1746%20-%20Ephraem%20Syri%20opera%20omnia%20Syr%201_djvu.txt', 'efrem_djvu.txt', minimo=100000))
n = len(re.findall(r'(?i)paralipom|chronic', t))
tit = len(re.findall(r'(?im)^IN .*(PARALIPOM|CHRONIC)', t))
print(f'menções a Paralipomenon/Chronic no OCR: {n}; títulos «IN … PARALIPOMENON»: {tit}')
GR = 'ori-efrem'
for cap in C.CAPS:
    C.ausente(cap, GR, 'Efrém, o Sírio (Assemani, Opera Syriaca et Latina I): sem comentário a Paralipômenos (nenhum título «In … Paralipomenon» no tomo); ver os achados por citação em ori-siriaco.')
C.pista(1, GR, 'Efrém, Commentarii in Genesim (Assemani; Beck CSCO 152–153): as genealogias de Gn 5 e 10 que 1 Cr 1 repete; ver a base de Gênesis. O comentário de Efrém a «Paralipômenos» citado por Dionísio bar Salibi não se conservou; pista.')
C.pista(17, GR, 'Efrém, Hinos sobre a Natividade e a Virgindade: a promessa a Davi (1 Cr 17; paralelo 2 Sm 7), «tua casa e teu reino ficarão firmes para sempre» aplicada a Cristo; ver a base de 2 Samuel 7; não varrido.')
C.pista(21, GR, 'Efrém, Hinos de Nísibis e sobre a Fé: Davi, o recenseamento e a peste; procurar em CSCO (Beck); não varrido.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('1cr-ori-efrem', 'Efrém, o Sírio (Assemani I): sem comentário a Paralipômenos', [], [], 'nenhum arquivo: a obra não cobre 1 Cr; só ausentes e pistas')
