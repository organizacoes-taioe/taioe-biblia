"""Hugo de São Caro, Postilla super Ecclesiasticum (Opera, t. III, Veneza 1754; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-hugo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C
NOME, FIM = 'hugo_t3_1754_djvu.txt', 115450
ini = T.segmentar(T.linhas(NOME), 71590, FIM, 15, C.CAPS)
MAO = {3: 73413, 4: 74273, 8: 77919, 9: 78579, 14: 83007, 15: 83784, 16: 84205, 42: 108018, 43: 108809}  # começos conferidos no OCR (título ou lema do v. 1), depois da auditoria
ini.update(MAO)
tr = {c: (ini[c], ini[c + 1] - 1 if c < 51 else FIM) for c in C.CAPS}
T.ocr(NOME, 'hugo-sao-caro-postilla', 'Hugo de São Caro', 'Postilla super Ecclesiasticum', tr, 'Veneza, 1754, t. III', 'https://archive.org/details/bub_gb_7_vY32B4lvYC',
      'O corte é pelo lema (trigramas da Vulgata antiga, por blocos de 15 linhas), com folga de 20 linhas de cada lado. Duas colunas misturadas no OCR. O cap. 1 traz os prólogos.', folga=20, justos=MAO, aprox=[9])
