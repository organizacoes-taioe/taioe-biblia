"""Honório de Autun, Sigillum Mariae (cc 10999, PL 172).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-honorio-sigillum.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(10999)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(10999, 'honorio-sigillum', 'Honório de Autun', 'Sigillum beatae Mariae', trechos, 172, notas='Leitura mariana.', avisos=avisos)
