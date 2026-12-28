"""De consensu Evangelistarum (Agostinho): pistas por perícope para os capítulos de Marcos (medida pela Vulgata, contra Mateus e Lucas).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-mod-inteiros.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C
import _mateus_comum as MT
M = importlib.import_module('mc-mod-comum')

L = C.cc_linhas(7304)
heads, liv = [], ''
for i, l in enumerate(L):
    m = re.search(r'\bLIBER (PRIMUS|SECUNDUS|TERTIUS|QUARTUS)\b', l)
    if m:
        liv = {'PRIMUS': 'I', 'SECUNDUS': 'II', 'TERTIUS': 'III', 'QUARTUS': 'IV'}[m.group(1)]
    m = re.search(r'\bCAPUT (PRIMUM|[IVXL]+)\b', l)
    if m:
        heads.append((i, liv, 'I' if m.group(1) == 'PRIMUM' else m.group(1)))
por = {}
for k, (i, liv, o) in enumerate(heads):
    if liv == 'I':
        continue
    j = heads[k + 1][0] if k + 1 < len(heads) else len(L)
    t = ' '.join(L[i:j])
    pts = C.cap_vg(t, palavras=None)
    if not pts:
        continue
    c = max(pts, key=pts.get)
    mt = max(MT.cap_vg(t, palavras=None).values(), default=0)
    if pts[c] >= 6 and (liv == 'IV' or pts[c] >= mt):
        por.setdefault(c, []).append(f'{liv}, {o} (col. {C.ultima_col(L, i)})')
for c, xs in por.items():
    C.pista(c, 'mod-consensu', 'Agostinho, De consensu Evangelistarum (PL 34; cc 7304), capítulo da obra em que o texto de Marcos pesa: ' + '; '.join(xs))
C.gravar_extras('mod-consensu')
M.registrar('mc-mod-inteiros.py', f'De consensu (pistas, {sum(map(len, por.values()))})', list(por), 'só pistas', 0)
print(sum(map(len, por.values())))
