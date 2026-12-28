"""Orígenes, homilias sobre Jeremias: as vinte gregas (GCS 6, texto do khazarzar no cache) e as duas que só há no latim de São
Jerônimo (Corpus Corporum 7182, homilias 2 e 3). Cada homilia inteira nos capítulos que trata.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-ori-homilias.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')

t = '\n'.join(G.do_cache('esdras/orig-In-Jeremiam.pdf.txt') + G.do_cache('esdras/orig-In-Jeremiam_.pdf.txt'))
pos = {1: 0}
for n in range(2, 21):
    if n != 12:
        pos[n] = re.search(r'(?<![\d.])%d\.t(?![a-z])' % n, t).start()
pos[12] = t.index('Jeremiam (homiliae', pos[11])
ordem = sorted(pos)
CAPS = {1: [1], 2: [2], 3: [2], 4: [3], 5: [3, 4], 6: [5], 7: [5], 8: [10], 9: [11], 10: [11, 12], 11: [12, 13], 12: [13], 13: [15],
        14: [15], 15: [15, 17], 16: [16, 17], 17: [17], 18: [18, 20], 19: [20], 20: [20]}
por, medida = {}, []
for k, n in enumerate(ordem):
    h = t[pos[n]:pos[ordem[k + 1]] if k + 1 < len(ordem) else len(t)].strip()
    p = C.pontuar(re.sub(r'-\s*\n', '', h))
    medida.append((n, sorted(p, key=lambda c: -p[c])[:3], len(h)))
    for c in CAPS[n]:
        por.setdefault(c, []).append((n, h))
for c, hs in por.items():
    nums = ', '.join(str(n) for n, _ in hs)
    nota = 'Cada homilia inteira (a numeração «n.m» do texto é homilia.seção). Edição moderna (GCS 6, Klostermann/Nautin): citação curta.'
    if any(n == 19 for n, _ in hs):
        nota += ' A homilia 19 está mutilada no começo (o texto abre na seção 10).'
    C.gravar(c, 'origenes-homiliae-in-jeremiam', 'Orígenes, Homiliae in Jeremiam',
             G.campos('Orígenes (c. 185–c. 253)', 'Homiliae in Jeremiam', f'{G.passagem(c)} (homilia {nums})', 'GCS 6 (texto digital de khazarzar); cf. PG 13, 255–544',
                      G.fonte('Origenes_PG 11-17', 'In Jeremiam.pdf') + ' e In Jeremiam_.pdf (mesma pasta)', f'homilia(s) {nums} inteira(s)'),
             '\n\n'.join(f'[Homilia {n}]\n\n{h}' for n, h in hs), nota)

linhas = C.cc_linhas(7182)
tit = [i for i, l in enumerate(linhas) if re.match(r'\s*HOMILIA (PRIMA|SECUNDA|TERTIA|QUARTA)\.', l)]
for cap, a, b, n, v in ((51, tit[1], tit[2], 2, 'Jr 51,6 ss. (LXX 28)'), (50, tit[2], tit[3], 3, 'Jr 50,23 ss. (LXX 27)')):
    h = C.cortar(linhas, a, b)
    C.gravar(cap, 'origenes-homiliae-latinae-in-jeremiam', 'Orígenes, Homiliae in Jeremiam (tradução de São Jerônimo)',
             G.campos('Orígenes (c. 185–c. 253); tradução latina de São Jerônimo', f'Homilia {n} (das XIV latinas; sem original grego)', v,
                      C.edicao_pl(25, h), C.cc_url(7182), 'a homilia inteira', 'la'), h, 'Só existe em latim.')
C.pista(1, 'gregos-origenes', 'Orígenes, XIV homilias latinas de Jerônimo sobre Jeremias (PL 25, 585 ss.; Corpus Corporum 7182): as outras 12 traduzem homilias gregas já no base; úteis para conferir lacunas (ex.: a 19 grega mutilada).')
C.gravar_extras('gregos-origenes')
C.finalizar()
G.registrar('jr-ori-homilias.py', 'Orígenes, homilias (20 gregas + 2 só latinas)', list(por) + [50, 51], len(por) + 2)
for m in medida:
    print(m)
