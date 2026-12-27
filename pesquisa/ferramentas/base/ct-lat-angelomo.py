"""Angelomo de Luxeuil, Enarrationes in Cantica (PL 115) (OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-angelomo.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
C.baixar('https://archive.org/download/patrologiaecur115mign/patrologiaecur115mign_djvu.txt', 'pl115_djvu.txt', minimo=100000)
# linhas do _djvu.txt (índice 0) onde começa cada capítulo (o nosso) e onde a obra acaba
cortes = [(1, 41400, 43302), (2, 43302, 44362), (3, 44362, 44732), (4, 44732, 45089), (5, 45089, 45564), (6, 45564, 45744), (7, 45744, 46094), (8, 46094, 46500)]
T.ocr('pl115_djvu.txt', 'angelomo-enarrationes', 'Angelomo de Luxeuil', 'Enarrationes in Cantica canticorum', cortes, 'PL 115', 'https://archive.org/details/patrologiaecur115mign', 'O cap. 1 inclui o prefácio. Caps. pela Vulgata antiga; o fim do 5 e do 6 pode trazer Ct 6,1 e 7,1.')
