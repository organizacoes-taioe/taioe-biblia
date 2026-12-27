"""Justo de Urgel, Explicatio mystica in Cantica (PL 67) (OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-justo.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
C.baixar('https://archive.org/download/patrologiaecursu67mign/patrologiaecursu67mign_djvu.txt', 'pl67_djvu.txt', minimo=100000)
# linhas do _djvu.txt (índice 0) onde começa cada capítulo (o nosso) e onde a obra acaba
cortes = [(1, 74176, 74597), (2, 74597, 74951), (3, 74951, 75139), (4, 75139, 75384), (5, 75384, 75703), (6, 75703, 75904), (7, 75904, 76157), (8, 76157, 76430)]
T.ocr('pl67_djvu.txt', 'justo-urgel-explicatio', 'São Justo de Urgel', 'In Cantica canticorum explicatio mystica', cortes, 'PL 67', 'https://archive.org/details/patrologiaecursu67mign', 'Parágrafos numerados («Num.»); corte pelos lemas, já na nossa numeração.')
