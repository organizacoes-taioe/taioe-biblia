"""Eclesiástico: confere as FRASES de eo-gregos-comum.py (cada uma no capítulo indicado da LXX do Eclo, em no máximo esse capítulo, e em
nenhum outro livro da LXX do módulo). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-gregos-frases.py  (imprime as que falham)."""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

sir = {}
for (c, v), p in sorted(C.lxx().items()):
    sir.setdefault(c, []).extend(p)
sir = {c: ' ' + ' '.join(p) + ' ' for c, p in sir.items()}
C._LXX.clear()
pv = C.ler(C.baixar('', 'lxx_E-verse.csv', minimo=1000))
cods = tuple({m for m in re.findall(r'「(\S+) \d+:\d+', pv) if m != 'Sir'})
resto = ' ' + ' '.join(' '.join(p) for p in C.lxx(cods, 1, 200).values()) + ' '
# o módulo soma capítulos homônimos de livros diferentes: a ordem não importa para a conferência
C._LXX.clear()
boas, ruins = {}, []
for cap, fr in G.FRASES:
    onde = [c for c, t in sir.items() if ' ' + fr in t]
    fora = ' ' + fr in resto
    if onde == [cap] and not fora:
        boas[cap] = boas.get(cap, 0) + 1
    else:
        ruins.append((cap, fr, onde, fora))
for r in ruins:
    print(r)
print(len(G.FRASES) - len(ruins), 'boas;', len(ruins), 'ruins; capítulos com menos de 2:', [c for c in range(1, 52) if boas.get(c, 0) < 2])
