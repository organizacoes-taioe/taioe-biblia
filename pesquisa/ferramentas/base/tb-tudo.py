"""Roda, em ordem, todos os scripts da pré-pesquisa de Tobias (pesquisa/ferramentas/base/tb-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/tobias/ (fora do git) e grava tobias/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de Neemias, Esdras, Crônicas, Reis e Samuel (Lápide em 1samuel/, Dionísio 1551 em esdras/, PG de outros livros).
Mapa das obras: pesquisa/fontes/tobias.md. O tb-lat-comum.py é módulo (não roda sozinho); o tb-gregos-relatorio.py fecha o grupo grego.
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('tb-mod-agostinho', []), ('tb-mod-ambrosio', []), ('tb-mod-bernardo', []), ('tb-mod-catena', []), ('tb-mod-escriva', []), ('tb-mod-gregorio', []), ('tb-mod-jeronimo', []), ('tb-mod-jeronimo-prologo', []), ('tb-mod-liturgia', []), ('tb-mod-livro', []), ('tb-mod-medievais', []), ('tb-mod-padres', []), ('tb-mod-pistas', []), ('tb-mod-suma', []), ('tb-lat-ambrosio', []), ('tb-lat-beda', []), ('tb-lat-citacoes', []), ('tb-lat-comestor', []), ('tb-lat-dionisio', []), ('tb-lat-glosa', []), ('tb-lat-lapide', []), ('tb-lat-pistas', []), ('tb-gregos-apostolicos', []), ('tb-gregos-atanasio', []), ('tb-gregos-basilio', []), ('tb-gregos-catenas', []), ('tb-gregos-cirilo', []), ('tb-gregos-clemente', []), ('tb-gregos-crisostomo', []), ('tb-gregos-damasceno', []), ('tb-gregos-dionisio', []), ('tb-gregos-eusebio', []), ('tb-gregos-nazianzeno', []), ('tb-gregos-nissa', []), ('tb-gregos-origenes', []), ('tb-gregos-outros', []), ('tb-gregos-paralelos', []), ('tb-gregos-teodoreto', []), ('tb-ori-siriaco', ['gravar']), ('tb-gregos-relatorio', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
