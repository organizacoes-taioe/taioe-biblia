"""Roda, em ordem, todos os scripts da pré-pesquisa de Isaías (pesquisa/ferramentas/base/is-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/is-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/isaias/ (fora do git) e grava isaias/<ccc>/base/<autor>-<obra>.md.
Reusa os outros caches. Mapa: pesquisa/fontes/isaias.md. Os *-comum.py são módulos (não rodam sozinhos).
Ordem do grupo mod: latinos → tomas → santos → afonso → igreja → conferir; o is-gregos-pg-ocr.py (lacuna de Cirilo 53–55) vem depois do corridos.
Não foi rodado inteiro (cada script rodou sozinho em 2026-12-28).
"""
import glob, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
ULTIMOS = ['is-mod-latinos.py', 'is-mod-tomas.py', 'is-mod-santos.py', 'is-mod-afonso.py', 'is-mod-igreja.py', 'is-mod-conferir.py']  # nesta ordem, no fim
SCRIPTS = [p for p in sorted(glob.glob(os.path.join(AQUI, 'is-*.py')))
           if not p.endswith(('-comum.py', 'is-tudo.py')) and os.path.basename(p) not in ULTIMOS]
SCRIPTS += [os.path.join(AQUI, x) for x in ULTIMOS]
for s in SCRIPTS:
    print('==', os.path.basename(s), flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', s], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
