"""Knabenbauer, In Danielem, Lamentationes et Baruch (1891; OCR): Lamentações.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-knabenbauer.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
C, _ = T.livro("lm")
C.baixar("https://archive.org/download/commentariusind01knabgoog/commentariusind01knabgoog_djvu.txt", "knabenbauer_daniel_lam_bar_djvu.txt", minimo=500000)
por = T.faixas("lm", "knabenbauer_daniel_lam_bar_djvu.txt", {1: (18737, 20386), 2: (20384, 21072), 3: (21068, 21800), 4: (21795, 22182), 5: (22182, 22526)})
T.gravar("lm", "knabenbauer-commentarius", "Joseph Knabenbauer SJ (1839–1911)", "Commentarius in Lamentationes", por, "Cursus Scripturae Sacrae, Paris, 1891", "https://archive.org/details/commentariusind01knabgoog", "OCR sem correção. A introdução ao livro vai no cap. 1.")
