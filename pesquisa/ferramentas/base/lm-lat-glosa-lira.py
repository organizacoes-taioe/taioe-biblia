"""Glosa ordinaria e Lira, Super Threnos (Veneza 1603, t. IV; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-glosa-lira.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("lm", "glossa_1603_04_djvu.txt", {1: (132830, 136677), 2: (136677, 140027), 3: (140027, 144132), 4: (144132, 147254), 5: (147254, 148550)})
T.gravar("lm", "glosa-lira-1603", "Glosa ordinaria com Nicolau de Lira († 1349)", "Biblia sacra cum Glossa ordinaria et Postilla, t. IV, Super Threnos", por, "Veneza, 1603, t. IV", "https://archive.org/details/bibliorumsacror04strauoft", "OCR ruim, colunas da Glosa e da Postilla misturadas: conferir na imagem. É a Glosa ordinária das Lamentações (a PL 114 a omite).")
