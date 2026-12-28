"""Maldonado, In Baruch (1611; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-maldonado.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("br", "maldonado_bub_gb_8j4zAlz1BPIC_djvu.txt", {1: (17537, 17970), 2: (17830, 18308), 3: (18308, 18785), 4: (18785, 19243), 5: (19243, 19409), 6: (19409, 20067)})
T.gravar("br", "maldonado-commentarii", "João Maldonado SJ (1533–1583)", "Commentarii in Baruch", por, "1611", "https://archive.org/details/bub_gb_8j4zAlz1BPIC", "OCR sem correção. Passagem do cap. 1 ao 2 aproximada (com sobreposição).")
