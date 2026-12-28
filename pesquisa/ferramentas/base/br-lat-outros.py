"""Ausentes e pistas de Baruc (Sánchez, Rábano, Tomás).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-lat-outros.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
C, sig = T.livro("br")
for c in range(1, 7):
    C.ausente(c, "lat", "Gaspar Sánchez, In Ieremiam prophetam (1618): o volume tem Jeremias e Lamentações, não Baruc (varrido o OCR).")
    C.pista(c, "lat", "Rábano Mauro, Expositio super Baruch: nada no cache do Corpus Corporum; não procurado fora (de memória: conferir se existe edição).")
T.extras(C, sig)
