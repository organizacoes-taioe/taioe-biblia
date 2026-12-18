"""Roda, em ordem, todos os scripts da pré-pesquisa de Esdras (pesquisa/ferramentas/base/esd-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/esdras/ (fora do git) e grava esdras/<ccc>/base/<autor>-<obra>.md.
Reusa os caches de II e I Crônicas, Reis e Samuel (Lápide e Caetano em 1samuel/, obras dos Padres): num cache limpo, rodar antes o 2cr-tudo.py (ou ter pesquisa/cache/2cronicas/, 1cronicas/, 2reis/, 1reis/, 2samuel/ e 1samuel/).
Mapa das obras: pesquisa/fontes/esdras.md. O esd-lat-comum.py é módulo (não roda sozinho); o esd-gregos-relatorio.py fecha o grupo grego (ausentes e relatório).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('esd-mod-agostinho', []), ('esd-mod-ambrosio', []), ('esd-mod-bernardo', []), ('esd-mod-catena', []), ('esd-mod-escriva', []), ('esd-mod-gregorio', []), ('esd-mod-jeronimo', []), ('esd-mod-liturgia', []), ('esd-mod-livro', []), ('esd-mod-medievais', []), ('esd-mod-padres', []), ('esd-mod-pistas', []), ('esd-mod-suma', []), ('esd-lat-beda', []), ('esd-lat-caetano', []), ('esd-lat-citacoes', []), ('esd-lat-comestor', []), ('esd-lat-dionisio', []), ('esd-lat-glosa', []), ('esd-lat-isidoro', []), ('esd-lat-lapide', []), ('esd-lat-pistas', []), ('esd-lat-pseudojeronimo', []), ('esd-gregos-catenas', []), ('esd-gregos-cirilo', []), ('esd-gregos-crisostomo', []), ('esd-gregos-eusebio', []), ('esd-gregos-origenes', []), ('esd-gregos-padres', []), ('esd-gregos-paralelos', []), ('esd-gregos-procopio', []), ('esd-gregos-synopsis', []), ('esd-gregos-teodoreto', []), ('esd-ori-efrem', []), ('esd-ori-siriaco', ['gravar']), ('esd-gregos-relatorio', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
