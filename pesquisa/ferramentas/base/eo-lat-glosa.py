"""Glosa ordinária, interlinear e Lira sobre o Eclesiástico (Veneza 1603, t. III; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-glosa.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C
NOME, FIM = 'glossa_1603_03_djvu.txt', 330780
ini = T.segmentar(T.linhas(NOME), 291380, FIM, 15, C.CAPS)
MAO = {12: 299683, 13: 300066, 15: 301340, 16: 302071, 18: 303686, 19: 304509, 25: 310470, 26: 311255, 29: 313334, 30: 314092, 33: 315917, 34: 316661, 36: 318175, 37: 318970, 47: 327250, 48: 327964}  # começos conferidos no OCR (título ou lema do v. 1), depois da auditoria
ini.update(MAO)
tr = {c: (ini[c], ini[c + 1] - 1 if c < 51 else FIM) for c in C.CAPS}
T.ocr(NOME, 'glosa-ordinaria-lira', 'Glosa ordinária e Nicolau de Lira', 'Biblia cum Glossa ordinaria et Postilla (Ecclesiasticus)', tr, 'Veneza, 1603, t. III', 'https://archive.org/details/bibliorumsacroru03strauoft',
      'O corte é pelo lema (trigramas da Vulgata antiga, por blocos de 15 linhas), com folga de 30 linhas de cada lado. Três colunas misturadas (texto, glosas e Lira); OCR ruim. O cap. 1 traz o prólogo de Rabano.', folga=30, justos=MAO, aprox=[25, 26, 33, 34])
