"""Roda, em ordem, todos os scripts da pré-pesquisa de II Samuel (pesquisa/ferramentas/base/2sm-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/2samuel/ (fora do git) e grava 2samuel/<ccc>/base/<autor>-<obra>.md.
Quase tudo reusa o cache de I Samuel: num cache limpo, ter pesquisa/cache/1samuel/ (ou rodar antes os 1sm-*.py).
Mapa das obras: pesquisa/fontes/2samuel.md. O 2sm-lat-comum.py é módulo (não roda sozinho).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('2sm-mod-pistas', []), ('2sm-mod-suma', []), ('2sm-mod-catena', []), ('2sm-mod-liturgia', []), ('2sm-mod-ambrosio', []), ('2sm-mod-jeronimo', []), ('2sm-mod-jeronimo-quaestiones', []), ('2sm-mod-agostinho', []), ('2sm-mod-agostinho-salmos', []), ('2sm-mod-gregorio', []), ('2sm-mod-padres', []), ('2sm-mod-medievais', []), ('2sm-mod-bernardo', []), ('2sm-lat-rabano', []), ('2sm-lat-glosa', []), ('2sm-lat-angelomo', []), ('2sm-lat-isidoro', []), ('2sm-lat-beda-quaestiones', []), ('2sm-lat-hugo', []), ('2sm-lat-comestor', []), ('2sm-lat-ruperto', []), ('2sm-lat-aurora', []), ('2sm-lat-lapide', []), ('2sm-lat-dionisio', []), ('2sm-lat-caetano', []), ('2sm-gregos-teodoreto', []), ('2sm-gregos-procopio', []), ('2sm-gregos-origenes', []), ('2sm-gregos-cirilo', []), ('2sm-gregos-crisostomo', []), ('2sm-gregos-padres', []), ('2sm-ori-efrem', []), ('2sm-ori-siriaco', ['gravar']), ('2sm-gregos-pistas', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
