"""Haimo de Auxerre, Enarratio in Cantica (PL 117) (OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-haimo.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
C.baixar('https://archive.org/download/patrologiaecursu0117mign/patrologiaecursu0117mign_djvu.txt', 'pl117_djvu.txt', minimo=100000)
# linhas do _djvu.txt (índice 0) onde começa cada capítulo (o nosso) e onde a obra acaba
cortes = [(1, 21100, 21602), (2, 21602, 22145), (3, 22145, 22559), (4, 22559, 23377), (5, 23377, 24067), (6, 24067, 24533), (7, 24533, 25106), (8, 25106, 26192)]
T.ocr('pl117_djvu.txt', 'haimo-enarratio', 'Haimo de Auxerre', 'Enarratio in Cantica canticorum', cortes, 'PL 117', 'https://archive.org/details/patrologiaecursu0117mign', 'O mesmo texto corre sob o nome de Cassiodoro (PL 70). Capítulos pela Vulgata antiga; o fim de cada um pode pertencer ao seguinte (Ct 6,1 e 7,1).')
