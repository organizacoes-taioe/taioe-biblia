"""J. Knabenbauer SJ, Commentarius in Ieremiam prophetam (Cursus Scripturae Sacrae, Paris 1889; OCR do archive.org commentariusinie0025jose).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-knabenbauer.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'knabenbauer_jeremiam_djvu.txt'
C.baixar('https://archive.org/download/commentariusinie0025jose/commentariusinie0025jose_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
# títulos de seção «b) Conterentur … 13, 12-17.» e títulos correntes «Ier. 2, 25»
TIT = re.compile(r'^(?:[a-f]\).{3,90}?[ .(]|\W{0,3}(?:\d{1,4}\W{1,5})?I[ec][rn]\.? *)(\d{1,2}), *\d')
A, B = 1190, next(i for i in range(40000, len(L)) if 'INDEX' in L[i])
por = T.por_ocr(NOME, A, B, titulo=TIT, bonus=30)
T.gravar('knabenbauer-commentarius-in-ieremiam', 'Joseph Knabenbauer SJ (1839–1911)', 'Commentarius in Ieremiam prophetam', por,
         'Cursus Scripturae Sacrae, Paris, Lethielleux, 1889', 'https://archive.org/details/commentariusinie0025jose',
         'OCR sem correção (hebraico e grego ilegíveis). Corte pelos títulos correntes «Ier. N, v» e pelos trigramas da Vulgata, com folga.', bordas=False)
