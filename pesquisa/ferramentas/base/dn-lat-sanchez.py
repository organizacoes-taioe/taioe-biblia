"""Gaspar Sánchez SJ, In Danielem prophetam commentarii (In Ezechielem et Danielem, 1619; OCR do archive.org bub_gb_VskqlG6tbU8C).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-sanchez.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
NOME = 'sanchez_ez_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_VskqlG6tbU8C/bub_gb_VskqlG6tbU8C_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
# linhas (1-based) dos títulos «IN CAPVT <ordinal>»
FIXOS = {1: 118555, 2: 120596, 3: 125118, 4: 131379, 5: 134977, 8: 144889, 9: 148170, 10: 154425, 11: 158255, 12: 163976, 13: 166139, 14: 168970}
B = next((i for i in range(170000, len(L)) if re.match(r'^\W*INDEX', L[i])), len(L))
por = T.por_ocr(NOME, 118000, B, fixos={c: n - 1 for c, n in FIXOS.items()}, titulo=T.CAP_RE, folga=(10, 8))
T.gravar('sanchez-commentarii-in-danielem', 'Gaspar Sánchez SJ (1554–1628)', 'In Danielem prophetam commentarii cum paraphrasi', por,
         '1619', 'https://archive.org/details/bub_gb_VskqlG6tbU8C',
         'OCR sem correção. Corte pelos títulos «In caput …»; 6 e 7 pelos trigramas. O prólogo fica fora.', bordas=False)
