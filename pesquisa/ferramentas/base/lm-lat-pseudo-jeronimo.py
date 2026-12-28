"""Pseudo-Jerônimo, In Lamentationes Jeremiae; CC 7173. Só expõe o primeiro alfabeto (Lm 1).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-pseudo-jeronimo.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por, t = T.faixas_cc("lm", 7173, {1: (8, T.n_linhas("lm", "cc_7173.txt"))})
T.gravar("lm", "pseudo-jeronimo-in-lamentationes", "Pseudo-Jerônimo (autor incerto; talvez séc. IX)", "In Lamentationes Jeremiae", por, "PL 25", T.url_cc(t, 7173), "Autoria incerta: não citar como de São Jerônimo.", cobre="Lm 1 (o primeiro alfabeto)",
         ausentes={c: "Pseudo-Jerônimo: expõe só o primeiro alfabeto e manda entender os outros três do mesmo modo." for c in (2, 3, 4, 5)})
