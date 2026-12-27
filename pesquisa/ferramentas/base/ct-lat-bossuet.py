"""Bossuet, notas sobre o Cântico (Libri Salomonis, 1732; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-bossuet.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
ini = [16800, 18150, 18760, 19090, 19740, 20090, 20750, 21400]
T.ocr('bossuet_1732_djvu.txt', 'bossuet-canticum', 'J.-B. Bossuet', 'In Canticum canticorum (Libri Salomonis)',
      [(c, ini[c - 1], (ini[c] + 40) if c < 8 else 22680) for c in range(1, 9)], 'Veneza, 1732', 'https://archive.org/details/bub_gb_nboTmYFdmqkC',
      'O cap. 1 inclui o prefácio; fronteiras conferidas por blocos com o texto da Vulgata (podem sobrar algumas linhas do vizinho).')
