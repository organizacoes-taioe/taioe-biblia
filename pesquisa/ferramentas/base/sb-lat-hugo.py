"""Hugo de São Caro, Postilla super librum Sapientiae (Opera, t. III, Veneza 1754; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-hugo.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
ini = [56969, 57851, 58503, 59186, 59726, 60682, 61604, 62900, 63672, 64562, 65160, 66105, 66675, 67117, 67958, 68620, 69482, 70228, 71016]
T.ocr('hugo_t3_1754_djvu.txt', 'hugo-sao-caro-postilla', 'Hugo de São Caro', 'Postilla super librum Sapientiae',
      {c: l for c, l in enumerate(ini, 1)}, 71590, 'Veneza, 1754, t. III', 'https://archive.org/details/bub_gb_7_vY32B4lvYC',
      'Cortado pelos títulos CAP., com folga de cerca de meia página de cada lado. Duas colunas misturadas no OCR.', folga=40)
