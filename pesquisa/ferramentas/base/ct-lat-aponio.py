"""Apônio, In Canticum canticorum explanationis libri XII (Roma, 1843) (OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-aponio.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
C.baixar('https://archive.org/download/aponiiscriptoris00appo/aponiiscriptoris00appo_djvu.txt', 'aponio_1843_djvu.txt', minimo=100000)
# linhas do _djvu.txt (índice 0) onde começa cada capítulo (o nosso) e onde a obra acaba
cortes = [(1, 700, 2958), (2, 2958, 5314), (3, 5314, 6482), (4, 6482, 8452), (5, 8452, 10078), (6, 10078, 11149), (7, 11149, 11972), (8, 11972, 14721)]
T.ocr('aponio_1843_djvu.txt', 'aponio-explanatio', 'Apônio', 'In Canticum canticorum explanatio', cortes, 'Roma, 1843', 'https://archive.org/details/aponiiscriptoris00appo', 'Agrupado por livros inteiros de Apônio (1: I–II; 2: III–IV; 3: V; 4: VI–VII; 5: VIII; 6: IX; 7: X; 8: XI–XII), pelo capítulo dominante: o começo e o fim de cada grupo podem comentar o capítulo vizinho.')
