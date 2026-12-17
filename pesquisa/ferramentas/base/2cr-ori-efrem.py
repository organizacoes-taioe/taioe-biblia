"""Santo Efrém, o Sírio (atribuído): NÃO há comentário a Paralipômenos no tomo I do Assemani (Opera Syriaca et Latina, Roma 1737; OCR do archive.org, cache efrem_djvu.txt em cache/1samuel).

    python3 -I -X utf8 2cr-ori-efrem.py

O tomo traz explicações a Gênesis…Deuteronômio, Juízes, 2 Samuel, 2 Reis e outros; confere-se no OCR que não há título «PARALIPOMENON» nem «CHRONIC». Grava só ausentes e pistas.
Os achados de Efrém por citação da Peshitta (Hinos, Discursos a Hipácio etc.) estão em 2cr-ori-siriaco.py.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_gregos as G, _2cronicas_comum as C

t = C.ler(C.baixar('https://archive.org/download/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1/Assemani%20et%20alii%201732-1746%20-%20Ephraem%20Syri%20opera%20omnia%20Syr%201_djvu.txt', 'efrem_djvu.txt', minimo=100000))
n = len(re.findall(r'(?i)paralipom|chronic', t))
tit = len(re.findall(r'(?im)^IN .*(PARALIPOM|CHRONIC)', t))
print(f'menções a Paralipomenon/Chronic no OCR: {n}; títulos «IN … PARALIPOMENON»: {tit}')
GR = 'ori-efrem'
for cap in C.CAPS:
    C.ausente(cap, GR, 'Efrém, o Sírio (Assemani, Opera Syriaca et Latina I): sem comentário a Paralipômenos (nenhum título «In … Paralipomenon» no tomo); ver os achados por citação em ori-siriaco.')
C.pista(33, GR, 'Efrém, Hinos de Nísibis e Sermo de Manasse? (a Oração de Manassés é de tradição siríaca; Didascalia, cap. 7): Manassés cativo e convertido (2 Cr 33,11-13); procurar em CSCO (Beck) e na Peshitta; não varrido. Ver ori-siriaco.')
C.pista(36, GR, 'Efrém, Commentarii in Ieremiam (perdido) e Hinos sobre a Ressurreição: o cativeiro de Babilônia e o edito de Ciro (2 Cr 36,22-23; Esd 1); o comentário de Efrém a Paralipômenos citado em catenas siríacas não se conservou; pista.')
C.pista(1, GR, 'Efrém, Comm. in Exodum e Hinos sobre a Fé: Salomão e o pedido de sabedoria (2 Cr 1,7-12; paralelo 1 Rs 3); ver a base de 1 Reis 3; não varrido.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('2cr-ori-efrem', 'Efrém, o Sírio (Assemani I): sem comentário a Paralipômenos', [], [], 'nenhum arquivo: a obra não cobre 2 Cr; só ausentes e pistas')
