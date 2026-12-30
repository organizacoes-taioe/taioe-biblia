"""Auditoria do grupo lat: cada arquivo medido contra os capítulos de Marcos e contra Mateus e Lucas → relatorios/auditoria-lat.md.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-lat-auditoria.py"""
import collections, importlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mc-lat-comum')
C = T.C
OUTROS = {n: importlib.import_module(m) for n, m in (('Mt', '_mateus_comum'), ('Lc', '_lucas_comum'))}
OBRAS = sorted({a.split('/')[-1].split('.md')[0] for x in json.load(open(os.path.join(T.REL, 'achados-lat.json'), encoding='utf-8')) for a in x['arquivos']})
out = ['# Auditoria do grupo lat (Marcos)', '',
       'Capítulo dominante: trigramas da Vulgata antiga de Marcos exclusivos de um capítulo (s longo lido como f). Entre parênteses: dominante (pontos × pontos do capítulo do arquivo).',
       'Mt/Lc: arquivos em que os 4-gramas do texto batem mais com Mateus ou Lucas que com Marcos (normal em comentário que cita os paralelos; não é erro de corte por si).', '',
       '| Obra | Arquivos | Dominante = arquivo | Sem medida | Outro dominante | Mais Mt que Mc | Mais Lc que Mc |', '|---|---|---|---|---|---|---|']
for slug in OBRAS:
    n = ok = 0
    sem, outros, mais = [], [], {'Mt': [], 'Lc': []}
    for c in C.CAPS:
        p = os.path.join(C.JOS, f'{c:03d}', 'base', slug + '.md')
        if not os.path.exists(p):
            continue
        n += 1
        t = C.ler(p)
        corpo = '\n'.join(l for l in t[t.find('\n\n', t.find('- Baixado')):].split('\n') if not l.startswith('>'))
        dom, qd, qc = T.medir(corpo, c)
        if not dom or max(qd, qc) < 3:
            sem.append(str(c))
        elif dom == c:
            ok += 1
        else:
            outros.append(f'{c} ({dom}: {qd}×{qc})')
        mc = sum(C.cap_vg(corpo, n=4, palavras=None).values())
        for k, O in OUTROS.items():
            if sum(O.cap_vg(corpo, n=4, palavras=None).values()) > mc:
                mais[k].append(str(c))
    out.append(f'| {slug} | {n} | {ok} | {", ".join(sem) or "—"} | {", ".join(outros) or "—"} | {", ".join(mais["Mt"]) or "—"} | {", ".join(mais["Lc"]) or "—"} |')
open(os.path.join(T.REL, 'auditoria-lat.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
