"""Roda, em ordem, todos os scripts da pré-pesquisa de II Reis (pesquisa/ferramentas/base/2rs-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/2reis/ (fora do git) e grava 2reis/<ccc>/base/<autor>-<obra>.md.
Muito reusa os caches de I Reis e de II e I Samuel: num cache limpo, ter pesquisa/cache/1reis/, 2samuel/ e 1samuel/ (ou rodar antes os 1rs-*/2sm-*/1sm-*.py).
Mapa das obras: pesquisa/fontes/2reis.md. O 2rs-lat-comum.py é módulo (não roda sozinho).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('2rs-mod-agostinho', []), ('2rs-mod-ambrosio', []), ('2rs-mod-ambrosio-inteiras', []), ('2rs-mod-bernardo', []), ('2rs-mod-catena', []), ('2rs-mod-escriva', []), ('2rs-mod-gregorio', []), ('2rs-mod-jeronimo', []), ('2rs-mod-jeronimo-quaestiones', []), ('2rs-mod-liturgia', []), ('2rs-mod-medievais', []), ('2rs-mod-padres', []), ('2rs-mod-suma', []), ('2rs-mod-pistas', []), ('2rs-lat-angelomo', []), ('2rs-lat-aurora', []), ('2rs-lat-beda-quaestiones', []), ('2rs-lat-caetano', []), ('2rs-lat-comestor', []), ('2rs-lat-dionisio', []), ('2rs-lat-glosa', []), ('2rs-lat-hugo', []), ('2rs-lat-isidoro', []), ('2rs-lat-lapide', []), ('2rs-lat-rabano', []), ('2rs-lat-ruperto', []), ('2rs-lat-pistas', []), ('2rs-gregos-cirilo', []), ('2rs-gregos-crisostomo', []), ('2rs-gregos-origenes', []), ('2rs-gregos-padres', []), ('2rs-gregos-procopio', []), ('2rs-gregos-teodoreto', []), ('2rs-ori-efrem', []), ('2rs-ori-siriaco', ['gravar'])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
