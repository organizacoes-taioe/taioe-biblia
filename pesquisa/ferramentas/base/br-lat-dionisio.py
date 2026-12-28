"""Dionísio Cartuxo, Enarratio in Baruch (Opera omnia, t. 9; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-dionisio.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("br", "dionisio_opera9_djvu.txt", {1: (41100, 41540), 2: (41540, 41877), 3: (41877, 42628), 4: (42628, 43055), 5: (43055, 43299), 6: (43299, 43990)})
T.gravar("br", "dionisio-enarratio", "Dionísio Cartuxo (1402–1471)", "Enarratio in librum Baruch", por, "Opera omnia, t. 9, 1899–1900", "https://archive.org/details/operaomniainunum09deni", "OCR sem correção. Corte pelos títulos ARTICULUS.")
