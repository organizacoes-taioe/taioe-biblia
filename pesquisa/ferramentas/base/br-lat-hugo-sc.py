"""Hugo de São Caro, Super Baruch (Opera, t. IV, 1669; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-hugo-sc.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("br", "hugo_bub_gb_78lz_oucS0QC.txt", {1: (135181, 135763), 2: (135763, 136441), 3: (136441, 137337), 4: (137337, 138143), 5: (138143, 138570), 6: (138570, 140060)})
T.gravar("br", "hugo-de-sao-caro-postilla", "Hugo de São Caro (c. 1200–1263)", "Postilla super Baruch", por, "Opera omnia, t. IV, 1669", "https://archive.org/details/bub_gb_78lz_oucS0QC", "OCR sem correção, duas colunas.")
