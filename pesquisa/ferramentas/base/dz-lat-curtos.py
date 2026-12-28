"""Textos curtos do Corpus Corporum: Patério (8106), Isidoro (8215, 8202, 8209), Hugo de São Vítor (Joel 11057, Abdias 11063), Beda (Hab 3, 8456),
Gerhoh (Hab 3, 11480), pseudo-Bernardo (Mq 6,8, 11271). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-lat-curtos.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dz-lat-comum')
C = T.C

# Patério: cada seção vai pelo lugar da nota de rodapé do seu título
L = C.cc_linhas(8106)
a = next(i for i, l in enumerate(L) if 'De Testimoniis in Oseam prophetam' in l)
b = next(i for i in range(a, len(L)) if 'Evangelium secundum Matthaeum' in L[i])
ABR = {'Os': 0, 'Ose': 0, 'Osee': 0, 'Joel': 1, 'Amos': 2, 'Abd': 3, 'Jon': 4, 'Mich': 5, 'Nah': 6, 'Naum': 6, 'Hab': 7, 'Habac': 7, 'Abac': 7,
       'Soph': 8, 'Sophon': 8, 'Agg': 9, 'Aggae': 9, 'Zac': 10, 'Zach': 10, 'Malac': 11, 'Mal': 11, 'Malach': 11}
REF = re.compile(r'\b(' + '|'.join(sorted(ABR, key=len, reverse=True)) + r')\.?\s+([IVXL]+)\s*,\s*(\d+)')
notas = {}
for l in L[a:b + 200]:
    m = re.match(r'^\s+(\d+): \((.*)', l)
    if m:
        notas.setdefault(m.group(1), m.group(2))


def nv(i, c, v):
    if (i, c) == (0, 1) and v >= 10 or (i, c) == (0, 2) and v >= 24:
        return 2
    if i == 1:
        return 3 if (c == 2 and v >= 28) else 4 if c == 3 else c
    if (i, c) == (10, 1) and v >= 18:
        return 2
    if i == 11 and c == 4:
        return 3
    return min(c, T.NCAP[i])


ini = [i for i in range(a, b) if re.match(r'\s*CAP(\.|UT)\s+([IVXL]+|PRIMUM)', L[i])]
por, ult, sem = {}, (0, 1), 0
for n, i in enumerate(ini):
    seg = C.cortar(L, i, ini[n + 1] if n + 1 < len(ini) else b)
    refs = [notas.get(x, '') for x in re.findall(r'\[(\d{3,4})\]', seg[:400])]
    m = next((q for r in refs if (q := REF.search(r))), None)
    if m:
        k = ABR[m.group(1)]
        ult = (k, nv(k, C.romano(m.group(2)), int(m.group(3))))
    else:
        sem += 1
        p = T.pontos(seg)
        ult = max(p, key=p.get) if p and max(p.values()) >= 8 else ult
    por.setdefault(ult, []).append((seg, 'as sentenças do capítulo que Patério comenta (excertos de São Gregório)'))
print('patério sem nota', sem, 'de', len(ini))
T.gravar('paterio-de-testimoniis', 'Patério (séc. VI–VII)', 'Liber de expositione Veteris ac Novi Testamenti, De testimoniis in prophetas', por, 'PL 79',
         C.cc_url(8106), 'Excertos de São Gregório Magno. Capítulo pela nota de rodapé de cada seção.', problemas=[])

# Isidoro: a notícia de cada profeta vai no cap. 1
for slug, idno, obra, rxs in (
        ('isidoro-prooemia', 8215, 'In libros Veteris ac Novi Testamenti prooemia', [r'^\s+De ' + n + r'\w*\.?\s*$' for n in ('Osee', 'Joel', 'Amos', 'Abdia', 'Jona', 'Michaea', 'Nahum', 'Habacuc', 'Sophonia', 'Aggaeo', 'Zacharia', 'Malachia')]),
        ('isidoro-allegoriae', 8202, 'Allegoriae quaedam Scripturae Sacrae', [r'^\s+' + n + r'\b' for n in ('Osee', 'Joel,', 'Amos,', 'Abdias,', 'Jonas', 'Michaeas', 'Nahum', 'Habacuc', 'Sophonias', 'Aggaeus', 'Zacharias', 'Malachias,')]),
        ('isidoro-de-ortu', 8209, 'De ortu et obitu Patrum', [r'^\s+' + n for n in ('Osee ', 'Joel ', 'Amos, pastor', 'Abdias ', 'Jonas, columba', 'Michaeas, de', 'Nahum ', 'Habacuc, de', 'Sophonias, de', 'Aggaeus, natus', 'Zacharias ', 'Malachias post')])):
    L = C.cc_linhas(idno)
    pos = []
    j = next((k for k, l in enumerate(L) if re.match(rxs[0], l)), 0)
    for i, rx in enumerate(rxs):
        k = next((k for k in range(j, len(L)) if re.match(rx, L[k])), None)
        if k is None or (pos and k - pos[-1][1] > 150):
            k = None
        if k is not None:
            pos.append((i, k))
            j = k + 1
        else:
            T.M[i].ausente(1, 'lat', f'Isidoro, {obra}: entrada do profeta não localizada (Corpus Corporum {idno}).')
    por = {}
    for n, (i, k) in enumerate(pos):
        fim = pos[n + 1][1] if n + 1 < len(pos) else k + 14
        por[(i, 1)] = [(C.cortar(L, k, min(fim, k + 45)), 'a figura do profeta')]
    T.gravar(slug, 'Santo Isidoro de Sevilha (c. 560–636)', obra, por, 'PL 83', C.cc_url(idno), 'Notícia sobre o profeta e o livro.')

# obras inteiras de um livro ou passagem
for slug, idno, autor, obra, i, ed in (('hugo-vitor-in-joelem', 11057, 'Hugo de São Vítor († 1141; atribuição do Corpus Corporum)', 'Adnotatiunculae in Joelem', 1, 'PL 175'),
                                        ('hugo-vitor-in-abdiam', 11063, 'Hugo de São Vítor († 1141; atribuição do Corpus Corporum)', 'Expositio in Abdiam', 3, 'PL 175'),
                                        ('beda-in-canticum-habacuc', 8456, 'São Beda († 735)', 'Allegorica expositio in Canticum Habacuc', 7, 'PL 91'),
                                        ('gerhoh-canticum-habacuc', 11480, 'Gerhoh de Reichersberg (1093–1169)', 'Expositio in canticum Habacuc', 7, 'PL 194'),
                                        ('bernardo-in-michaeae-6-8', 11271, 'Autor incerto (atribuído a São Bernardo)', 'In verba Michaeae cap. VI, v. 8', 5, 'PL 184')):
    L = C.cc_linhas(idno)
    if i == 1:
        chs = [(1, c) for c in range(1, 5)]
        r = T.segmentar(L, 0, len(L), 20, chs, titulo=None)
        r[min(r, key=r.get)] = 0
        o = sorted(r, key=r.get)
        por = {k: [(C.cortar(L, r[k], r[o[n + 1]] if n + 1 < len(o) else len(L)), 'o capítulo (fronteiras pelos trigramas, aproximadas)')] for n, k in enumerate(o)}
    else:
        cap = {3: 1, 7: 3, 5: 6}[i]
        por = {(i, cap): [(C.cortar(L, 0, len(L)), 'a obra inteira')]}
    T.gravar(slug, autor, obra, por, ed, C.cc_url(idno))
T.extras()
