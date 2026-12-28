"""Gaspar Sánchez SJ, In Ezechielem prophetam commentarii (In Ezechielem et Danielem, 1619; OCR do archive.org bub_gb_VskqlG6tbU8C).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-sanchez.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
NOME = 'sanchez_ez_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_VskqlG6tbU8C/bub_gb_VskqlG6tbU8C_djvu.txt', NOME, minimo=1000000)
# linhas (1-based) dos títulos «IN CAPVT <ordinal>» e «CAPVT V»
FIXOS = {1: 2028, 2: 5869, 3: 7251, 5: 14477, 7: 17375, 10: 22684, 12: 25456, 13: 27438, 14: 29708, 16: 31841, 17: 41449, 18: 43247, 19: 45325,
         21: 51031, 22: 54219, 23: 55997, 24: 61629, 25: 64048, 26: 65212, 27: 66891, 28: 69862, 29: 71860, 30: 73281, 31: 74269, 32: 75388,
         33: 77326, 34: 78746, 35: 80994, 36: 81691, 37: 84379, 38: 86326, 40: 90409}
L = T.linhas(NOME)
B = next(i for i in range(115000, 116000) if 'DANIELEM' in L[i])
por = T.por_ocr(NOME, 2000, B, fixos={c: n - 1 for c, n in FIXOS.items()}, titulo=T.CAP_RE, folga=(30, 20))
T.gravar('sanchez-commentarii-in-ezechielem', 'Gaspar Sánchez SJ (1554–1628)', 'In Ezechielem prophetam commentarii cum paraphrasi', por,
         '1619', 'https://archive.org/details/bub_gb_VskqlG6tbU8C',
         'OCR sem correção. Corte pelos títulos «In caput …»; 4, 6, 8, 9, 11, 15, 20, 39 e 41–48 pelos trigramas da Vulgata, com folga.', bordas=False)
