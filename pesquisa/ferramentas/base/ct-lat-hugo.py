"""Hugo de São Caro, Postilla in Cantica (t. III, 1754; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-hugo.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
cab = {1: 43950, 2: 46562, 3: 49197, 4: 50554, 5: 52982, 6: 54631, 7: 55425, 8: 55825}
fim = 56982
ini = {c: (l if c in (1, 3, 4, 5) else l - 420) for c, l in cab.items()}
ini[3] -= 30
T.ocr('hugo_t3_1754_djvu.txt', 'hugo-sao-caro-postilla', 'Hugo de São Caro', 'Postilla in Cantica canticorum',
      [(c, ini[c], (cab[c + 1] + 30) if c < 8 else fim) for c in range(1, 9)], 'Veneza, 1754, t. III', 'https://archive.org/details/bub_gb_7_vY32B4lvYC',
      'Cortado com folga de cerca de uma página para cada lado.')
