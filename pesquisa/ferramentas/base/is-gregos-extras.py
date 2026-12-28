"""Extras: Cirilo de Jerusalém (Catequeses 12–13, seções inteiras), Hipólito e Metódio (GCS), Ireneu latino (Harvey), Afraates (Parisot, latim).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-gregos-extras.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')
CA = os.path.join(C.RAIZ, 'cache')
feitos = collections.defaultdict(list)


def grava(cap, arq, titulo, autor, obra, ed, font, cobre, lingua, corpo, nota):
    C.gravar(cap, arq, titulo, G.campos(autor, obra, f'Is {cap}', ed, font, cobre, lingua), corpo, nota)
    feitos[arq].append(cap)


# 1. Catequeses 12 e 13: seções numeradas em que Isaías domina
t = '\n'.join(G.do_cache(next(os.path.relpath(os.path.join(CA, d, f), CA) for d in sorted(os.listdir(CA)) if os.path.isdir(os.path.join(CA, d))
                               for f in os.listdir(os.path.join(CA, d)) if f == 'cirj-Catecheses-ad-illuminandos.pdf.txt')))
marcas = [m for m in re.finditer(r'(?<![\d.])(\d{1,2})\.(\d{1,2}|τ)(?=\s)', t)]
por = collections.defaultdict(list)
for n, m in enumerate(marcas):
    if m.group(1) in ('12', '13') and m.group(2) != 'τ':
        s = t[m.start():marcas[n + 1].start() if n + 1 < len(marcas) else len(t)].strip()
        p = C.pontuar(s)
        for c, v in p.items():
            if v >= 4 and v >= 0.6 * max(p.values()):
                por[c].append(s)
for c, l in por.items():
    grava(c, 'cirilo-jer-catequeses-12-13', 'São Cirilo de Jerusalém, Catequeses 12–13', 'São Cirilo de Jerusalém (c. 313–386)', 'Catecheses ad illuminandos 12–13',
          'PG 33', G.fonte('Cyrillus Hierosolymitanus_PG 33', 'Catecheses ad illuminandos.pdf'), 'só as seções que citam o capítulo, inteiras', 'grc', '\n\n'.join(l),
          'Seções reconhecidas pela citação da LXX; a Catequese 12 trata de Is 7,14 e a 13 de Is 53.')

# 2. Hipólito e Metódio: janelas em volta das citações
for arq, rel, aut, obra, font in (
        ('hipolito-passagens-gcs', 'cantico/hippolytuswerke01hipp.txt', 'Santo Hipólito (†235)', 'Werke I (GCS 1, 1897)', 'https://archive.org/details/hippolytuswerke01hipp'),
        ('metodio-passagens-gcs', 'cantico/methodiusherausg00meth.txt', 'São Metódio de Olimpo (†c. 311)', 'Werke (GCS 27, 1917)', 'https://archive.org/details/methodiusherausg00meth')):
    t = ' '.join(l.strip() for l in C.ler(os.path.join(CA, rel)).split('\n') if len(re.findall('[α-ωἀ-ῼ]', l)) > len(l.strip()) * 0.5)
    t = re.sub(r'-\s+', '', t)
    P = G.palavras(t)
    hs = G.achados(P)
    grupos = []
    for i, k, p in hs:
        c = k // 1000
        if grupos and grupos[-1][0] == c and i - grupos[-1][2] <= 60:
            grupos[-1][2] = i
            grupos[-1][3] += 1
        else:
            grupos.append([c, i, i, 1])
    por = collections.defaultdict(list)
    for c, a, b, n in grupos:
        if n >= 3:
            seg = t[max(0, P[a][1] - 500):P[min(b + 5, len(P) - 1)][1] + 500]
            p = C.pontuar(seg)
            if p and p.get(c, 0) >= max(p.values()):
                por[c].append('[…] ' + seg + ' […]')
    for c, l in por.items():
        grava(c, arq, f'{aut}: passagens sobre Is {c}', aut, obra, 'GCS (OCR)', font, 'só trechos que citam o capítulo', 'grc', '\n\n'.join(l[:8]),
              'OCR do GCS (só as linhas gregas; aparato pode entrar no meio). Conferir na imagem; a autoria dos fragmentos, também.')

# 3. Ireneu, Contra as heresias, latim (Harvey): janelas em volta dos lemas de 7,14; 9,6; 11; 53; 61; 65
LEMAS = {7: r'ecce virgo|virgo in utero|concipiet in utero|Emmanuel', 9: r'puer (natus|nascetur)|admirabilis consiliarius|Deus fortis',
         11: r'virga de radice|radice Jesse|requiescet super eum', 53: r'tanquam ovis|sicut ovis|livore ejus|generationem ejus quis|infirmitates nostras',
         61: r'Spiritus Domini super me', 65: r'coelum novum|caelum novum|plantabunt vineas'}
por = collections.defaultdict(list)
for vol, ident in (('I', 'sanctiirenaeiep00harvgoog'), ('II', 'sanctiirenaeiep01harvgoog')):
    L = [l.rstrip() for l in C.ler(os.path.join(CA, 'sabedoria', ident + '_djvu.txt')).split('\n') if l.strip()]
    ult = {}
    for i, l in enumerate(L):
        for c, rx in LEMAS.items():
            if re.search(rx, l, re.I) and i - ult.get(c, -99) > 25:
                seg = '\n'.join(L[max(0, i - 10):i + 15])
                if re.search(r'Isai|Esai|propheta', seg):
                    ult[c] = i
                    por[c].append(f'[Harvey, vol. {vol}; OCR linha {i}]\n{seg}')
for c, l in por.items():
    grava(c, 'ireneu-adv-haereses-latim', f'Santo Ireneu, Adversus haereses (latim): Is {c}', 'Santo Ireneu de Lião (c. 130–c. 202)', 'Adversus haereses (versão latina antiga)',
          'W. W. Harvey, Cambridge 1857 (OCR)', 'https://archive.org/details/sanctiirenaeiep00harvgoog e https://archive.org/details/sanctiirenaeiep01harvgoog',
          'só janelas em volta do lema (até 8)', 'la', '\n\n'.join(l[:8]), 'OCR com aparato e notas misturados; janelas achadas por palavra do lema, APROXIMADAS: conferir livro e capítulo na imagem.')

# 4. Afraates: trechos da coluna latina com referência marginal «Is. xx»
L = C.ler(os.path.join(CA, 'cantico', 'parisot_djvu.txt')).split('\n')


def latino(l):
    s = re.sub(r'\s', '', l)
    w = l.split()
    return bool(s) and sum(c.isascii() and c.isalpha() for c in s) / len(s) >= 0.8 and sum(map(len, w)) / len(w) >= 2.6


por = collections.defaultdict(list)
ult = {}
for i, l in enumerate(L):
    for m in (re.finditer(r'\bIs\.\s+([IVXLivxl]+)\b', l) if i >= 4414 else ()):  # antes, o prefácio
        try:
            c = C.romano(m.group(1))
        except KeyError:
            continue
        if 1 <= c <= 66 and i - ult.get(c, -99) > 30:
            ult[c] = i
            seg = '\n'.join(x.strip() for x in L[max(0, i - 40):i + 30] if latino(x))
            if len(seg) > 200:
                por[c].append(f'[Parisot; referência «{m.group(0)}», OCR linha {i}]\n{seg}')
for c, l in por.items():
    grava(c, 'afraates-demonstrationes', f'Afraates, Demonstrações: Is {c}', 'Afraates, o Sábio Persa (séc. IV)', 'Demonstrationes (tradução latina de J. Parisot)',
          'Patrologia Syriaca I (1894), OCR', 'https://archive.org/details/patrologiasyriac01graf', 'só janelas em volta da referência impressa (até 8)', 'la (do siríaco)',
          '\n\n'.join(l[:8]), 'Coluna latina do OCR, achada pela referência marginal ou de rodapé ao capítulo; APROXIMADO (pode pegar o trecho vizinho): conferir na imagem e no siríaco.')

C.pista(1, 'ori-extras', 'Orígenes, fragmentos sobre Isaías (PG 13, antes das homilias: excertos latinos dos livros 1 e 28 e outros, na Apologia de Pânfilo): o OCR do archive.org (patrologiae_cursus_completus_gr_vol_013) leu o latim em letras gregas, ilegível; cortar pela imagem.')
C.pista(1, 'ori-extras', 'Basílio de Selêucia (PG 85): nenhuma homilia sobre Isaías achada pelos títulos no OCR do volume.')
C.pista(30, 'ori-extras', 'Orígenes, fragmento do livro 28 sobre Isaías (visão dos quadrúpedes no deserto, Is 30,6): PG 13, ver a pista do cap. 1.')
C.gravar_extras('ori-extras')
C.finalizar()
for k, v in feitos.items():
    print(k, sorted(v))
G.registrar('is-gregos-extras.py', 'Catequeses 12–13, Hipólito, Metódio, Ireneu latino, Afraates', [c for v in feitos.values() for c in v], sum(map(len, feitos.values())), '')
