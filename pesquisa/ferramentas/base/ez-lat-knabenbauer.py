"""J. Knabenbauer SJ, Commentarius in Ezechielem prophetam (Cursus Scripturae Sacrae, Paris 1890; OCR do archive.org commentariusine00knabgoog).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-knabenbauer.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
NOME = 'knab_ez2_djvu.txt'
C.baixar('https://archive.org/download/commentariusine00knabgoog/commentariusine00knabgoog_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^(?:[a-f]\).{3,90}?[ .(]|\W{0,3}(?:\d{1,4}\W{1,5})?Ez\.? *)(\d{1,2}), *\d')
B = next((i for i in range(25000, len(L)) if re.match(r'^\W*INDEX', L[i])), len(L))
por = T.por_ocr(NOME, 1100, B, titulo=TIT, bonus=30, passo=20)
T.gravar('knabenbauer-commentarius-in-ezechielem', 'Joseph Knabenbauer SJ (1839–1911)', 'Commentarius in Ezechielem prophetam', por,
         'Cursus Scripturae Sacrae, Paris, Lethielleux, 1890', 'https://archive.org/details/commentariusine00knabgoog',
         'OCR sem correção (hebraico e grego ilegíveis). Corte pelos títulos correntes «Ez. N, v» e pelos trigramas da Vulgata, com folga.', bordas=False)
