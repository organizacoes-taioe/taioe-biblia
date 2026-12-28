"""Dionísio Cartuxo, Enarratio in Danielem (Opera omnia, t. 10; OCR do archive.org operaomniainunum10deni).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-dionisio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
NOME = 'dionisio_opera10_djvu.txt'
C.baixar('https://archive.org/download/operaomniainunum10deni/operaomniainunum10deni_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^.{0,8}ENARRAT\S+\s+I\S\s+C\S{1,3}\s+([IVXLl1 ]{1,9}?)[.,]?\s+D\S?N')
por = T.por_ocr(NOME, 272, 20767, titulo=TIT, bonus=40, folga=(40, 15), passo=20)
T.gravar('dionisio-enarratio-in-danielem', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in Danielem prophetam', por,
         'Opera omnia, t. 10, Montreuil, 1900', 'https://archive.org/details/operaomniainunum10deni',
         'OCR sem correção. Corte pelos títulos de página «in cap. N Danielis» e pelos trigramas da Vulgata, com folga.', bordas=False)
