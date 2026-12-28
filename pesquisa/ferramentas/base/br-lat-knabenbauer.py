"""Knabenbauer, In Baruch (1891; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-knabenbauer.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("br", "knabenbauer_daniel_lam_bar_djvu.txt", {1: (22526, 23930), 2: (23870, 24477), 3: (24477, 25300), 4: (25270, 25690), 5: (25660, 25886), 6: (25886, 26878)})
T.gravar("br", "knabenbauer-commentarius", "Joseph Knabenbauer SJ (1839–1911)", "Commentarius in Baruch", por, "Cursus Scripturae Sacrae, Paris, 1891", "https://archive.org/details/commentariusind01knabgoog", "OCR sem correção. A introdução vai no cap. 1. Passagens entre capítulos pelos títulos de página (há sobreposição).")
