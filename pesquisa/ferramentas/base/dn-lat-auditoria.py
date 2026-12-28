"""Auditoria do grupo lat: capítulo dominante (C.cap_vg, texto inteiro) de cada arquivo das obras corridas → relatorios/auditoria-lat.md.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-auditoria.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
OBRAS = ('jeronimo-commentaria-in-danielem', 'comestor-historia-danielis', 'pseudo-tomas-in-danielem', 'alberto-magno-in-danielem', 'glosa-lira-1603',
         'dionisio-enarratio-in-danielem', 'pererius-in-danielem', 'lapide-commentaria-in-danielem', 'sanchez-commentarii-in-danielem',
         'maldonado-in-danielem', 'knabenbauer-commentarius-in-danielem')
out = ['# Auditoria do grupo lat (Daniel)', '',
       'Capítulo dominante do corpo de cada arquivo: `cap_vg` (3-gramas da Nova Vulgata, texto inteiro). «i/j s/f» = a mesma conta com s longo/f e hífens reunidos (`pontos`, para OCR).',
       'Entre parênteses: dominante (pontos × pontos do capítulo do arquivo). «sem medida» = menos de 3 pontos.', '',
       '| Obra | Arquivos | Dominante = arquivo | Sem medida | Outro dominante |', '|---|---|---|---|---|']
for slug in OBRAS:
    n = ok = 0
    sem, outros = [], []
    for c in range(1, 15):
        p = os.path.join(C.JOS, f'{c:03d}', 'base', slug + '.md')
        if not os.path.exists(p):
            continue
        n += 1
        t = C.ler(p)
        corpo = t[t.find('\n\n', t.find('- Baixado')):]
        corpo = '\n'.join(l for l in corpo.split('\n') if not l.startswith('>')).split('\x00')[0]
        d1, d2 = C.cap_vg(corpo, palavras=None), T.pontos(corpo)
        notas = []
        certo = False
        for d in (d1, d2):
            if d:
                m = max(d, key=lambda x: (d[x], x == c))
                if m == c and d[c] >= 3:
                    certo = True
                notas.append((m, d[m], d.get(c, 0)))
        if certo:
            ok += 1
        elif not notas or max(q for _, _, q in notas) < 3 and max(q for _, q, _ in notas) < 3:
            sem.append(str(c))
        else:
            m, q, qc = max(notas, key=lambda x: x[1])
            outros.append(f'{c} ({m}: {q}×{qc})')
    out.append(f'| {slug} | {n} | {ok} | {", ".join(sem) or "—"} | {", ".join(outros) or "—"} |')
with open(os.path.join(T.REL, 'auditoria-lat.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
