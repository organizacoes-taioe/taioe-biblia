"""Hugo de São Vítor, Adnotatiunculae in Threnos; CC 11058 (só Lm 1-2).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-hugo-sv.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por, t = T.faixas_cc("lm", 11058, {1: (8, 430), 2: (430, T.n_linhas("lm", "cc_11058.txt"))})
T.gravar("lm", "hugo-de-sao-vitor-in-threnos", "Hugo de São Vítor (c. 1096–1141)", "Adnotatiunculae in Threnos", por, "PL 175", T.url_cc(t, 11058), cobre={1: "o capítulo (literal, alegórico e moral)", 2: "o capítulo"},
         ausentes={c: "Hugo de São Vítor, Adnotatiunculae in Threnos: o texto para em Lm 2,22." for c in (3, 4, 5)})
