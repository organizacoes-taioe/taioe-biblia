"""Teofilato, Enarratio in Evangelium Joannis: só as linhas gregas do OCR da PG 123 (caps. 1–7; patrologicursus03migngoog) e da PG 124
(caps. 8–21; patrologicursus37migngoog), baixados do archive.org em cache/joao/.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-gregos-teofilato.py [ver]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
G = importlib.import_module('joao-gregos-comum')
A = C.ler(os.path.join(C.CACHE, 'pg123.txt')).split('\n')
B = C.ler(os.path.join(C.CACHE, 'patrologicursus37migngoog.txt')).split('\n')


def chave(s):
    return ''.join(re.findall(r'[α-ω]', C.sem_acento(s).lower().replace('ς', 'σ')))


def achar(L, a, b, frags):
    for i in range(a, b):
        x = chave(L[i] + L[i + 1])
        if any(f in x for f in frags):
            return i
    return None


def grego(seg):
    out = []
    for l in seg:
        g = len(re.findall(r'[α-ωἀ-ῼά-ώ]', l.lower()))
        la = len(re.findall(r'[a-zA-Z]', l))
        if g > 3 and g > 2 * la:
            out.append(l.strip())
    return '\n'.join(out).strip()


prob = []
# PG 123: caps. 1–7. O começo de cada um: lema em grego; senão o primeiro título corrente
ini = {1: 84683}
ant = 84683
FR = {2: ('τριτηγαμοσ', 'γαμοσεγενετο'), 3: ('εκτωνφαρισαιων',), 4: ('ωσουνεγνω', 'εγνωοκυριοσ'), 5: ('εορτητωνιουδ',),
      6: ('περαντησθαλασσ',), 7: ('περιεπατειοιησ', 'μεταταυταπεριεπ')}
ROM = {2: 'Il', 3: 'IIl', 4: 'IV', 5: 'V', 6: 'VI', 7: 'VII'}
ini_mao = {3: 89409}  # «Περὶ τοῦ Νικοδήμου» (título do capítulo, achado à mão)
for c, fr in FR.items():
    if c in ini_mao:
        ini[c] = ant = ini_mao[c]
        continue
    head = next((i for i in range(ant, len(A)) if 'JOANNIS' in A[i] and re.search(r'CA[PD]\.? *%s\.' % ROM[c], A[i])), None)
    lem = achar(A, ant + 100, (head or len(A) - 2) + 250 if head else len(A) - 2, fr)
    p = lem if lem is not None and (head is None or lem > head - 800) else head
    if p is None:
        prob.append(f'{c}: sem âncora')
        continue
    if p != lem:
        prob.append(f'{c}: começa no título corrente (aprox.)')
    ini[c] = ant = p
# PG 124: caps. 8–21
i124 = {8: 447, 9: 2502, 10: 4191, 11: 5693, 12: 7579, 13: 9828, 15: 13319, 17: 15604, 18: 16815, 19: 18366, 21: 21342}
for c, a, b, fr in ((14, 9900, 13319, ('ταρασσεσθωυμων', 'μηταρασσεσθω')), (16, 13400, 15604, ('σκανδαλισθητε',)), (20, 18500, 21342, ('μιατωνσαβ', 'μιατωνσαδ', 'τωνσαδδατ', 'σκοτιαςετι', 'σκοτιασετι', 'μαγδαληνηερχε'))):
    p = achar(B, a, b, fr)
    if p is None:
        prob.append(f'{c}: sem âncora')
    else:
        i124[c] = p
fim124 = 23126
if 'ver' in sys.argv:
    for L, d in ((A, ini), (B, i124)):
        for c in sorted(d):
            print(c, d[c], grego(L[d[c]:d[c] + 40])[:120].replace('\n', ' '))
    print(prob)
    sys.exit()
segs = {}
for L, d, fim, url, vol in ((A, ini, len(A), 'https://archive.org/details/patrologicursus03migngoog', 123),
                            (B, i124, fim124, 'https://archive.org/details/patrologicursus37migngoog', 124)):
    o = sorted(d, key=d.get)
    assert o == sorted(o), o
    for n, c in enumerate(o):
        segs[c] = (grego(L[d[c]:d[o[n + 1]] if n + 1 < len(o) else fim]), url, vol)
for c, (corpo, url, vol) in sorted(segs.items()):
    d = G.dominante(c, corpo)
    if d is None:
        prob.append(f'{c} sem medida ({len(corpo)} car.)')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    C.gravar(c, 'teofilato-enarratio-in-joannem', 'Teofilato de Ocrida, Enarratio in Evangelium Joannis',
             G.campos('Teofilato, arcebispo de Ocrida (c. 1050–c. 1126)', 'Ἑρμηνεία εἰς τὸ κατὰ Ἰωάννην Εὐαγγέλιον', f'Jo {c}', f'PG {vol}', url, 'o capítulo, só o grego'),
             corpo, 'OCR grego não revisto; a tradução latina e as notas foram tiradas por script (pode faltar linha curta ou sobrar nota). Bordas aproximadas.')
C.finalizar()
falta = sorted(set(range(1, 22)) - set(segs))
if falta:
    prob.append(f'sem âncora: {G.faixa(falta)}')
G.registrar('joao-gregos-teofilato.py', 'Teofilato, Enarratio in Joannem', list(segs), len(segs), '; '.join(prob))
print(prob, {c: len(s[0]) // 1000 for c, s in sorted(segs.items())})
