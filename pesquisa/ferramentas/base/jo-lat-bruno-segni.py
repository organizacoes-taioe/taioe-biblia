"""São Bruno de Segni (Bruno de Asti, †1123), Expositio in Iob (PL 164, 551–696; OCR do archive.org patrologiaecur164mign), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-bruno-segni.py

Do «INCIPIT EXPOSITIO IN JOB» (l. 40524; a «Admonitio» do editor Marchesi, l. 40499, e a prefácio entram no cap. 1) a «INCIPIT EXPOSITIO IN PSALMOS» (l. ~51171).
Inícios pelos títulos «CAPUT N» do OCR; os que o OCR perdeu (3, 11, 20, 21, 25, 29, 31, 33) pelo lema da NV (os versículos vêm citados entre « »). Bruno cita a Vulgata.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/patrologiaecur164mign'
GRUPO = 'lat-b-bruno'
p = C.baixar('https://archive.org/download/patrologiaecur164mign/patrologiaecur164mign_djvu.txt', 'pl164_djvu.txt', minimo=1000000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(40400, 40600) if re.search(r'ADMONITIO|AUMONITIO', L[i]))
a1 = next(i for i in range(a0 + 5000, a0 + 13000) if re.search(r'EXPOSITIO\s+IN\s+PSALMOS', L[i])) - 3
INI = {}
prev = 0
for i in range(a0, a1):
    m = re.match(r'^\s*CAPUT\s+(PRIMUM|[IVXLl\.]+)\s*[\[\.]*\s*[A-D]?\s*$', L[i])
    if not m:
        continue
    t = m.group(1)
    r = 1 if t == 'PRIMUM' else None
    if r is None:
        try:
            r = C.romano(t.replace('l', 'I').replace('.', ''))
        except Exception:
            continue
    if r == prev and 'XXXVII' in t and '[' in L[i]:
        r = 38
    if r <= prev or r > prev + 3:
        continue
    INI.setdefault(r, i)
    prev = r
INI[1] = a0
# capítulos que o OCR perdeu: primeiro parágrafo « » com lema no capítulo, entre os vizinhos
falt = [c for c in C.CAPS if c not in INI]
print('perdidos pelo OCR:', falt)
for c in falt:
    ant = max(x for x in INI if x < c)
    prox = min([x for x in INI if x > c] + [43])
    lo = INI[ant]
    hi = INI[prox] if prox in INI else a1
    ach = None
    for i in range(lo + 1, hi):
        if L[i].lstrip().startswith(('«', '»', '"')):
            blob = ' '.join(L[i:i + 4])
            lm = C.lema(blob.replace('»', ' '), n=3, minimo=2)
            if lm and lm[0] == c:
                ach = i
                break
    if ach is None:
        C.ausente(c, GRUPO, f'Bruno de Segni, Expositio in Iob: início do cap. {c} não achado (OCR); o trecho está no capítulo anterior.')
        continue
    INI[c] = ach
caps = sorted(INI)
for k in range(len(caps) - 1):
    assert INI[caps[k]] < INI[caps[k + 1]], (caps[k], INI)
for cap in caps:
    a = INI[cap] if cap > 1 else a0
    b = next((INI[x] for x in caps if x > cap), a1)
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {'Autor': 'São Bruno de Segni (c. 1045–1123)',
              'Obra': 'Expositio in Iob' + (' (com a Admonitio do editor Marchesi e o prefácio)' if cap == 1 else ''),
              'Passagem': f'Jó {cap} (Vulgata)', 'Edição': 'PL 164, 551–696 (Migne; ed. Marchesi, Veneza 1651; OCR do archive.org)', 'Fonte': URL,
              'Cobre': 'o capítulo inteiro, versículo a versículo (cita cada versículo entre « »)' + ('; início fixado pelo lema da NV (OCR perdeu o título)' if cap in falt else ''),
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'bruno-segni-expositio-in-iob', 'São Bruno de Segni, Expositio in Iob', campos, corpo,
             'OCR com erros (cabeçalhos de coluna da PL e notas de Marchesi misturados); conferir antes de citar. ' + C.NUMERACAO)
    print('Jó', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'jo-lat-bruno-segni.py', 'Bruno de Segni, Expositio in Iob (PL 164, archive.org patrologiaecur164mign, l. %d–%d)' % (a0, a1), ['bruno-segni-expositio-in-iob'], 'OCR com erros; início dos caps. %s pelo lema da NV' % falt)
