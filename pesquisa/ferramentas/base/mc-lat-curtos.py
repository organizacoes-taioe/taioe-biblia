"""Beda, pseudo-Jerônimo, Expositio quatuor evangeliorum, Bruno de Segni, Comestor (Corpus Corporum do cache) e Glosa ordinaria (PL 114, OCR), por capítulo
de Marcos. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-lat-curtos.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mc-lat-comum')
C = T.C
CORTE = 'Cortado pelo texto do Corpus Corporum; [col. N] = coluna da PL.'


def caput(idno, slug, autor, obra, pl, nota):
    L, url = T.cc(idno)
    ms = [(i, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))) for i, l in enumerate(L) for m in [re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\b', l)] if m]
    print(slug, [c for _, c in ms])
    T.gravar(slug, autor, obra, T.fatiar(L, ms), pl, url, nota, [f'sem corte: caps {f}' for f in [sorted(set(C.CAPS) - {c for _, c in ms})] if f])


caput(8471, 'beda-in-marci-evangelium-expositio', 'São Beda (c. 672–735)', 'In Marci Evangelium expositio, libri IV', 'PL 92', CORTE + ' Cortado pelos títulos CAPUT.')
caput(7257, 'pseudo-jeronimo-commentarius-in-marcum', 'Pseudo-Jerônimo (irlandês, séc. VII)', 'Commentarius in Evangelium secundum Marcum', 'PL 30',
      CORTE + ' Cortado pelos títulos CAPUT. Autoria de Jerônimo rejeitada.')

# Expositio quatuor evangeliorum (pseudo-Jerônimo): só a parte de Marcos
L, url = T.cc(7259)
a = next(i for i, l in enumerate(L) if 'IN EVANGELIUM SECUNDUM MARCUM' in l)
b = next(i for i in range(a + 1, len(L)) if re.match(r'^\s+IN EVANGELIUM', L[i]) or 'SECUNDUM LUCAM' in L[i])
r = T.segmentar(L, a, b, 5, C.CAPS)
ks = sorted(r, key=r.get)
T.gravar('pseudo-jeronimo-expositio-evangeliorum', 'Pseudo-Jerônimo (séc. VII–VIII)', 'Expositio quatuor Evangeliorum: in Marcum',
         T.fatiar(L, [(r[c], c) for c in ks], fim=b, cobre='o trecho do capítulo (fronteiras por citações)'), 'PL 30', url,
         CORTE + ' Glosas brevíssimas, sem divisão por capítulo: fronteiras por citações, aproximadas.', passagens=True)

# Bruno de Segni
L, url = T.cc(10810)
a = next(i for i, l in enumerate(L) if 'INCIPIT SECUNDUM MARCUM' in l)
r = T.segmentar(L, a, len(L), 3, C.CAPS)
ks = sorted(r, key=r.get)
T.gravar('bruno-de-segni-commentaria-in-marcum', 'São Bruno de Segni (c. 1045–1123)', 'Commentaria in Marcum', T.fatiar(L, [(r[c], c) for c in ks], cobre='o trecho do capítulo (fronteiras por citações)'),
         'PL 165', url, CORTE + ' Comentário muito curto (sobretudo o que Marcos tem de próprio): fronteiras por citações, aproximadas.', passagens=True)

# Comestor, Historia evangelica: capítulos cujo texto citado é mais de Marcos que de Mateus, Lucas ou João
OUTROS = [importlib.import_module(m) for m in ('_mateus_comum', '_lucas_comum', '_joao_comum')]
L, url = T.cc(11575)
a = next(i for i, l in enumerate(L) if l.strip() == 'HISTORIA EVANGELICA.')
ms = [i for i in range(a, len(L)) if re.match(r'^\s+CAP\. [IVXL]+\.', L[i])]
achou = collections.defaultdict(list)
for k, i in enumerate(ms):
    j = ms[k + 1] if k + 1 < len(ms) else min(len(L), i + 200)
    t = C.cortar(L, i, j)
    if re.search(r'^\s+HISTORIA ACT', t, re.M):
        break
    p = sum(C.cap_vg(t, n=4, palavras=None).values())
    if p >= 3 and p > max(sum(O.cap_vg(t, n=4, palavras=None).values()) for O in OUTROS):
        c = C.cap_vg(t, palavras=None)
        achou[max(c, key=c.get)].append((p, i, t, L[i].strip()))
por = {c: [(t, tit) for q, i, t, tit in sorted(sorted(ls, reverse=True)[:12], key=lambda x: x[1])] for c, ls in achou.items()}
T.gravar('comestor-historia-evangelica', 'Pedro Comestor († c. 1178)', 'Historia scholastica, Historia evangelica', por, 'PL 198', url,
         'Harmonia dos quatro Evangelhos: entraram os capítulos cujo texto citado é sobretudo de Marcos.', passagens=True)

# Glosa ordinaria, PL 114
N = 'pl114_djvu.txt'
r = T.segmentar(T.linhas(N), 14536, 19983, 20, C.CAPS, titulo=T.CAP_RE, bonus=30)
print('glosa', {c: r[c] + 1 for c in sorted(r)})
T.gravar('glosa-ordinaria-marcum', 'Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão)', 'Glossa ordinaria, Evangelium secundum Marcum',
         T.trechos(N, r, 19983, folga=(20, 20), A=14536, cobre='o capítulo (fronteiras aproximadas, com folga)', nota_linha='; fronteiras aproximadas'),
         'PL 114', 'https://archive.org/details/patrologiaecursu0114mign', 'OCR sem correção, duas colunas. Corte pelos títulos CAPUT e trigramas.',
         [f'sem corte: caps {f}' for f in [sorted(set(C.CAPS) - set(r))] if f])
for c in C.CAPS:
    C.pista(c, 'lat', 'São Jerônimo, Tractatus in Marci evangelium (dez homilias, CCSL 78, edição moderna): não está no cache do Corpus Corporum (fora do ar) nem na PL.')
T.extras()
