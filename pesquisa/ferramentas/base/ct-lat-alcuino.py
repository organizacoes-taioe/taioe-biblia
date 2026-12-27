"""Alcuíno, Compendium in Cantica (cc 21413, PL 100).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-alcuino.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(21413)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(21413, 'alcuino-compendium', 'Alcuíno de York', 'In Cantica canticorum', trechos, 100, notas=None, avisos=avisos)
