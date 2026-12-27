"""Pistas do grupo lat: comentários latinos não cortados.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-pistas.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
P = [
 (C.CAPS, 'Caetano: não achado no cache; costuma-se dizer que não comentou o Cântico (não conferido, não lançar como ausente).'),
 (C.CAPS, 'Frei Luís de León, In Cantica canticorum explanatio (1582): baixado em cache/cantico/luisleon_1582_djvu.txt (https://archive.org/details/bub_gb_gMC4gbk7hvoC); '
          'OCR do itálico muito ruim, não deu para cortar; tentar o de 1604 (bub_gb_kT3IBmrKMA8C) ou a edição das Opera.'),
]
for caps, linha in P:
    for c in caps:
        C.pista(c, 'lat', linha)
C.gravar_extras('lat')
T.registrar('pistas', 'lat', [], [], ['2 obras só em pista (Caetano, Luís de León)'])
