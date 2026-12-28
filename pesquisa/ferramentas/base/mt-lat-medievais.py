"""Rábano Mauro (PL 107), Cristiano de Stavelot (PL 106), Glosa ordinaria (PL 114), por OCR; Ruperto e Pedro Comestor (Corpus Corporum do cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-lat-medievais.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mt-lat-comum')
C = T.C


def ocr(nome, A, B, slug, autor, obra, edicao, fonte, nota, titulo=T.CAP_RE, folga=(20, 20), passo=25, bonus=30):
    r = T.segmentar(T.linhas(nome), A, B, passo, C.CAPS, titulo=titulo, bonus=bonus)
    print(slug, {c: r[c] + 1 for c in sorted(r)})
    T.gravar(slug, autor, obra, T.trechos(nome, r, B, folga=folga, A=A, cobre='o capítulo (fronteiras aproximadas, com folga)', nota_linha='; fronteiras aproximadas'),
             edicao, fonte, nota, [f'sem corte: caps {f}' for f in [sorted(set(C.CAPS) - set(r))] if f])


ocr('pl107_djvu.txt', 54850, 86100, 'rabano-in-matthaeum', 'Rábano Mauro (c. 780–856)', 'Commentariorum in Matthaeum libri VIII',
    'PL 107, 727–1156', 'https://archive.org/details/patrologiaecursu0107mign', 'OCR sem correção, duas colunas. Corte pelos títulos CAPUT e trigramas da Vulgata.')
ocr('pl106_djvu.txt', 98960, 117300, 'cristiano-de-stavelot-in-matthaeum', 'Cristiano de Stavelot (Drutmaro, séc. IX)', 'Expositio in Matthaeum Evangelistam',
    'PL 106, 1261–1504', 'https://archive.org/details/patrologiaecursu0106mign', 'OCR ruim, duas colunas, sem títulos de capítulo no corpo: corte por trigramas da Vulgata.')
ocr('pl114_djvu.txt', 5110, 14536, 'glosa-ordinaria-matthaeum', 'Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão)', 'Glossa ordinaria, Evangelium secundum Matthaeum',
    'PL 114, 63–178', 'https://archive.org/details/patrologiaecursu0114mign', 'OCR sem correção, duas colunas. Corte pelos títulos CAPUT e trigramas.')

# Ruperto: CAP. II–XII no texto (Mt 2–12); o «CAP. XIII» é a Paixão (Mt 26): o autor salta Mt 13–25
L, url = T.cc(10879)
ini = {}
for i, l in enumerate(L):
    m = re.match(r'^CAP\. ([IVXL]+)\.', l)
    if m and C.romano(m.group(1)) <= 12:
        ini[C.romano(m.group(1))] = i
ini[1] = next(i for i, l in enumerate(L) if 'LIBER PRIMUS.' in l)
x = next(i for i, l in enumerate(L) if 'LIBER DECIMUS.' in l)
i13 = next(i for i in range(x, len(L)) if L[i].startswith('CAP. XIII.'))
ini.update(T.segmentar(L, i13, len(L), 30, [26, 27, 28]))
ini[28] = next(i for i, l in enumerate(L) if 'LIBER DECIMUS TERTIUS.' in l)  # o livro XIII é o da Ressurreição
marcas = T.monotono(ini)
por = T.fatiar(L, marcas)
por[12] = [(C.cortar(L, ini[12], x), 'o capítulo inteiro')]
for c in range(13, 26):
    C.ausente(c, 'lat', 'Ruperto, De gloria et honore super Matthaeum (PL 168): o comentário salta de Mt 12 para a Paixão (Mt 26).')
T.gravar('ruperto-de-gloria-et-honore-in-matthaeum', 'Ruperto de Deutz (c. 1075–1129)', 'De gloria et honore Filii hominis super Matthaeum, libri XIII', por,
         'PL 168', url, 'Mt 1–12 cortado pelos títulos CAP.; Mt 26–27 (livros X–XII) por trigramas da Vulgata; no 28, o livro XIII inteiro (Ressurreição, pouco presa ao texto). Ruperto digride muito.')

# Comestor, Historia evangelica: capítulos próprios (harmonia); entra cada um no capítulo de Mt que mais cita
L, url = T.cc(11575)
a = next(i for i, l in enumerate(L) if l.strip() == 'HISTORIA EVANGELICA.')
b = next((i for i in range(a, len(L)) if re.match(r'^\s+HISTORIA (LIBRI )?(ACT|APOST)', L[i])), len(L))
ms = [i for i in range(a, b) if re.match(r'^\s+CAP\. [IVXL]+\.', L[i])]
achou = collections.defaultdict(list)
for k, i in enumerate(ms):
    j = ms[k + 1] if k + 1 < len(ms) else b
    t = C.cortar(L, i, j)
    p = T.pontos(t)
    if p:
        c = max(p, key=p.get)
        if p[c] >= 4:
            achou[c].append((p[c], i, t, L[i].strip()))
por = {}
for c, ls in achou.items():
    ls.sort(reverse=True)
    for q, i, t, tit in ls[12:]:
        C.pista(c, 'lat', f'Comestor, Historia evangelica, {tit} (cc_11575, linha {i + 1})')
    por[c] = [(t, tit) for q, i, t, tit in sorted(ls[:12], key=lambda x: x[1])]
T.gravar('comestor-historia-evangelica', 'Pedro Comestor († c. 1178)', 'Historia scholastica, Historia evangelica', por, 'PL 198', url,
         'Harmonia dos quatro Evangelhos: entraram os capítulos cujo texto citado é sobretudo de Mateus (por trigramas; podem tratar também de paralelos).', passagens=True)

# Isidoro, Allegoriae (Novo Testamento): itens sobre figuras de Mateus
L, url = T.cc(8202)
a = next(i for i, l in enumerate(L) if 'EX NOVO TESTAMENTO.' in l)
notas = {}
for l in L[a:]:
    m = re.match(r'^\s+(\d+): \(Matth?\.? ([IVXL]+)', l)
    if m:
        notas[m.group(1)] = C.romano(m.group(2))
ms = [i for i in range(a, len(L)) if re.match(r'^\s{5,}(\d{3})\.(\s|$)', L[i])]
por = collections.defaultdict(list)
for k, i in enumerate(ms):
    t = '\n'.join(l for l in L[i:ms[k + 1] if k + 1 < len(ms) else len(L)] if l.strip() and not l.startswith(('___', '-----', '[col')) and not re.match(r'^\s+\d+: ', l))
    cs = [notas[n] for n in re.findall(r'\[(\d+)\]', t) if n in notas]
    cs += [C.romano(x) for x in re.findall(r'\(Matth[a-z]*\.? ([IVXL]+)\)', t)]
    if cs and cs[0] <= 28:
        por[cs[0]].append((t.strip(), L[i].split()[0].strip('.')))
for c, ls in por.items():
    por[c] = [(t, f'n. {n}') for t, n in ls[:12]]
    for t, n in ls[12:]:
        C.pista(c, 'lat', f'Isidoro, Allegoriae, n. {n}')
T.gravar('isidoro-allegoriae', 'Santo Isidoro de Sevilha (c. 560–636)', 'Allegoriae quaedam Scripturae sacrae (Novo Testamento)', por, 'PL 83', url,
         'Só os itens cuja nota remete a Mateus.', passagens=True)
T.extras()
