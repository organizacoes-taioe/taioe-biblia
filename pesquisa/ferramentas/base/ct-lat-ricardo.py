"""Ricardo de São Vítor, Explicatio in Cantica (cc 11550, PL 196): capítulos I–XIV Ct 3; XV–XXXI Ct 4; XXXII–XLII Ct 5.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-ricardo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(11550)
H = {m.group(1): i for i, l in enumerate(L) for m in [re.match(r'\s*CAPUT ([IVXL]+)\b', l)] if m}
a4, a5 = H['XV'], H['XXXII']
T.gravar(11550, 'ricardo-explicatio', 'Ricardo de São Vítor', 'Explicatio in Cantica canticorum', [(3, 0, a4), (4, a4, a5), (5, a5, len(L))], 196,
         cobre=lambda c: {3: 'prólogo e caps. I–XIV (de Ricardo)', 4: 'caps. XV–XXXI', 5: 'caps. XXXII–XLII'}[c],
         avisos=['corte nos capítulos 4 e 5 pelo lema dominante (aproximado)'])
