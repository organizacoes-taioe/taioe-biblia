"""Auditoria do grupo lat dos Doze: livro e capítulo dominantes (trigramas da Nova Vulgata) de cada arquivo das obras corridas → relatorios/auditoria-lat.md.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-lat-auditoria.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dz-lat-comum')
C = T.C
OBRAS = ('jeronimo-commentaria-in-prophetas', 'haimo-in-duodecim-prophetas', 'ruperto-in-prophetas-minores', 'glosa-lira-1603',
         'dionisio-enarratio-in-prophetas-minores', 'alberto-magno-in-prophetas-minores', 'lapide-commentaria-in-prophetas-minores',
         'sanchez-commentarii-in-prophetas-minores', 'ribera-in-duodecim-prophetas', 'knabenbauer-commentarius-in-prophetas-minores')
res = {o: {} for o in OBRAS}
for o in OBRAS:
    for k in T.CHAVES:
        p = os.path.join(T.M[k[0]].JOS, f'{k[1]:03d}', 'base', o + '.md')
        if not os.path.exists(p):
            res[o][k] = 'falta'
            continue
        t = C.ler(p)
        corpo = t[t.find('\n\n', t.find('- Baixado')):]
        corpo = '\n'.join(l for l in corpo.split('\n') if not l.startswith('>'))
        d = T.pontos(corpo)
        dom = max(d, key=lambda x: (d[x], x == k)) if d else None
        if d.get(dom, 0) < 3 and d.get(k, 0) < 3:
            res[o][k] = 'sem'
        elif dom != k:
            res[o][k] = f'{T.rot(dom)} {d[dom]}×{d.get(k, 0)}'
        else:
            res[o][k] = 'ok'
out = ['# Auditoria do grupo lat (Doze Profetas)', '', 'Dominante de cada arquivo por trigramas exclusivos da Nova Vulgata dos doze livros (s longo/f reunidos).', '']
for i, nome in enumerate(T.NOMES):
    n = T.NCAP[i]
    out += [f'## {nome}', '', '| Obra | Certos | Sem medida | Falta | Outro dominante (pontos × do capítulo) |', '|---|---|---|---|---|']
    for o in OBRAS:
        r = {k: v for k, v in res[o].items() if k[0] == i}
        lista = lambda f: ', '.join(str(k[1]) for k, v in r.items() if v == f) or '—'
        outros = ', '.join(f'{k[1]} ({v})' for k, v in r.items() if v not in ('ok', 'sem', 'falta')) or '—'
        out.append(f'| {o} | {sum(v == "ok" for v in r.values())}/{n} | {lista("sem")} | {lista("falta")} | {outros} |')
    out.append('')
with open(os.path.join(T.REL, 'auditoria-lat.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
for o in OBRAS:
    v = list(res[o].values())
    print(o, 'ok', v.count('ok'), 'sem', v.count('sem'), 'falta', v.count('falta'), 'outro', {T.rot(k): x for k, x in res[o].items() if x not in ('ok', 'sem', 'falta')})
