"""Glosa e Lira, Super Baruch (Veneza 1603, t. IV; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-glosa-lira.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("br", "glossa_1603_04_djvu.txt", {1: (148480, 149069), 2: (149069, 149682), 3: (149682, 150217), 4: (150217, 150765), 5: (150765, 150945), 6: (150945, 151741)})
T.gravar("br", "glosa-lira-1603", "Glosa ordinaria com Nicolau de Lira († 1349)", "Biblia sacra cum Glossa ordinaria et Postilla, t. IV, Super Baruch", por, "Veneza, 1603, t. IV", "https://archive.org/details/bibliorumsacror04strauoft", "OCR ruim, colunas misturadas: conferir na imagem.")
