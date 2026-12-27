"""Tomás Cisterciense (de Perseigne), Commentaria in Cantica (cc 11703, PL 206; com João Halgrin).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-tomas-cisterciense.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(11703)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(11703, 'tomas-cisterciense-commentaria', 'Tomás Cisterciense', 'Commentaria in Cantica canticorum', trechos, 206, notas='O volume traz também as adições de João Halgrin de Abbeville.', avisos=avisos)
