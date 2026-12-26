"""Roda, em ordem, todos os scripts da pré-pesquisa de Provérbios (pesquisa/ferramentas/base/pv-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/proverbios/ (fora do git) e grava proverbios/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de Jó para trás (Glosa de 1603, PG etc.). Mapa: pesquisa/fontes/proverbios.md.
Os *-comum.py são módulos (não rodam sozinhos). Não foi rodado inteiro (cada script rodou sozinho em 2026-12-26).
Se algum script pedir argumento (ex.: o siríaco, `gravar`), ver o uso no topo dele.
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
SCRIPTS = ['pv-gregos-citacoes', 'pv-gregos-crisostomo', 'pv-gregos-didimo', 'pv-gregos-evagrio', 'pv-gregos-extras', 'pv-gregos-origenes', 'pv-gregos-pr8', 'pv-gregos-procopio', 'pv-lat-ausentes', 'pv-lat-beda', 'pv-lat-bossuet', 'pv-lat-caetano', 'pv-lat-dionisio', 'pv-lat-glosa', 'pv-lat-hugo', 'pv-lat-lapide', 'pv-lat-rabano', 'pv-lat-salonio', 'pv-mod-agostinho', 'pv-mod-ambrosio', 'pv-mod-bernardo', 'pv-mod-catecismo', 'pv-mod-escriva', 'pv-mod-gregorio', 'pv-mod-hilario', 'pv-mod-jeronimo', 'pv-mod-liturgia', 'pv-mod-medievais', 'pv-mod-padres', 'pv-mod-papas', 'pv-mod-poetas', 'pv-mod-suma', 'pv-ori-siriaco']
for s in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py')], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
