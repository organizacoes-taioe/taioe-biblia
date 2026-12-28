"""Auditoria do miolo (Lm e Br): capítulo dominante e medida de cada arquivo do grupo lat → cache/lamentacoes/relatorios/auditoria-lat.md.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-auditoria.py"""
import glob, importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('lm-lat-comum')
SL = ('rabano-in-lamentationes pascasio-in-lamentationes pseudo-jeronimo-in-lamentationes hugo-de-sao-vitor-in-threnos ruperto-de-trinitate tomas-in-threnos glosa-lira-1603 '
      'glosa-ordinaria hugo-de-sao-caro-postilla dionisio-enarratio lapide-commentaria sanchez-in-lamentationes maldonado-commentarii knabenbauer-commentarius').split()
out = ['# Auditoria do grupo lat (Lamentações e Baruc)', '', 'Dominante por 3-gramas exclusivos da Vulgata antiga. (dom: pontos × pontos do capítulo)', '']
for p in ('lm', 'br'):
    C, sig = T.livro(p)
    for slug in SL:
        r = []
        for c in C.CAPS:
            f = os.path.join(C.JOS, f'{c:03d}', 'base', slug + '.md')
            if os.path.exists(f):
                t = C.ler(f)
                corpo = t[t.find('\n\n', t.find('- Baixado')):]
                corpo = '\n'.join(l for l in corpo.split('\n') if not l.startswith('>'))
                d, qd, qc = T.medir(C, corpo, c)
                r.append(f'{c}: ' + ('ok' if d == c and qc >= 3 else f'({d}: {qd}×{qc})') + f' {qc}t/{len(corpo)//1000}k')
        if r:
            out.append(f'- {sig} {slug}: ' + '; '.join(r))
open(os.path.join(T.rel(C), 'auditoria-lat.md'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
