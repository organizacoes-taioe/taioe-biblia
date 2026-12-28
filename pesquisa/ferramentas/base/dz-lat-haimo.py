"""Haimo (de Auxerre; na PL sob Haimo de Halberstadt), Enarratio in duodecim prophetas minores (Corpus Corporum 9077, PL 117).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-lat-haimo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dz-lat-comum')
C = T.C
L = C.cc_linhas(9077)
liv = [k for k, l in enumerate(L) if re.match(r'^\s+IN [A-Z]+ PROPHETAM\.', l)]
assert len(liv) == 12, len(liv)
vg = {}
for i, a in enumerate(liv):
    b = liv[i + 1] if i < 11 else len(L)
    ini = [(k, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))) for k in range(a, b) if (m := re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\b', L[k]))]
    for n, (k, c) in enumerate(ini):
        t = C.cortar(L, a if n == 0 else k, ini[n + 1][0] if n + 1 < len(ini) else b)
        vg.setdefault((i, c), []).append((t, 'o capítulo inteiro'))
por, probs = T.com_bordas(vg)
# o Corpus Corporum não traz o título do cap. 9 de Amós: parte pelo lema de 9,1
t = '\n\n'.join(x for x, _ in por[(2, 8)])
m = re.search(r'vidi\W+dominum\W+stantem', t, flags=re.I)
if m:
    j = t.rfind('\n', 0, m.start()) + 1
    por[(2, 8)], por[(2, 9)] = [(t[:j], por[(2, 8)][0][1])], [(t[j:], 'o capítulo (começo pelo lema de 9,1)')]
if (2, 9) not in por:
    T.M[2].ausente(9, 'lat', 'Haimo, In duodecim prophetas: o texto do Corpus Corporum (9077) não traz o cap. 9 de Amós (o 8 tem poucas linhas e segue Abdias).')
T.gravar('haimo-in-duodecim-prophetas', 'Haimo de Auxerre (séc. IX; na PL sob Haimo de Halberstadt)', 'Enarratio in duodecim prophetas minores', por,
         'PL 117', C.cc_url(9077), 'Cortado pelos títulos CAPUT (numeração da Vulgata); o prólogo de cada livro vai no cap. 1.', problemas=probs)
T.extras()
