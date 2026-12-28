"""Ruperto de Deutz, De Trinitate, In Jeremiam caps. XII-LXXXIX (Lm 1-4); CC 10873.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-ruperto.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
por, t = T.faixas_cc("lm", 10873, {1: (67253, 68002), 2: (68002, 68489), 3: (68489, 69254), 4: (69254, 69632)})
T.gravar("lm", "ruperto-de-trinitate", "Ruperto de Deutz (c. 1075–1129)", "De Trinitate et operibus eius, In Jeremiam (de lamentationibus)", por, "PL 167", "https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO", "Caps. XII–LXXXIX, repartidos pelo alfabeto que ele anuncia.",
         ausentes={5: "Ruperto, In Jeremiam: a exposição acaba em Lm 4,21-22; não trata do cap. 5."})
