"""Bossuet, Ecclesiasticus com notas (Libri Salomonis, Veneza 1732; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-bossuet.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C
NOME, FIM = 'bossuet_1732_djvu.txt', 54800
ini = T.segmentar(T.linhas(NOME), 28429, FIM, 10, C.CAPS)
tr = {c: (ini[c], ini[c + 1] - 1 if c < 51 else FIM) for c in C.CAPS}
T.ocr(NOME, 'bossuet-ecclesiasticus', 'J.-B. Bossuet', 'Ecclesiasticus cum notis (Libri Salomonis)', tr, 'Veneza, 1732', 'https://archive.org/details/bub_gb_nboTmYFdmqkC',
      'O corte é pelo lema (trigramas da Vulgata antiga, por blocos de 10 linhas), com folga de 10 linhas de cada lado. Traz o texto grego-sixtino em latim ao lado da Vulgata, com as notas embaixo. O cap. 1 traz o prefácio ao livro.', folga=10)
