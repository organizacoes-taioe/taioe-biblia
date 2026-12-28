"""Orientais de João no Digital Syriac Corpus: os parágrafos das Demonstrações de Afraates que repetem frases de João da Peshitta (texto 121).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-ori-siriaco.py
"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
G = importlib.import_module('joao-gregos-comum')
SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')


def corpo(n):
    t = C.ler(os.path.join(SC, f'{n}.xml'))
    return re.sub(r'<note\b.*?</note>|<!--.*?-->|<head\b.*?</head>', ' ', t[t.find('<body'):], flags=re.S)


def limpa(x):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())


def linhas(n):
    t = re.sub(r'</(l|p|ab|head|lg)>', '\n', corpo(n))
    return '\n'.join(' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', l)).split()) for l in t.split('\n') if limpa(l))


def cons(s):
    return re.findall('[ܐ-ܬ]+', re.sub('[\u0730-\u074a\u0300-\u036f]', '', s))


# Peshitta de João: 4-gramas por capítulo
idx = {}
pes = corpo(121)
caps = re.split(r'<div[^>]*type="chapter"[^>]*n="(\d+)"[^>]*>|<div[^>]*n="(\d+)"[^>]*type="chapter"[^>]*>', pes)
for k in range(1, len(caps), 3):
    c = int(caps[k] or caps[k + 1])
    w = cons(limpa(caps[k + 2]))
    for i in range(len(w) - 3):
        idx.setdefault(tuple(w[i:i + 4]), set()).add(c)
assert len({c for s in idx.values() for c in s}) == 21, 'Peshitta sem 21 capítulos'

# Afraates
achados = {}
for d in range(1, 24):
    b = corpo(d)
    ms = list(re.finditer(r'<div[^>]*\bn="(\d+)"[^>]*>', b))
    for i, m in enumerate(ms):
        p = limpa(b[m.end():ms[i + 1].start() if i + 1 < len(ms) else len(b)])
        w = cons(p)
        pt = {}
        for g in {tuple(w[j:j + 4]) for j in range(len(w) - 3)}:
            cs = idx.get(g, ())
            if len(cs) <= 2:
                for c in cs:
                    pt[c] = pt.get(c, 0) + 1
        for c, n in pt.items():
            if n >= 3:
                achados.setdefault(c, []).append((n, d, int(m.group(1)), p))
for c, l in sorted(achados.items()):
    l.sort(key=lambda x: (-x[0], x[1], x[2]))
    esc = sorted(l[:8], key=lambda x: (x[1], x[2]))
    C.gravar(c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens com o texto de Jo {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', f'Jo {c}', 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos inteiros que repetem frases do capítulo', 'syr'),
             '\n\n'.join(f'**[Demonstração {d}, § {s}]**\n\n{p}' for n, d, s, p in esc),
             'Escolha por script (frases iguais à Peshitta de João): pode ser o paralelo de um sinótico, e o parágrafo pode só citar. Conferir.')
    for n, d, s, p in l[8:]:
        C.pista(c, 'ori-siriaco', f'Afraates, Demonstração {d}, § {s} (cita o capítulo; passou do teto).')

for c, n, q in ((1, '33 e 109', 'João Batista e Jo 1,14'), (11, '54', 'a ressurreição de Lázaro')):
    C.pista(c, 'ori-siriaco', f'Narsai, memrá(s) sobre {q}: Digital Syriac Corpus, texto(s) {n}. só pista (fora da comunhão com Roma; não vai ao site).')
C.pista(1, 'ori-siriaco', 'Tiago de Sarug: o Digital Syriac Corpus não tem memrá sobre perícope de João (conferidos os títulos). São Gregório de Narek e São Romano, o Melodista: sem texto no cache; não varridos.')
C.gravar_extras('ori-siriaco')
C.finalizar()
G.registrar('joao-ori-siriaco.py', 'Afraates (passagens)', list(achados), len(achados), 'por 4-gramas da Peshitta, não conferido um a um')
print({c: len(l) for c, l in sorted(achados.items())})
