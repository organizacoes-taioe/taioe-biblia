"""Roda, em ordem, todos os scripts da pré-pesquisa de Josué (pesquisa/ferramentas/base/js-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/josue/ (fora do git; os PDFs são apagados depois de extraídos, fica o .txt) e
grava josue/<ccc>/base/<autor>-<obra>.md. Mapa das obras: pesquisa/fontes/josue.md. O js-mod-pistas.py precisa antes de «baixar».
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('js-lat-origenes', []), ('js-lat-agostinho', []), ('js-lat-agostinho-outras', []), ('js-lat-isidoro', []),
           ('js-lat-pseudobeda', []), ('js-lat-rabano', []), ('js-lat-ruperto', []), ('js-lat-paterio', []), ('js-lat-hilario', []),
           ('js-lat-cesario', []), ('js-lat-ambrosio', []), ('js-lat-jeronimo', []), ('js-lat-hugo-beda', []), ('js-lat-lapide', []),
           ('js-grc-teodoreto', []), ('js-grc-procopio', []), ('js-grc-origenes', []), ('js-grc-cirilo', []), ('js-grc-pistas', []),
           ('js-sir-efrem', []), ('js-ori-siriaco', ['gravar']), ('js-mod-pistas', ['gravar'])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
