"""Roda, em ordem, todos os scripts da pré-pesquisa de I Crônicas (pesquisa/ferramentas/base/1cr-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/1cronicas/ (fora do git) e grava 1cronicas/<ccc>/base/<autor>-<obra>.md.
Muito reusa os caches de II e I Reis e de II e I Samuel (Lápide, Caetano, Dionísio, obras dos Padres): num cache limpo, ter antes pesquisa/cache/2reis/, 1reis/, 2samuel/ e 1samuel/.
Mapa das obras: pesquisa/fontes/1cronicas.md. O 1cr-lat-comum.py é módulo (não roda sozinho).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('1cr-mod-agostinho', []), ('1cr-mod-ambrosio', []), ('1cr-mod-ambrosio-inteiras', []), ('1cr-mod-bernardo', []), ('1cr-mod-catena', []), ('1cr-mod-escriva', []), ('1cr-mod-gregorio', []), ('1cr-mod-jeronimo', []), ('1cr-mod-liturgia', []), ('1cr-mod-livro', []), ('1cr-mod-medievais', []), ('1cr-mod-padres', []), ('1cr-mod-pistas', []), ('1cr-mod-suma', []), ('1cr-lat-caetano', []), ('1cr-lat-citacoes', []), ('1cr-lat-dionisio', []), ('1cr-lat-glosa', []), ('1cr-lat-lapide', []), ('1cr-lat-pistas', []), ('1cr-lat-pseudojeronimo', []), ('1cr-lat-rabano', []), ('1cr-gregos-cirilo', []), ('1cr-gregos-origenes', []), ('1cr-gregos-padres', []), ('1cr-gregos-paralelos', []), ('1cr-gregos-procopio', []), ('1cr-gregos-teodoreto', []), ('1cr-ori-efrem', []), ('1cr-ori-siriaco', ['gravar'])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
