"""Cornélio a Lápide, Commentaria in Threnos (Vivès, t. XII; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-lapide.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("lm", "lapide_commentariainscr12lapi_djvu.txt", {1: (50170, 54185), 2: (54185, 56413), 3: (56413, 60350), 4: (60350, 62621), 5: (62621, 63201)})
T.gravar("lm", "lapide-commentaria", "Cornélio a Lápide (1567–1637)", "Commentaria in Threnos", por, "Paris, Vivès, t. XII, 1866", "https://archive.org/details/commentariainscr12lapi", "OCR sem correção. O prólogo vai no cap. 1. Arquivos longos: ler por lema.")
