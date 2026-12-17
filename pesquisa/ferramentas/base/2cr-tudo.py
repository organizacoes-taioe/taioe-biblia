"""Roda, em ordem, todos os scripts da pré-pesquisa de II Crônicas (pesquisa/ferramentas/base/2cr-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/2cronicas/ (fora do git) e grava 2cronicas/<ccc>/base/<autor>-<obra>.md.
Muito reusa os caches de I Crônicas, de II e I Reis e de II e I Samuel (Lápide, Caetano, Dionísio, obras dos Padres): num cache limpo, ter antes pesquisa/cache/1cronicas/, 2reis/, 1reis/, 2samuel/ e 1samuel/.
Mapa das obras: pesquisa/fontes/2cronicas.md. O 2cr-lat-comum.py é módulo (não roda sozinho).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('2cr-mod-agostinho', []), ('2cr-mod-ambrosio', []), ('2cr-mod-bernardo', []), ('2cr-mod-catena', []), ('2cr-mod-escriva', []), ('2cr-mod-gregorio', []), ('2cr-mod-jeronimo', []), ('2cr-mod-liturgia', []), ('2cr-mod-livro', []), ('2cr-mod-medievais', []), ('2cr-mod-padres', []), ('2cr-mod-pistas', []), ('2cr-mod-suma', []), ('2cr-lat-caetano', []), ('2cr-lat-citacoes', []), ('2cr-lat-dionisio', []), ('2cr-lat-glosa', []), ('2cr-lat-lapide', []), ('2cr-lat-pistas', []), ('2cr-lat-pseudojeronimo', []), ('2cr-lat-rabano', []), ('2cr-gregos-cirilo', []), ('2cr-gregos-origenes', []), ('2cr-gregos-padres', []), ('2cr-gregos-paralelos', []), ('2cr-gregos-procopio', []), ('2cr-gregos-teodoreto', []), ('2cr-ori-efrem', []), ('2cr-ori-siriaco', ['gravar'])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
