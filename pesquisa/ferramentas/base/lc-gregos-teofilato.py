"""Teofilato, Enarratio in Evangelium Lucae: só as linhas gregas do OCR da PG 123 (patrologicursus03migngoog, em cache/joao/),
cortado pelos lemas. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-gregos-teofilato.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
G = importlib.import_module('lc-gregos-comum')
A = C.ler(os.path.join(C.RAIZ, 'cache', 'joao', 'pg123.txt')).split('\n')
L = A[44193:63380] + A[71700:84660]  # as linhas tiradas são páginas digitalizadas duas vezes (caps. 10–15)
out = []
for l in L:
    g = len(re.findall(r'[α-ωἀ-ῼά-ώ]', l.lower()))
    la = len(re.findall(r'[a-zA-Z]', l))
    if g > 3 and g > 2 * la:
        out.append(l.strip())
t = '\n'.join(out)
ini = G.cadeia_lemas(t)
ini[1] = 0
o = sorted(ini, key=ini.get)
prob = []
for n, c in enumerate(o):
    a = t.rfind('\n', 0, ini[c]) + 1
    b = t.rfind('\n', 0, ini[o[n + 1]]) + 1 if n + 1 < len(o) else len(t)
    seg = t[a:b].strip()
    d = G.dominante(c, seg)
    if d is None:
        prob.append(f'{c} sem medida ({len(seg)} car.)')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    C.gravar(c, 'teofilato-enarratio-in-lucam', 'Teofilato de Ocrida, Enarratio in Evangelium Lucae',
             G.campos('Teofilato, arcebispo de Ocrida (c. 1050–c. 1126)', 'Ἑρμηνεία εἰς τὸ κατὰ Λουκᾶν Εὐαγγέλιον', f'Lc {c}', 'PG 123',
                      'https://archive.org/details/patrologicursus03migngoog', 'o capítulo, só o grego'), seg,
             'OCR grego não revisto; a tradução latina e as notas foram tiradas por script. Corte pelos lemas, aproximado nas bordas.')
C.finalizar()
falta = sorted(set(range(1, 25)) - set(ini))
if falta:
    prob.append(f'sem lema: {G.faixa(falta)}')
G.registrar('lc-gregos-teofilato.py', 'Teofilato, Enarratio in Lucam', o, len(o), '; '.join(prob))
print(len(t), prob, {c: ((ini[o[n + 1]] if n + 1 < len(o) else len(t)) - ini[c]) // 1000 for n, c in enumerate(o)})
