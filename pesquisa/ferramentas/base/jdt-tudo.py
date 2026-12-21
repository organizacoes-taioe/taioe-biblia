"""Roda, em ordem, todos os scripts da pré-pesquisa de Judite (pesquisa/ferramentas/base/jdt-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/judite/ (fora do git) e grava judite/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de Tobias, Neemias, Esdras, Crônicas, Reis e Samuel (Lápide em 1samuel/, Dionísio 1551 em esdras/, PG de outros livros).
Mapa das obras: pesquisa/fontes/judite.md. O jdt-lat-comum.py é módulo (não roda sozinho); o jdt-gregos-relatorio.py fecha o grupo grego.
Não foi rodado inteiro (cada script rodou sozinho em 2026-12-21).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('jdt-mod-agostinho', []), ('jdt-mod-ambrosio', []), ('jdt-mod-bernardo', []), ('jdt-mod-catena', []), ('jdt-mod-escriva', []), ('jdt-mod-gregorio', []), ('jdt-mod-jeronimo', []), ('jdt-mod-jeronimo-prologo', []), ('jdt-mod-liturgia', []), ('jdt-mod-medievais', []), ('jdt-mod-padres', []), ('jdt-mod-pistas', []), ('jdt-mod-poetas', []), ('jdt-mod-suma', []), ('jdt-lat-citacoes', []), ('jdt-lat-comestor', []), ('jdt-lat-dionisio', []), ('jdt-lat-glosa', []), ('jdt-lat-lapide', []), ('jdt-lat-pistas', []), ('jdt-lat-rabano', []), ('jdt-gregos-apostolicos', []), ('jdt-gregos-atanasio', []), ('jdt-gregos-basilio', []), ('jdt-gregos-catenas', []), ('jdt-gregos-cirilo', []), ('jdt-gregos-clemente', []), ('jdt-gregos-crisostomo', []), ('jdt-gregos-damasceno', []), ('jdt-gregos-dionisio', []), ('jdt-gregos-eusebio', []), ('jdt-gregos-nazianzeno', []), ('jdt-gregos-nissa', []), ('jdt-gregos-origenes', []), ('jdt-gregos-outros', []), ('jdt-gregos-paralelos', []), ('jdt-gregos-teodoreto', []), ('jdt-ori-siriaco', ['gravar']), ('jdt-gregos-relatorio', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
