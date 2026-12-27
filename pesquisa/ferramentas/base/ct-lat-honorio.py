"""Honório de Autun, Expositio in Cantica (cc 10988, PL 172).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-honorio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(10988)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(10988, 'honorio-expositio', 'Honório de Autun', 'Expositio in Cantica canticorum', trechos, 172, notas=None, avisos=avisos)
