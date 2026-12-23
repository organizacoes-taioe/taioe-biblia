"""Roda, em ordem, todos os scripts da pré-pesquisa de Jó (pesquisa/ferramentas/base/jo-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/jo/ (fora do git) e grava jo/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de II Macabeus para trás (Glosa de 1603 em 2macabeus/, Dionísio em esdras/ etc.). Mapa: pesquisa/fontes/jo.md.
Os *-comum.py são módulos (não rodam sozinhos). Não foi rodado inteiro (cada script rodou sozinho em 2026-12-23).
Se algum script pedir argumento (ex.: o siríaco, `gravar`), ver o uso no topo dele.
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
SCRIPTS = ['jo-lat-agostinho-adnotationes', 'jo-lat-bruno-segni', 'jo-lat-caetano', 'jo-lat-dionisio', 'jo-lat-filipe', 'jo-lat-glosa', 'jo-lat-gregorio', 'jo-lat-gregorio-pistas', 'jo-lat-pedro-blois', 'jo-lat-pineda', 'jo-lat-pistas', 'jo-lat-tomas', 'jo-gregos-atanasio', 'jo-gregos-catena', 'jo-gregos-citacoes', 'jo-gregos-crisostomo', 'jo-gregos-didimo', 'jo-gregos-olimpiodoro', 'jo-gregos-origenes', 'jo-ori-efrem', 'jo-ori-siriaco', 'jo-mod-agostinho', 'jo-mod-ambrosio', 'jo-mod-bernardo', 'jo-mod-catecismo', 'jo-mod-escriva', 'jo-mod-jeronimo', 'jo-mod-liturgia', 'jo-mod-medievais', 'jo-mod-padres', 'jo-mod-papas', 'jo-mod-poetas', 'jo-mod-suma', 'jo-mod-zenao']
for s in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py')], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
