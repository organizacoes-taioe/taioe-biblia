"""Roda, em ordem, todos os scripts da pré-pesquisa do Eclesiástico (pesquisa/ferramentas/base/eo-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/eclesiastico/ (fora do git) e grava eclesiastico/<ccc>/base/<autor>-<obra>.md.
Reusa os outros caches. Mapa: pesquisa/fontes/eclesiastico.md. Os *-comum.py são módulos (não rodam sozinhos).
Ordem do grupo mod: latinos → santos → frases → miolo (o `eo-mod-miolo.py` roda uma vez só, depois dos três).
Não foi rodado inteiro (cada script rodou sozinho em 2026-12-27).
"""
import glob, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
ULTIMOS = ['eo-mod-latinos.py', 'eo-mod-santos.py', 'eo-mod-frases.py', 'eo-mod-miolo.py']  # nesta ordem, no fim
SCRIPTS = [p for p in sorted(glob.glob(os.path.join(AQUI, 'eo-*.py')))
           if not p.endswith(('-comum.py', 'eo-tudo.py')) and os.path.basename(p) not in ULTIMOS]
SCRIPTS += [os.path.join(AQUI, x) for x in ULTIMOS]
for s in SCRIPTS:
    print('==', os.path.basename(s), flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', s], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
