"""Orígenes sobre Mateus: Commentarium X–XVII (grego, khazarzar), Commentariorum series (latim, GCS 38, OCR),
fragmentos das catenas (grego, GCS 41.1, OCR) e Scholia (PG 17). Baixados por curl em pesquisa/cache/mateus/.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-gregos-origenes.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
G = importlib.import_module('mt-gregos-comum')
M = C.CACHE
AU = 'Orígenes (c. 185–c. 253)'
KH = 'Origenes_PG 11-17'


def gravar(arq, tit, por_cap, campos, nota, script, obra, medir=True, extra=''):
    prob = [extra] if extra else []
    for c, partes in sorted(por_cap.items()):
        corpo = '\n\n'.join(partes)
        if medir:
            d = G.dominante(c, corpo)
            if d is None:
                prob.append(f'{c} sem medida')
            elif d is not True:
                prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
        C.gravar(c, arq, tit, campos(c), corpo, nota)
    G.registrar(script, obra, list(por_cap), len(por_cap), '; '.join(prob))
    print(script, {c: sum(map(len, p)) for c, p in sorted(por_cap.items())}, prob)


# 1. Commentarium X–XVII
t = '\n'.join(G.limpar(C.ler(os.path.join(C.RAIZ, 'cache', 'esdras', 'orig-Commentarium-in-evangelium-Matthaei.pdf.txt'))))
t += '\n' + '\n'.join(G.limpar(C.ler(os.path.join(M, 'kh', 'orig-Commentarium-in-evangelium-Matthaei_.pdf.txt'))))
ms = [m for m in re.finditer(r'(?<![\d.])(1[0-7])\.([1-9]\d?)(?![\d.])', t)]
secs, ant = [], (10, 0)
for m in ms:
    k = (int(m.group(1)), int(m.group(2)))
    if k > ant and (k[0] == ant[0] and k[1] - ant[1] < 4 or k[0] == ant[0] + 1 and k[1] < 4):
        secs.append((m.start(), k))
        ant = k
por, cap = {}, 13
for i, (p, k) in enumerate(secs):
    seg = t[0 if i == 0 else p:secs[i + 1][0] if i + 1 < len(secs) else len(t)].strip()
    refs = [int(x) for x in re.findall(r'\((\d\d), ?\d', seg[:700])]
    r = next((x for x in refs if cap <= x <= cap + 2 and x <= 22), None)
    if r:
        cap = r
    else:
        pt = C.pontuar(seg[:900])
        for x in (cap + 1,):
            if pt.get(x, 0) >= 8 and pt.get(x, 0) > 2 * pt.get(cap, 0) and x <= 22:
                cap = x
    por.setdefault(cap, []).append(seg)
gravar('origenes-commentarium-in-matthaeum', 'Orígenes, Commentarium in evangelium Matthaei (tomos X–XVII)', por,
       lambda c: G.campos(AU, 'Commentarium in evangelium Matthaei, tomos X–XVII', f'Mt {c}', 'PG 13 (texto digitado do khazarzar)',
                          G.kh(KH, 'Commentarium in evangelium Matthaei.pdf') + ' e ' + G.kh(KH, 'Commentarium in evangelium Matthaei_.pdf'), 'as seções do capítulo, inteiras'),
       'Corte por seções (tomo.parágrafo), pela referência do lema; uma seção que passa ao capítulo seguinte fica onde começa.',
       'mt-gregos-origenes.py (tomos)', 'Orígenes, Commentarium in Matthaeum X–XVII', extra=f'{len(secs)} seções, até {secs[-1][1]}')


# 2. Commentariorum series (latim), por página da GCS 38
def sem_aparato(bloco_pagina):
    out = []
    for b in re.split(r'\n\s*\n', bloco_pagina):
        b = b.strip()
        if len(b) < 4:
            continue
        if re.match(r'\d+f{0,2}[.,]? +(Vgl|Vel|Matth|Mattl|Marc|Mare|Luc|Ioh|Joh|Psal|Gen|Exod|Röm|Rom|Isa|Act|Tit|Pred|I |II )', b) or b.count('|') >= 2 or 'Vgl.' in b or 'Vel.' in b:
            break
        out.append(b)
    return '\n\n'.join(out)


L = C.ler(os.path.join(M, 'gcs38.txt')).split('\n')
CAB = re.compile(r'(?:Matth|Mt)\. ?(2[2-7]), ?\d')
heads = [i for i, l in enumerate(L) if len(l) < 90 and CAB.search(l) and ('klärung' in l or re.search(r'[CG]om', l))]
ini = next(i for i in range(250, heads[0]) if re.search(r'audi(\(?e\)?)?ntes|Sadducaeis', L[i]))
fim = heads[-1] + 70
lim = [ini] + heads + [fim]
por, cap = {}, 22
for n in range(len(lim) - 1):
    a, b = lim[n], lim[n + 1]
    head = L[a] if n else 'Matth. 22, 34'
    m = CAB.search(head)
    c1 = int(m.group(1)) if m else cap
    if not (cap <= c1 <= cap + 1):
        c1 = cap
    cap = c1
    seg = sem_aparato('\n'.join(L[a + (1 if n else 0):b]))
    cs = {c1}
    m2 = re.search(r'— ?(2[2-7]), ?\d', head)
    if m2 and c1 < int(m2.group(1)) <= c1 + 1:
        cs.add(int(m2.group(1)))
    for c in cs:
        por.setdefault(c, []).append(seg)
gravar('origenes-commentariorum-series', 'Orígenes, Commentariorum series in Matthaeum (versão latina antiga)', por,
       lambda c: G.campos(AU + '; versão latina antiga', 'Commentariorum in Matthaeum series', f'Mt {c}', 'GCS 38 (Klostermann, Origenes Werke XI, 1933)',
                          'https://archive.org/details/origenes-werke.-bd.-11-1933', 'as páginas da edição cujo título corrente é do capítulo', 'lat'),
       'OCR não revisto; aparato tirado por script (pode sobrar resto ou faltar linha de fim de página). Corte por PÁGINA: o começo e o fim transbordam para os capítulos vizinhos. Edição de 1933: citação curta.',
       'mt-gregos-origenes.py (series)', 'Orígenes, Commentariorum series', medir=False, extra='sem medida de miolo (latim): pelos títulos correntes')

# 3. Fragmentos (GCS 41.1)
L = C.ler(os.path.join(M, 'gcs41.txt')).split('\n')
ents, ant = [], (1, 1)
for i, l in enumerate(L):
    m = re.match(r'\s*Matth\.? *(\d{1,2}), ?(\d+)', l)
    if m and i > 850 and i < 18600 and len(l) < 40:
        k = (int(m.group(1)), int(m.group(2)))
        if k[0] >= ant[0] and k[0] <= ant[0] + 1 and k[0] <= 28:
            ents.append((i, k))
            ant = k
por = {}
for n, (i, k) in enumerate(ents):
    b = ents[n + 1][0] if n + 1 < len(ents) else i + 40
    bloco = []
    for p in re.split(r'\n\s*\n', '\n'.join(L[i + 1:b])):
        p = p.strip()
        if len(p) < 25 or p.count('|') >= 1 or 'Vgl' in p or re.search(r'Ol?C|Cl\[|\bunter\b|Cord\.|Cramer', p):
            continue
        if len(re.findall(r'[α-ωἀ-ῼ]', p)) > len(p) * 0.4:
            bloco.append(p)
    if bloco:
        por.setdefault(k[0], []).append(f'### Mt {k[0]},{k[1]}\n\n' + '\n\n'.join(bloco))
gravar('origenes-fragmenta-in-matthaeum', 'Orígenes, fragmentos das catenas sobre Mateus', por,
       lambda c: G.campos(AU + ' (fragmentos de catenas; autenticidade desigual)', 'Fragmenta in Matthaeum', f'Mt {c}', 'GCS 41 (Klostermann–Benz, Origenes Werke XII/1, 1941)',
                          'https://archive.org/details/origenes-werke.-bd.-12.1-1941', 'os fragmentos do capítulo (texto grego; aparato tirado)'),
       'OCR grego não revisto; aparato e notas tirados por script (pode sobrar resto). Edição moderna: citação curta.',
       'mt-gregos-origenes.py (fragmentos)', 'Orígenes, Fragmenta (GCS 41.1)', extra=f'{len(ents)} fragmentos')

# 4. Scholia (PG 17)
t = '\n'.join(G.limpar(C.ler(os.path.join(M, 'kh', 'orig-Scholia-in-Matthaeum.pdf.txt'))))
ms = list(re.finditer(r'ΚΕΦ\.\s*([^.\s]{1,5})\.', t))
GN = {'Α': 1, 'Β': 2, 'Γ': 3, 'Δ': 4, 'Ε': 5, 'Ϛ': 6, 'Ζ': 7, 'Η': 8, 'Θ': 9, 'Ι': 10, 'Κ': 20}
por, ant = {}, 0
for i, m in enumerate(ms):
    n = sum(GN.get(x, 0) for x in m.group(1).replace('S', 'Ϛ'))
    if n < ant or n > 28:
        n = ant + 1
    ant = n
    por.setdefault(n, []).append(t[0 if i == 0 else m.start():ms[i + 1].start() if i + 1 < len(ms) else len(t)].strip())
gravar('origenes-scholia-in-matthaeum', 'Orígenes (atrib.), Scholia in Matthaeum', por,
       lambda c: G.campos(AU + ' (atribuição discutida)', 'Scholia in Matthaeum', f'Mt {c}', 'PG 17, 289 ss.',
                          G.kh(KH, 'Scholia in Matthaeum.pdf'), 'os escólios do capítulo'), 'Corte pelos cabeçalhos ΚΕΦ.', 'mt-gregos-origenes.py (scholia)', 'Orígenes, Scholia in Matthaeum')
C.finalizar()
