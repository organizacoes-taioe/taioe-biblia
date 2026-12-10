"""Santo Efrém (atribuído), obras de Assemani (Opera Syriaca et Latina I, Roma 1737): há comentário a Rute? NÃO. Confirma a ausência e registra a pista.

    python3 -I -X utf8 pesquisa/ferramentas/base/rt-gregos-efrem.py

O OCR do archive.org «assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1» (cache: efrem_djvu.txt, 2 MB, copiado de cache/juizes) traz as explicações de Gênesis a Juízes
(In librum Judicum Explanatio termina na linha 62996) e começa logo «IN SAMUELEM… EXPLANATIO» (linha ~62997): o comentário atribuído a Efrém salta de Juízes a Samuel, sem Rute.
Os hinos de Efrém que citam Rute (Hinos da Natividade, 1) estão no Digital Syriac Corpus e saem de `rt-ori-siriaco.py` (Rt 3).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
import urllib.parse as up
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
L = C.ler(C.baixar(OCR, 'efrem_djvu.txt', minimo=100000)).split('\n')
assert 'IN LIBRUM JUDICUM' in L[58279]
sam = next(i for i in range(62900, 63100) if 'SAMT' in L[i] or 'IN SAMUELEM' in L[i])
ruth = [i + 1 for i in range(58279, 62996) if re.search(r'\bIN RUTH\b|LIBRUM RUTH|CAP\. I\. *\n?Ruth', L[i])]
print('IN SAMUELEM na linha', sam + 1, '; títulos «Ruth» entre Juízes e Samuel:', ruth)
for cap in C.CAPS:
    C.ausente(cap, 'gregos-efrem', 'Efrém (atribuído), Explanationes de Assemani (Opera Syriaca et Latina I, Roma 1737): não há comentário a Rute; o corpo salta de Juízes para Samuel (OCR do archive.org conferido).')
C.pista(4, 'gregos-efrem', 'Efrém, Hinos da Natividade (ed. Beck, CSCO 186/187): Tamar, Raab e Rute na genealogia de Cristo; só o hino 1 (Rt 3) está no Digital Syriac Corpus (nº 549); os outros hinos (De Nativitate 9?, De Ecclesia, De Virginitate) a conferir na edição de Beck (CSCO), não baixada.')
C.pista(1, 'gregos-efrem', 'Efrém, Comentário ao Diatessaron (Mt 1,3-6, as quatro mulheres): armênio/siríaco, tradução latina de Leloir (CSCO 137, 145); a conferir; só pista.')
C.gravar_extras('gregos-efrem')
C.finalizar()
