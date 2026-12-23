"""Roda, em ordem, todos os scripts da pré-pesquisa de II Macabeus (pesquisa/ferramentas/base/2mc-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/2macabeus/ (fora do git) e grava 2macabeus/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de I Macabeus, Ester, Judite, Tobias, Neemias, Esdras, Crônicas, Reis e Samuel (Lápide em 1samuel/, Dionísio 1551 em esdras/).
Mapa das obras: pesquisa/fontes/2macabeus.md. O 2mc-lat-comum.py é módulo (não roda sozinho); o 2mc-gregos-relatorio.py fecha o grupo grego.
Não foi rodado inteiro (cada script rodou sozinho em 2026-12-23).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('2mc-mod-agostinho', []), ('2mc-mod-alvos', []), ('2mc-mod-ambrosio', []), ('2mc-mod-bernardo', []), ('2mc-mod-catena', []), ('2mc-mod-escriva', []), ('2mc-mod-gregorio', []), ('2mc-mod-jeronimo', []), ('2mc-mod-liturgia', []), ('2mc-mod-medievais', []), ('2mc-mod-padres', []), ('2mc-mod-pistas', []), ('2mc-mod-poetas', []), ('2mc-mod-sulpicio', []), ('2mc-mod-suma', []), ('2mc-lat-citacoes', []), ('2mc-lat-comestor', []), ('2mc-lat-dionisio', []), ('2mc-lat-glosa', []), ('2mc-lat-isidoro', []), ('2mc-lat-lapide', []), ('2mc-lat-pistas', []), ('2mc-lat-rabano', []), ('2mc-lat-ruperto', []), ('2mc-gregos-apostolicos', []), ('2mc-gregos-atanasio', []), ('2mc-gregos-basilio', []), ('2mc-gregos-cirilo', []), ('2mc-gregos-clemente', []), ('2mc-gregos-crisostomo', []), ('2mc-gregos-damasceno', []), ('2mc-gregos-dionisio', []), ('2mc-gregos-eusebio', []), ('2mc-gregos-nazianzeno', []), ('2mc-gregos-nissa', []), ('2mc-gregos-origenes', []), ('2mc-gregos-outros', []), ('2mc-gregos-padres', []), ('2mc-gregos-paralelos', []), ('2mc-gregos-teodoreto', []), ('2mc-ori-siriaco', ['gravar']), ('2mc-gregos-relatorio', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
