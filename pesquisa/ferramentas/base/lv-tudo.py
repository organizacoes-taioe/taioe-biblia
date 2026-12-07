"""Roda, em ordem, todos os scripts da pré-pesquisa do Levítico (pesquisa/ferramentas/base/lv-*.py) e depois monta os BASE.md.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-tudo.py

Cada script baixa a obra UMA vez para pesquisa/cache/levitico/ (fora do git; os PDFs são apagados depois de extraídos, fica o .txt) e
grava levitico/<ccc>/base/<autor>-<obra>.md. Mapa das obras: pesquisa/fontes/levitico.md. Antes, num cache limpo, as cópias de cache/exodo/ e cache/josue/ listadas no mapa (Cirilo, Procópio, Efrém, Teodoreto, Catecismo, liturgia).
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # raiz do repositório
SCRIPTS = [('lv-mod-pistas', []), ('lv-mod-escriva', []), ('lv-mod-suma', []), ('lv-mod-ambrosio', []), ('lv-mod-jeronimo', []), ('lv-mod-agostinho', []), ('lv-mod-padres', []), ('lv-lat-origenes', []), ('lv-lat-agostinho', []), ('lv-lat-isidoro', []), ('lv-lat-beda', []), ('lv-lat-rabano', []), ('lv-lat-ruperto', []), ('lv-lat-hugo', []), ('lv-lat-lapide', []), ('lv-lat-paterio', []), ('lv-lat-hesiquio', []), ('lv-lat-cesario', []), ('lv-lat-bruno', []), ('lv-gregos-teodoreto', []), ('lv-gregos-cirilo', []), ('lv-gregos-procopio', []), ('lv-gregos-origenes', []), ('lv-orientais-efrem', []), ('lv-ori-siriaco', ['gravar']), ('lv-gregos-pistas', [])]
for s, args in SCRIPTS:
    print('==', s, flush=True)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, s + '.py'), *args], cwd=RAIZ)
    if r.returncode:
        raise SystemExit(f'{s} falhou ({r.returncode})')
print('== base-indice --todos', flush=True)
subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(AQUI, '..', 'base-indice.py'), '--todos'], cwd=RAIZ, check=True)
