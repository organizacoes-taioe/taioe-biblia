"""Roda, em ordem, todos os scripts da pré-pesquisa do Êxodo (pesquisa/ferramentas/base/ex-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/exodo/ (fora do git; os PDFs são apagados depois de extraídos, fica o .txt) e
grava exodo/<ccc>/base/<autor>-<obra>.md. Mapa das obras: pesquisa/fontes/exodo.md. O ex-mod-pistas.py precisa antes de «baixar» (ou da cópia de cache/josue/modernos).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('ex-lat-origenes', []), ('ex-lat-agostinho', []), ('ex-lat-isidoro', []), ('ex-lat-rabano', []), 
           ('ex-lat-ruperto', []), ('ex-lat-beda', []), ('ex-lat-paterio', []), ('ex-lat-lapide', []), ('ex-lat-hugo', []), 
           ('ex-lat-cesario', []), ('ex-lat-agostinho-outras', []), ('ex-lat-ambrosio', []), ('ex-lat-jeronimo', []), 
           ('ex-lat-hilario', []), ('ex-gregos-teodoreto', []), ('ex-gregos-cirilo', []), ('ex-gregos-procopio', []), 
           ('ex-gregos-nissa', []), ('ex-gregos-origenes', []), ('ex-orientais-efrem', []), ('ex-ori-siriaco', ['gravar']), 
           ('ex-gregos-pistas', []), ('ex-mod-pistas', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
