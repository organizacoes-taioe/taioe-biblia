"""Sonda (não grava): fronteiras pelo lema num OCR. Uso: python3 -I -X utf8 .../eo-lat-sonda.py <arquivo> <ini> <fim> <passo> <cap1> <cap2>"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
nome, a, b, passo, c1, c2 = sys.argv[1], *map(int, sys.argv[2:7])
L = T.linhas(nome)
b = min(b, len(L))
print('segmentação:', T.segmentar(L, a, b, passo, list(range(c1, c2 + 1))))
rx = re.compile(r'^\W{0,6}(C\s?A\s?P\s?V\s?T|C\s?A\s?P\s?U\s?T|C\s?A\s?P\b|CAPITVL|CAPITUL|Cap\.\s)', re.I)
for i in range(a - 1, b):
    s = L[i].strip()
    if rx.match(s) and len(s) < 60 and (s[:3].isupper() or 'AP' in s[:8]):
        print(i + 1, s)
