"""Conferência final dos arquivos de passagens do grupo mod: cada trecho tem de citar o capítulo do arquivo, trazer frase
célebre dele ou o texto dele na Vulgata. O que não passar sai do arquivo e vira pista (_pistas-mod-conferir.md).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lm-mod-conferir.py
"""
import collections, glob, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _lamentacoes_comum as C
C.CAPS = list(range(1, 6))
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'lm-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
_ss = C.ler(os.path.join(AQUI, 'lm-mod-santos.py'))
ns = {'re': re}
exec(_ss[_ss.index('FR = [(1'):_ss.index('LAT = [')], ns)
pads = 'agostinho ambrosio jeronimo gregorio-magno cipriano tertuliano padres bernardo boaventura medievais poetas tomas afonso afonso-ocr sales teresa joao-da-cruz teresinha montfort vianney granada bossuet bellarmino newman'.split()
cont = collections.Counter()
for c in C.CAPS:
    for g in pads:
        p = os.path.join(C.JOS, f'{c:03d}', 'base', f'{g}-passagens-sobre-lamentacoes.md')
        if not os.path.exists(p):
            continue
        partes = re.split(r'(?m)^(?=\*\*\[)', C.ler(p))
        fica = [partes[0]]
        for x in partes[1:]:
            cont['trechos'] += 1
            cita = any(cc == c for c0, v, *_ in M.citacoes(x) for cc, _v in M.nossos(c0, v))
            frase = any(cc == c and r.search(x.lower()) for cc, _, r in M.FRASES) or any(cc == c and r.search(x) for cc, r in ns['FR'])
            pts = C.cap_vg(x.split('\n', 1)[-1], palavras=None)
            texto = pts.get(c, 0) >= 2
            if cita or frase or texto:
                fica.append(x)
                cont['cita' if cita else 'frase' if frase else 'texto'] += 1
            else:
                cont['saíram'] += 1
                C.pista(c, 'mod-conferir', f'{g}: {x.split(chr(10))[0].strip("*[]")[:200]} (o capítulo não se confirmou no trecho)')
        if len(fica) == 1:
            os.remove(p)
        elif len(fica) < len(partes):
            t = ''.join(fica)
            t = re.sub(r'(Is \d+; )\d+( trecho)', lambda m: f'{m.group(1)}{len(fica) - 1}{m.group(2)}', t, count=1)
            open(p, 'w', encoding='utf-8', newline='\n').write(t.rstrip('\n') + '\n')
C.gravar_extras('mod-conferir')
M.registrar('lm-mod-conferir', 'conferência dos trechos de passagens', [], str(dict(cont)))
print(dict(cont))
