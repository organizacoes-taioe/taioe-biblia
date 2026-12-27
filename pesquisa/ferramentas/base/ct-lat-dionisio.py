"""Dionísio Cartuxo, Enarratio in Canticum canticorum (1555; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-dionisio.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
ini = [23870, 25880, 27465, 28244, 29588, 30690, 31540, 32440]
fim = 33452
T.ocr('dionisio_1555_sap_djvu.txt', 'dionisio-cartuxo-enarratio', 'Dionísio Cartuxo', 'Enarratio in Canticum canticorum',
      [(c, ini[c - 1], ini[c] if c < 8 else fim) for c in range(1, 9)], 'Colônia, 1555', 'https://archive.org/details/ARes21116',
      'Começo dos caps. 2, 6 e 8 inferido pelos cabeçalhos corridos (conferir).')
