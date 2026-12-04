"""Auxiliar dos scripts gregos do Êxodo: pontuação pela LXX com a numeração convertida para a NV (hebraico).

LXX → NV: 8,1-4 → 7,26-29; 8,5-32 → 8,1-28; 22,1 → 21,37; 22,2-31 → 22,1-30. Êx 35–40 da LXX estão em outra ordem e NÃO são
convertidos (as pontuações de 35–40 valem só como aproximação).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

def lxx_para_nv(c, v):
    if c == 8:
        return (7, 25 + v) if v <= 4 else (8, v - 4)
    if c == 22:
        return (21, 37) if v == 1 else (22, v - 1)
    return (c, v)

_IDX = {}

def pontuar_nv(texto, maxcaps=5):
    """{cap NV: n.º de 4-gramas do texto presentes na LXX nesse capítulo} (4-gramas em mais de `maxcaps` capítulos ignorados)."""
    if not _IDX:
        for (c, v), pal in C.lxx().items():
            cn, _ = lxx_para_nv(c, v)
            for k in range(len(pal) - 3):
                _IDX.setdefault(tuple(pal[k:k + 4]), set()).add(cn)
    pal, vistos, pont = C._norm_gr(texto), set(), {}
    for k in range(len(pal) - 3):
        g = tuple(pal[k:k + 4])
        if g in vistos:
            continue
        vistos.add(g)
        caps = _IDX.get(g)
        if caps and len(caps) <= maxcaps:
            for c in caps:
                pont[c] = pont.get(c, 0) + 1
    return pont

def principais(pont, minimo=10, rel=0.4, maxn=3):
    if not pont:
        return []
    mx = max(pont.values())
    if mx < minimo:
        return []
    cs = [c for c, n in sorted(pont.items(), key=lambda x: -x[1]) if n >= minimo and n >= rel * mx][:maxn]
    return sorted(cs)
