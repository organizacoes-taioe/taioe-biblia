"""Glosa ordinária, interlinear e Lira sobre o Cântico (Bibliorum sacrorum 1603, t. III; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-glosa.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
ini = [267390, 269180, 270520, 271490, 272690, 274190, 275225, 276170]
fim = 277628
T.ocr('glossa_1603_03_djvu.txt', 'glosa-ordinaria-lira', 'Glosa ordinária e Nicolau de Lira', 'Biblia cum Glossa ordinaria et Postilla (Canticum)',
      [(c, ini[c - 1], (ini[c] + 30) if c < 8 else fim) for c in range(1, 9)], 'Veneza, 1603, t. III', 'https://archive.org/details/bibliorumsacroru03strauoft',
      'Três colunas misturadas (texto, glosas e Lira).')
