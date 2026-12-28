"""Auditoria do grupo lat: capítulo dominante de cada arquivo das obras corridas → relatorios/auditoria-lat.md.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-lat-auditoria.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('joao-lat-comum')
C = T.C
OBRAS = tuple(sorted({a.split('/')[-1].split('.md')[0] for x in __import__('json').load(open(os.path.join(T.REL, 'achados-lat.json'), encoding='utf-8')) for a in x['arquivos']}))
out = ['# Auditoria do grupo lat (João)', '',
       'Capítulo dominante do corpo de cada arquivo: trigramas da Vulgata antiga exclusivos de um capítulo (texto inteiro; s longo lido como f).',
       'Entre parênteses: dominante (pontos × pontos do capítulo do arquivo). «sem medida» = menos de 3 pontos. As citações de paralelos e do AT não contam contra.', '',
       '| Obra | Arquivos | Dominante = arquivo | Sem medida | Outro dominante | KB por arquivo (mín–máx) |', '|---|---|---|---|---|---|']
for slug in OBRAS:
    n = ok = 0
    sem, outros, tam = [], [], []
    for c in C.CAPS:
        p = os.path.join(C.JOS, f'{c:03d}', 'base', slug + '.md')
        if not os.path.exists(p):
            continue
        n += 1
        t = C.ler(p)
        corpo = '\n'.join(l for l in t[t.find('\n\n', t.find('- Baixado')):].split('\n') if not l.startswith('>'))
        tam.append(len(corpo) // 1000)
        dom, qd, qc = T.medir(corpo, c)
        if not dom or max(qd, qc) < 3:
            sem.append(str(c))
        elif dom == c:
            ok += 1
        else:
            outros.append(f'{c} ({dom}: {qd}×{qc})')
    out.append(f'| {slug} | {n} | {ok} | {", ".join(sem) or "—"} | {", ".join(outros) or "—"} | {min(tam)}–{max(tam)} |')
open(os.path.join(T.REL, 'auditoria-lat.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
