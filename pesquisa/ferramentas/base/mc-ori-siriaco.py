"""Orientais de Marcos: parágrafos das Demonstrações de Afraates com frases da Peshitta de Marcos ausentes em Mateus e Lucas.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-ori-siriaco.py
"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C
G = importlib.import_module('mc-gregos-comum')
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


# Peshitta: 4-gramas por capítulo de Marcos (texto 119), descontados Mateus (100) e Lucas (120)
def peshitta(n):
    idx = {}
    caps = re.split(r'<div[^>]*type="chapter"[^>]*n="(\d+)"[^>]*>|<div[^>]*n="(\d+)"[^>]*type="chapter"[^>]*>', corpo(n))
    for k in range(1, len(caps), 3):
        c = int(caps[k] or caps[k + 1])
        w = cons(limpa(caps[k + 2]))
        for i in range(len(w) - 3):
            idx.setdefault(tuple(w[i:i + 4]), set()).add(c)
    return idx


idx, mt_, lc_ = peshitta(119), peshitta(100), peshitta(120)
assert len({c for s in idx.values() for c in s}) == 16, 'Peshitta sem 16 capítulos'
proprio = {g: v for g, v in idx.items() if g not in mt_ and g not in lc_}
achados = {}
for d in range(1, 24):
    b = corpo(d)
    ms = list(re.finditer(r'<div[^>]*\bn="(\d+)"[^>]*>', b))
    for i, m in enumerate(ms):
        p = limpa(b[m.end():ms[i + 1].start() if i + 1 < len(ms) else len(b)])
        w = cons(p)
        pt = {}
        for g in {tuple(w[j:j + 4]) for j in range(len(w) - 3)}:
            cs = proprio.get(g, ())
            if len(cs) <= 2:
                for c in cs:
                    pt[c] = pt.get(c, 0) + 1
        for c, n in pt.items():
            if n >= 2:
                achados.setdefault(c, []).append((n, d, int(m.group(1)), p))
for c, l in sorted(achados.items()):
    l.sort(key=lambda x: (-x[0], x[1], x[2]))
    C.gravar(c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens com o texto próprio de Mc {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', f'Mc {c}', 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos com frases da Peshitta de Marcos que não estão em Mateus nem em Lucas', 'syr'),
             '\n\n'.join(f'**[Demonstração {d}, § {s}]**\n\n{p}' for n, d, s, p in sorted(l[:8], key=lambda x: (x[1], x[2]))),
             'Escolha por script; o parágrafo pode só citar. Conferir.')

for c in range(1, 17):
    C.pista(c, 'ori-siriaco', 'Tiago de Sarug: o Digital Syriac Corpus não tem memrá com perícope própria de Marcos; as das perícopes paralelas estão na base de Mateus. Narek: sem texto no cache.')
C.gravar_extras('ori-siriaco')
C.finalizar()
G.registrar('mc-ori-siriaco.py', 'Afraates (passagens próprias de Marcos)', list(achados), len(achados), 'não conferido um a um')
print({c: len(l) for c, l in sorted(achados.items())})
