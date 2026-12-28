"""Glosa ordinaria, Prophetia Baruch (PL 114): só o prefácio.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-glosa-ordinaria.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("br", "pl114_djvu.txt", {1: (5042, 5068)})
T.gravar("br", "glosa-ordinaria", "Glosa ordinaria (séc. XII; na PL sob Valafrido Estrabão)", "Glossa ordinaria, Prophetia Baruch (praefatio)", por, "PL 114", "https://archive.org/details/patrologiaecursu0114mign", "A PL traz só o prefácio e a nota de que os antigos exemplares dão o texto de Baruc sem glosa.", cobre="só o prefácio ao livro",
         ausentes={c: "Glosa ordinaria (PL 114): Baruc sem exposição (só o prefácio, no cap. 1)." for c in range(2, 7)})
