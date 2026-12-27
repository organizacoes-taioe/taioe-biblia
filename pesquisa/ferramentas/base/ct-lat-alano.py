"""Alano de Lille, Elucidatio in Cantica (PL 210) (OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-alano.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
C.baixar('https://archive.org/download/patrologiaecursu0210mign/patrologiaecursu0210mign_djvu.txt', 'pl210_djvu.txt', minimo=100000)
# linhas do _djvu.txt (índice 0) onde começa cada capítulo (o nosso) e onde a obra acaba
cortes = [(1, 3286, 4389), (2, 4389, 5047), (3, 5047, 5481), (4, 5481, 6041), (5, 6041, 6619), (6, 6619, 7146), (7, 7146, 7694), (8, 7694, 8565)]
T.ocr('pl210_djvu.txt', 'alano-elucidatio', 'Alano de Lille', 'Elucidatio in Cantica canticorum', cortes, 'PL 210', 'https://archive.org/details/patrologiaecursu0210mign', 'Leitura mariana. O cap. 1 inclui o prefácio.')
