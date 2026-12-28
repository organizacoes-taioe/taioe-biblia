"""Pascásio Radberto, In Lamentationes Jeremiae, libri V; CC 9116.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-pascasio.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por, t = T.faixas_cc("lm", 9116, {1: (14, 2519), 2: (2519, 4694), 3: (4694, 8045), 4: (8045, 10081), 5: (10081, T.n_linhas("lm", "cc_9116.txt"))})
T.gravar("lm", "pascasio-in-lamentationes", "São Pascásio Radberto (c. 790–865)", "In Lamentationes Jeremiae, libri V", por, "PL 120", T.url_cc(t, 9116), "Um livro por capítulo; o prólogo geral vai no cap. 1. Arquivos longos: ler por lema.")
