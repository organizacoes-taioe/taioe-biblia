"""Guilherme de Saint-Thierry, Expositio altera super Cantica (PL 180): Ct 1–3 (OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-guilherme-expositio.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
C.baixar('https://archive.org/download/patrologiaecursu0180mign/patrologiaecursu0180mign_djvu.txt', 'pl180_djvu.txt', minimo=100000)
# linhas do _djvu.txt (índice 0) onde começa cada capítulo (o nosso) e onde a obra acaba
cortes = [(1, 33915, 36653), (2, 36653, 38784), (3, 38784, 39385)]
T.ocr('pl180_djvu.txt', 'guilherme-expositio', 'Guilherme de Saint-Thierry', 'Expositio super Cantica canticorum', cortes, 'PL 180', 'https://archive.org/details/patrologiaecursu0180mign', 'A exposição própria dele (vai só até Ct 3). O cap. 1 inclui o prefácio.')
