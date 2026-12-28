"""J. Knabenbauer SJ, Commentarius in Danielem prophetam (Cursus Scripturae Sacrae, Paris 1891; OCR do archive.org commentariusind01knabgoog).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-knabenbauer.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
NOME = 'knabenbauer_daniel_lam_bar_djvu.txt'
C.baixar('https://archive.org/download/commentariusind01knabgoog/commentariusind01knabgoog_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
# títulos de seção «a) Confunduntur magi 2, 1-13.» e títulos correntes «DAN. 7, 1-9»; o comentário começa em «Anno tertio regni»
TIT = re.compile(r'^(?:[a-f]\).{3,80}?[ .]|.{0,12}D[Aa][NnXxVv]\.? *)(\d{1,2}), *\d')
A = 3400
por = T.por_ocr(NOME, A, 18736, titulo=TIT, bonus=30, passo=20)
T.gravar('knabenbauer-commentarius-in-danielem', 'Joseph Knabenbauer SJ (1839–1911)', 'Commentarius in Danielem prophetam', por,
         'Cursus Scripturae Sacrae, Paris, Lethielleux, 1891', 'https://archive.org/details/commentariusind01knabgoog',
         'OCR sem correção (hebraico e grego ilegíveis). Corte pelos títulos «Dan. N, v» e pelos trigramas da Vulgata, com folga.', bordas=False)
