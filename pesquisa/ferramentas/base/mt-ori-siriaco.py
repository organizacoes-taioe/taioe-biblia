"""Orientais de Mateus no Digital Syriac Corpus (cache/2samuel/orientais/sc): as memrás de Tiago de Sarug sobre perícopes de Mateus
(inteiras) e os parágrafos das Demonstrações de Afraates que repetem frases de Mateus da Peshitta (texto 100 do corpus).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-ori-siriaco.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
G = importlib.import_module('mt-gregos-comum')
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


# Peshitta de Mateus: 4-gramas por capítulo
idx = {}
pes = corpo(100)
caps = re.split(r'<div[^>]*type="chapter"[^>]*n="(\d+)"[^>]*>|<div[^>]*n="(\d+)"[^>]*type="chapter"[^>]*>', pes)
for k in range(1, len(caps), 3):
    c = int(caps[k] or caps[k + 1])
    w = cons(limpa(caps[k + 2]))
    for i in range(len(w) - 3):
        idx.setdefault(tuple(w[i:i + 4]), set()).add(c)
assert len({c for s in idx.values() for c in s}) == 28, 'Peshitta sem 28 capítulos'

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
    C.gravar(c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens com o texto de Mt {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', f'Mt {c}', 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos inteiros que repetem frases do capítulo', 'syr'),
             '\n\n'.join(f'**[Demonstração {d}, § {s}]**\n\n{p}' for n, d, s, p in esc),
             'Escolha por script (frases iguais à Peshitta de Mateus): pode ser o paralelo de Lucas ou de Marcos, e o parágrafo pode só citar. Conferir.')
    for n, d, s, p in l[8:]:
        C.pista(c, 'ori-siriaco', f'Afraates, Demonstração {d}, § {s} (cita o capítulo; passou do teto).')

# Tiago de Sarug: memrás sobre perícopes
MEMRAS = {345: (2, 'sobre a estrela que os magos viram (Mt 2)'), 347: (3, 'sobre o batismo do Salvador no Jordão (Mt 3,13-17)'),
          349: (6, 'sobre a oração que o Senhor ensinou (o Pai-Nosso, Mt 6,9-13)'), 356: (15, 'sobre a cananeia (Mt 15,21-28)'),
          358: (16, 'sobre a pergunta do Senhor e a revelação feita a Simão (Mt 16,13-19)'), 359: (16, 'sobre «Vai-te para trás de mim, Satanás» (Mt 16,21-23)'),
          350: (19, 'sobre o jovem que perguntou o que fazer (Mt 19,16-30)'), 353: (20, 'sobre os operários da vinha (Mt 20,1-16)'),
          357: (21, 'sobre o Domingo de Hosanas (Mt 21,1-17)'), 360: (26, 'sobre a negação de Pedro (Mt 26,69-75)')}
por = {}
for n, (c, tit) in MEMRAS.items():
    por.setdefault(c, []).append((n, tit, linhas(n)))
for c, l in sorted(por.items()):
    C.gravar(c, 'tiago-de-sarug-memre', 'São Tiago de Sarug, memrás sobre a perícope',
             G.campos('São Tiago (Jacó) de Sarug (c. 451–521)', '; '.join(t for _, t, _ in l), f'Mt {c}', 'Ed. P. Bedjan, pelo Digital Syriac Corpus: conferir páginas',
                      ', '.join(f'https://syriaccorpus.org/{n}' for n, _, _ in l), 'as memrás inteiras', 'syr'),
             '\n\n'.join(f'## Memrá {t}\n\n{x}' for _, t, x in l),
             'Atribuição ao capítulo pelo título da memrá (a perícope pode ter paralelo em Marcos ou Lucas).')
for c, n, q in ((4, '47 e 48', 'tentação'), (13, '80', 'trigo e joio'), (15, '59', 'cananeia'), (20, '74', 'operários da vinha'), (25, '53', 'dez virgens')):
    C.pista(c, 'ori-siriaco', f'Narsai, memrá(s) sobre {q}: Digital Syriac Corpus, texto(s) {n}. só pista (fora da comunhão com Roma; não vai ao site).')
for c in range(1, 29):
    C.pista(c, 'ori-siriaco', 'São Gregório de Narek: não há texto no cache; não varrido.')
C.gravar_extras('ori-siriaco')
C.finalizar()
G.registrar('mt-ori-siriaco.py', 'Afraates (passagens) e Tiago de Sarug (memrás)', list(achados) + list(por), len(achados) + len(por), 'Afraates por 4-gramas da Peshitta, não conferido um a um')
print({c: len(l) for c, l in sorted(achados.items())}, {c: sum(len(x[2]) for x in l) for c, l in por.items()})
