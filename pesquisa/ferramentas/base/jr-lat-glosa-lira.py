"""Biblia sacra cum Glossa ordinaria, Postilla de Nicolau de Lira e Additiones, t. IV (Veneza 1603; OCR do archive.org, ruim), Jeremias.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-glosa-lira.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'glossa_1603_04_djvu.txt'
# o 38 não saiu pelos trigramas: título CAP. XXXVIII (linha 120340) e XXXIX (120962) vistos no OCR
r = T.segmentar(T.linhas(NOME), 83600, 132830, 40, list(range(1, 53)), titulo=T.CAP_RE, bonus=25)
r.update({38: 120295, 39: 120961})
por = T.por_ocr(NOME, 83600, 132830, titulo=T.CAP_RE, folga=(60, 60), fixos=r)
# títulos «CAP.» vistos no OCR
T.acertar(por, NOME, {21: (105797, 106140), 39: (120960, 121347), 43: (122676, 122908), 45: (123553, 123787)})
T.gravar('glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)', 'Biblia sacra cum Glossa ordinaria et Postilla, t. IV, Super Ieremiam', por,
         'Veneza, 1603, t. IV', 'https://archive.org/details/bibliorumsacror04strauoft',
         'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem. Corte por trigramas da Vulgata e títulos CAP.', bordas=False)
