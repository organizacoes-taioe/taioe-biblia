"""Roda, em ordem, todos os scripts da pré-pesquisa de I Macabeus (pesquisa/ferramentas/base/1mc-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/1macabeus/ (fora do git) e grava 1macabeus/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de Ester, Judite, Tobias, Neemias, Esdras, Crônicas, Reis e Samuel (Lápide em 1samuel/, Dionísio 1551 em esdras/).
Mapa das obras: pesquisa/fontes/1macabeus.md. O 1mc-lat-comum.py é módulo (não roda sozinho); o 1mc-gregos-relatorio.py fecha o grupo grego.
Não foi rodado inteiro (cada script rodou sozinho em 2026-12-22).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('1mc-mod-agostinho', []), ('1mc-mod-ambrosio', []), ('1mc-mod-bernardo', []), ('1mc-mod-catena', []), ('1mc-mod-escriva', []), ('1mc-mod-gregorio', []), ('1mc-mod-jeronimo', []), ('1mc-mod-liturgia', []), ('1mc-mod-medievais', []), ('1mc-mod-padres', []), ('1mc-mod-pistas', []), ('1mc-mod-poetas', []), ('1mc-mod-sulpicio', []), ('1mc-mod-suma', []), ('1mc-lat-citacoes', []), ('1mc-lat-comestor', []), ('1mc-lat-dionisio', []), ('1mc-lat-isidoro', []), ('1mc-lat-lapide', []), ('1mc-lat-pistas', []), ('1mc-lat-rabano', []), ('1mc-lat-ruperto', []), ('1mc-gregos-apostolicos', []), ('1mc-gregos-atanasio', []), ('1mc-gregos-basilio', []), ('1mc-gregos-cirilo', []), ('1mc-gregos-clemente', []), ('1mc-gregos-crisostomo', []), ('1mc-gregos-damasceno', []), ('1mc-gregos-dionisio', []), ('1mc-gregos-eusebio', []), ('1mc-gregos-nazianzeno', []), ('1mc-gregos-nissa', []), ('1mc-gregos-origenes', []), ('1mc-gregos-outros', []), ('1mc-gregos-paralelos', []), ('1mc-gregos-teodoreto', []), ('1mc-ori-siriaco', ['gravar']), ('1mc-gregos-relatorio', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
