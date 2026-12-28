"""Pistas de Lamentações (Boaventura).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-outros.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
C, sig = T.livro("lm")
for c in range(1, 6):
    C.pista(c, "lat", "São Boaventura (ou pseudo), Expositio in Lamentationes: não aberto. Tentei o OCR do archive.org da ed. de Mainz 1609, t. 1 e 2 (sanctibonaventuraeopera1 e 2), sem o texto; a Quaracchi t. 6 do cache só o cita.")
T.extras(C, sig)
