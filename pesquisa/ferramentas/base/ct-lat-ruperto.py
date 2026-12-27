"""Ruperto de Deutz, Commentaria in Cantica (cc 10876, PL 168).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-ruperto.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(10876)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(10876, 'ruperto-commentaria', 'Ruperto de Deutz', 'Commentaria in Cantica canticorum', trechos, 168, notas='Leitura mariana (De incarnatione Domini).', avisos=avisos)
