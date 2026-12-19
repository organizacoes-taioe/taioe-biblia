"""Roda, em ordem, todos os scripts da pré-pesquisa de Neemias (pesquisa/ferramentas/base/ne-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/neemias/ (fora do git) e grava neemias/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de Esdras, Crônicas, Reis e Samuel (Lápide e Caetano em 1samuel/, Dionísio 1551 e obras dos Padres em esdras/): num cache limpo, rodar antes o esd-tudo.py.
Mapa das obras: pesquisa/fontes/neemias.md. O ne-lat-comum.py é módulo (não roda sozinho); o ne-gregos-relatorio.py fecha o grupo grego (ausentes e relatório).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('ne-mod-agostinho', []), ('ne-mod-ambrosio', []), ('ne-mod-bernardo', []), ('ne-mod-catena', []), ('ne-mod-escriva', []), ('ne-mod-gregorio', []), ('ne-mod-jeronimo', []), ('ne-mod-liturgia', []), ('ne-mod-livro', []), ('ne-mod-medievais', []), ('ne-mod-padres', []), ('ne-mod-pistas', []), ('ne-mod-suma', []), ('ne-lat-beda', []), ('ne-lat-caetano', []), ('ne-lat-citacoes', []), ('ne-lat-comestor', []), ('ne-lat-dionisio', []), ('ne-lat-glosa', []), ('ne-lat-lapide', []), ('ne-lat-pistas', []), ('ne-gregos-catenas', []), ('ne-gregos-cirilo', []), ('ne-gregos-crisostomo', []), ('ne-gregos-eusebio', []), ('ne-gregos-origenes', []), ('ne-gregos-padres', []), ('ne-gregos-paralelos', []), ('ne-gregos-procopio', []), ('ne-gregos-synopsis', []), ('ne-gregos-teodoreto', []), ('ne-ori-efrem', []), ('ne-ori-siriaco', ['gravar']), ('ne-gregos-relatorio', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
