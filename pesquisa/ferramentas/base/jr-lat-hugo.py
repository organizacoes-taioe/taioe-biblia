"""Hugo de São Caro, Postilla super Ieremiam (Opera omnia, t. IV, ed. de 1669; OCR do archive.org bub_gb_78lz_oucS0QC).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-hugo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'hugo_bub_gb_78lz_oucS0QC.txt'
C.baixar('https://archive.org/download/bub_gb_78lz_oucS0QC/bub_gb_78lz_oucS0QC_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^.{0,25}?(?:E ?X ?P\w*\s*\S*\s*)?C ?A ?[PT]\.?\s*([IVXL][IVXLl1 T/]{0,9})\W{0,4}$')
por = T.por_ocr(NOME, 76628, 122870, titulo=TIT, bonus=25, passo=40, folga=(50, 50))
T.gravar('hugo-postilla-super-jeremiam', 'Hugo de São Caro (c. 1200–1263)', 'Postilla super Ieremiam', por,
         'Opera omnia, t. IV, ed. de 1669', 'https://archive.org/details/bub_gb_78lz_oucS0QC',
         'OCR sem correção, duas colunas: conferir na imagem. Corte por trigramas da Vulgata e títulos «Expositio cap.».', bordas=False)
