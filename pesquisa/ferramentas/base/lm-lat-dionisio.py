"""Dionísio Cartuxo, Enarratio in Threnos (Opera omnia, t. 9; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-dionisio.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("lm", "dionisio_opera9_djvu.txt", {1: (34154, 36334), 2: (36334, 37501), 3: (37501, 39557), 4: (39557, 40303), 5: (40303, 41100)})
T.gravar("lm", "dionisio-enarratio", "Dionísio Cartuxo (1402–1471)", "Enarratio in Threnos Jeremiae", por, "Opera omnia, t. 9, 1899–1900", "https://archive.org/details/operaomniainunum09deni", "OCR sem correção. Corte pelos títulos ARTICULUS.")
