"""Roda, em ordem, todos os scripts da pré-pesquisa de Ester (pesquisa/ferramentas/base/est-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/ester/ (fora do git) e grava ester/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de Judite, Tobias, Neemias, Esdras, Crônicas, Reis e Samuel (Lápide e Caetano em 1samuel/, Dionísio 1551 em esdras/).
Mapa das obras: pesquisa/fontes/ester.md. O est-lat-comum.py é módulo (não roda sozinho); o est-gregos-relatorio.py fecha o grupo grego.
Não foi rodado inteiro (cada script rodou sozinho em 2026-12-21).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('est-mod-agostinho', []), ('est-mod-ambrosio', []), ('est-mod-bernardo', []), ('est-mod-catena', []), ('est-mod-escriva', []), ('est-mod-gregorio', []), ('est-mod-jeronimo', []), ('est-mod-jeronimo-prologo', []), ('est-mod-liturgia', []), ('est-mod-medievais', []), ('est-mod-padres', []), ('est-mod-pistas', []), ('est-mod-poetas', []), ('est-mod-suma', []), ('est-lat-caetano', []), ('est-lat-citacoes', []), ('est-lat-comestor', []), ('est-lat-dionisio', []), ('est-lat-glosa', []), ('est-lat-lapide', []), ('est-lat-pistas', []), ('est-lat-rabano', []), ('est-lat-ruperto', []), ('est-gregos-apostolicos', []), ('est-gregos-atanasio', []), ('est-gregos-basilio', []), ('est-gregos-catenas', []), ('est-gregos-cirilo', []), ('est-gregos-clemente', []), ('est-gregos-crisostomo', []), ('est-gregos-damasceno', []), ('est-gregos-dionisio', []), ('est-gregos-eusebio', []), ('est-gregos-nazianzeno', []), ('est-gregos-nissa', []), ('est-gregos-origenes', []), ('est-gregos-outros', []), ('est-gregos-paralelos', []), ('est-gregos-teodoreto', []), ('est-ori-siriaco', ['gravar']), ('est-gregos-relatorio', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
