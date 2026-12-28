"""Gaspar Sánchez, In Ieremiae Lamentationes (1618; OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-sanchez.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por = T.faixas("lm", "sanchez_ieremiam_djvu.txt", {1: (95298, 99117), 2: (99117, 102363), 3: (102363, 106533), 4: (106533, 108767), 5: (108767, 110038)})
T.gravar("lm", "sanchez-in-lamentationes", "Gaspar Sánchez SJ (1554–1628)", "In Ieremiae Lamentationes commentarii cum paraphrasi", por, "1618", "https://archive.org/details/bub_gb_WkuC0Ru_DNUC", "OCR sem correção. A paráfrase poética do fim do volume ficou fora.")
