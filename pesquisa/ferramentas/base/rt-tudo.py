"""Roda, em ordem, todos os scripts da pré-pesquisa de Rute (pesquisa/ferramentas/base/rt-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/rute/ (fora do git) e grava rute/<ccc>/base/<autor>-<obra>.md.
Mapa das obras: pesquisa/fontes/rute.md. Num cache limpo, ver lá (Origem dos .txt) as cópias de cache/juizes/, cache/levitico/,
cache/josue/ e do cache do Êxodo (Crisóstomo); cache/rute/orientais é link para cache/juizes/orientais.
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('rt-mod-pistas', []), ('rt-mod-suma', []), ('rt-mod-catena', []), ('rt-mod-liturgia', []), ('rt-mod-ambrosio', []), ('rt-mod-jeronimo', []), ('rt-mod-agostinho', []), ('rt-mod-padres', []), ('rt-mod-medievais', []), ('rt-mod-bernardo', []), ('rt-lat-rabano', []), ('rt-lat-glosa', []), ('rt-lat-lapide', []), ('rt-lat-dionisio', []), ('rt-lat-caetano', []), ('rt-lat-comestor', []), ('rt-lat-aurora', []), ('rt-lat-isidoro', []), ('rt-lat-isidoro-alegorias', []), ('rt-lat-isidoro-prooemia', []), ('rt-lat-pseudobeda', []), ('rt-lat-hugo', []), ('rt-lat-ruperto', []), ('rt-lat-sermao', []), ('rt-lat-ambrosio', []), ('rt-lat-jeronimo-cartas', []), ('rt-lat-agostinho', []), ('rt-lat-rabano-outras', []), ('rt-lat-outros', []), ('rt-gregos-teodoreto', []), ('rt-gregos-origenes', []), ('rt-gregos-crisostomo', []), ('rt-gregos-procopio', []), ('rt-gregos-efrem', []), ('rt-ori-siriaco', ['gravar']), ('rt-gregos-pistas', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
