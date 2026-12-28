"""Hugo de São Caro, Super Threnos (Opera, t. IV, 1669; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-hugo-sc.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("lm", "hugo_bub_gb_78lz_oucS0QC.txt", {1: (122870, 127031), 2: (127031, 129640), 3: (129515, 131963), 4: (131963, 134066), 5: (134066, 135181)})
T.gravar("lm", "hugo-de-sao-caro-postilla", "Hugo de São Caro (c. 1200–1263)", "Postilla super Threnos", por, "Opera omnia, t. IV, 1669", "https://archive.org/details/bub_gb_78lz_oucS0QC", "OCR sem correção, duas colunas. A passagem do cap. 2 ao 3 é aproximada (há sobreposição).")
