"""Bruno de Segni, Expositio in Cantica (cc 10804, PL 164).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-bruno.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(10804)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(10804, 'bruno-expositio', 'São Bruno de Segni', 'Expositio in Cantica canticorum', trechos, 164, notas=None, avisos=avisos)
