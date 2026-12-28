"""Cornélio a Lápide, In Baruch (Vivès, t. XII; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-lapide.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("br", "lapide_commentariainscr12lapi_djvu.txt", {1: (63201, 64144), 2: (64144, 64783), 3: (64783, 66688), 4: (66688, 67271), 5: (67271, 67962), 6: (67962, 69783)})
T.gravar("br", "lapide-commentaria", "Cornélio a Lápide (1567–1637)", "Commentaria in Baruch", por, "Paris, Vivès, t. XII, 1866", "https://archive.org/details/commentariainscr12lapi", "OCR sem correção. O prólogo vai no cap. 1.")
