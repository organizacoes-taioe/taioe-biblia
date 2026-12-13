"""Roda, em ordem, todos os scripts da pré-pesquisa de I Reis (pesquisa/ferramentas/base/1rs-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/1reis/ (fora do git) e grava 1reis/<ccc>/base/<autor>-<obra>.md.
Muito reusa o cache de II e I Samuel: num cache limpo, ter pesquisa/cache/2samuel/ e 1samuel/ (ou rodar antes os 2sm-*/1sm-*.py).
Mapa das obras: pesquisa/fontes/1reis.md. O 1rs-lat-comum.py é módulo (não roda sozinho).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('1rs-mod-agostinho', []), ('1rs-mod-ambrosio', []), ('1rs-mod-ambrosio-inteiras', []), ('1rs-mod-bernardo', []), ('1rs-mod-catena', []), ('1rs-mod-escriva', []), ('1rs-mod-gregorio', []), ('1rs-mod-jeronimo', []), ('1rs-mod-jeronimo-quaestiones', []), ('1rs-mod-liturgia', []), ('1rs-mod-medievais', []), ('1rs-mod-padres', []), ('1rs-mod-suma', []), ('1rs-mod-pistas', []), ('1rs-lat-angelomo', []), ('1rs-lat-aurora', []), ('1rs-lat-beda-quaestiones', []), ('1rs-lat-beda-templo', []), ('1rs-lat-caetano', []), ('1rs-lat-comestor', []), ('1rs-lat-dionisio', []), ('1rs-lat-glosa', []), ('1rs-lat-hugo', []), ('1rs-lat-isidoro', []), ('1rs-lat-lapide', []), ('1rs-lat-rabano', []), ('1rs-lat-ruperto', []), ('1rs-lat-pistas', []), ('1rs-gregos-cirilo', []), ('1rs-gregos-crisostomo', []), ('1rs-gregos-origenes', []), ('1rs-gregos-padres', []), ('1rs-gregos-procopio', []), ('1rs-gregos-teodoreto', []), ('1rs-ori-efrem', []), ('1rs-ori-siriaco', ['gravar'])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
