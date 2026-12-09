"""Roda, em ordem, todos os scripts da pré-pesquisa de Juízes (pesquisa/ferramentas/base/jz-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/juizes/ (fora do git; os PDFs são apagados depois de extraídos, fica o .txt) e
grava juizes/<ccc>/base/<autor>-<obra>.md. Mapa das obras: pesquisa/fontes/juizes.md (enquanto não houver: pesquisa/fontes/juizes-relatorios/). Num cache limpo, ver nos relatórios dos grupos as cópias de cache/josue/ e cache/levitico/ (Procópio, Efrém, Teodoreto, Crisóstomo, Syriac Corpus, Catecismo, liturgia).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('jz-mod-pistas', []), ('jz-mod-escriva', []), ('jz-mod-suma', []), ('jz-mod-ambrosio', []), ('jz-mod-jeronimo', []), ('jz-mod-agostinho', []), ('jz-mod-padres', []), ('jz-lat-origenes', []), ('jz-lat-agostinho', []), ('jz-lat-isidoro', []), ('jz-lat-pseudobeda', []), ('jz-lat-isidoro-alegorias', []), ('jz-lat-rabano', []), ('jz-lat-ruperto', []), ('jz-lat-hugo', []), ('jz-lat-lapide', []), ('jz-lat-paterio', []), ('jz-lat-cesario', []), ('jz-lat-jeronimo', []), ('jz-lat-comestor', []), ('jz-gregos-teodoreto', []), ('jz-gregos-procopio', []), ('jz-gregos-origenes', []), ('jz-gregos-crisostomo', []), ('jz-gregos-efrem', []), ('jz-ori-siriaco', ['gravar']), ('jz-gregos-pistas', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
