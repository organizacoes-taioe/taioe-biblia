"""Rábano Mauro, Expositio super Jeremiam, livros XVIII-XX (Lamentações); CC 8921.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-rabano.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por, t = T.faixas_cc("lm", 8921, {1: (21329, 22255), 2: (22255, 23131), 3: (23131, 25030), 4: (25030, 25830), 5: (25830, T.n_linhas("lm", "cc_8921.txt"))})
T.gravar("lm", "rabano-in-lamentationes", "Rábano Mauro (c. 780–856)", "Expositio super Jeremiam, libri XVIII–XX (Lamentationes)", por, "PL 111", T.url_cc(t, 8921), "Cortado pelos títulos LIBER/CAPUT.")
