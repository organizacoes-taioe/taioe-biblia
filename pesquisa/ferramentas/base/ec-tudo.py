"""Roda, em ordem, todos os scripts da pré-pesquisa do Eclesiastes (pesquisa/ferramentas/base/ec-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/eclesiastes/ (fora do git) e grava eclesiastes/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de Provérbios para trás. Mapa: pesquisa/fontes/eclesiastes.md. Os *-comum.py são módulos (não rodam sozinhos).
Não foi rodado inteiro (cada script rodou sozinho em 2026-12-27).
"""
import glob, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
SCRIPTS = [p for p in sorted(glob.glob(os.path.join(AQUI, 'ec-*.py'))) if not p.endswith(('-comum.py', 'ec-tudo.py'))]
for s in SCRIPTS:
    print('==', os.path.basename(s), flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', s], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
