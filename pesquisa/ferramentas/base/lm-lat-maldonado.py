"""Maldonado, In Lamentationes (1611; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-maldonado.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("lm", "maldonado_bub_gb_8j4zAlz1BPIC_djvu.txt", {1: (15484, 16137), 2: (16137, 16501), 3: (16501, 17120), 4: (17120, 17400), 5: (17400, 17537)})
T.gravar("lm", "maldonado-commentarii", "João Maldonado SJ (1533–1583)", "Commentarii in Lamentationes", por, "1611", "https://archive.org/details/bub_gb_8j4zAlz1BPIC", "OCR sem correção. Corte pelos títulos CAPVT.")
