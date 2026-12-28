"""Gaspar Sánchez SJ, In Ieremiam prophetam commentarii cum paraphrasi (1618; OCR do archive.org bub_gb_WkuC0Ru_DNUC).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-sanchez.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'sanchez_ieremiam_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_WkuC0Ru_DNUC/bub_gb_WkuC0Ru_DNUC_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^\W{0,3}ARG\w{0,8}\W+CAP\w{1,6}\W+([IVXLl1][IVXLl1 ]{0,10})')
A = 3000
B = next(i for i in range(95000, 96000) if 'LAMENTATION' in L[i])
por = T.por_ocr(NOME, A, B, titulo=TIT, bonus=60)
T.gravar('sanchez-commentarii-in-ieremiam', 'Gaspar Sánchez SJ (1554–1628)', 'In Ieremiam prophetam commentarii cum paraphrasi', por,
         '1618', 'https://archive.org/details/bub_gb_WkuC0Ru_DNUC',
         'OCR sem correção. Corte pelos títulos «Argumentum capitis» e pelos trigramas da Vulgata, com folga. O prólogo fica fora.', bordas=False)
