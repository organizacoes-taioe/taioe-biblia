"""Biblia sacra cum Glossa ordinaria, Postilla de Nicolau de Lira e Additiones, t. IV (Veneza 1603; OCR do archive.org, ruim), Ezequiel.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-glosa-lira.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
NOME = 'glossa_1603_04_djvu.txt'
por = T.por_ocr(NOME, 151700, 214700, titulo=T.CAP_RE, bonus=25, passo=40, folga=(60, 60))
T.gravar('glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)', 'Biblia sacra cum Glossa ordinaria et Postilla, t. IV, Super Ezechielem', por,
         'Veneza, 1603, t. IV', 'https://archive.org/details/bibliorumsacror04strauoft',
         'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem. Corte por trigramas da Vulgata e títulos CAP.', bordas=False)
