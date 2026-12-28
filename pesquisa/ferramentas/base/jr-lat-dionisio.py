"""Dionísio Cartuxo, Enarratio in Ieremiam (Opera omnia, t. 9; OCR do archive.org operaomniainunum09deni).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-dionisio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'dionisio_opera9_djvu.txt'
C.baixar('https://archive.org/download/operaomniainunum09deni/operaomniainunum09deni_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^.{0,8}ENARRAT\S+\s+I\S\s+C\S{1,3}\s+([IVXLl1 ]{1,9}?)[.,]?\s+[J\]T]E')
A = next(i for i, l in enumerate(L) if TIT.match(l)) - 140
B = next(i for i, l in enumerate(L) if 'THRENORUM' in l and 'ENARRATIO' in l)
por = T.por_ocr(NOME, max(0, A), B, titulo=TIT, bonus=40, folga=(90, 30))
# «Expositio capituli …» vistas no OCR (41–43 e 45)
T.acertar(por, NOME, {41: (28258, 28387), 43: (28522, 28607), 44: (28607, 28835), 45: (28835, 28905)})
T.gravar('dionisio-enarratio-in-jeremiam', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in Ieremiam prophetam', por,
         'Opera omnia, t. 9, Montreuil, 1899–1900', 'https://archive.org/details/operaomniainunum09deni',
         'OCR sem correção. Corte pelos títulos de página «in cap. N Jeremiae» e pelos trigramas da Vulgata, com folga (o começo pode estar na página anterior).', bordas=False)
