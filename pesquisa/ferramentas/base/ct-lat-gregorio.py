"""Gregório Magno, Expositio super Cantica (cc 8105, PL 79).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-gregorio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(8105)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(8105, 'gregorio-expositio', 'São Gregório Magno', 'Expositio super Cantica canticorum', trechos, 79, notas=lambda c: 'Autêntica só até Ct 1,8 (Vg); o que vai além é de autor posterior (atribuído a Roberto de Tombelaine)' + ('.' if c == 1 else ': este capítulo é todo dele.'), avisos=avisos)
