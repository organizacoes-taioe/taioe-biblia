"""Orientais de Lucas no Digital Syriac Corpus (cache/2samuel/orientais/sc): as memrás de Tiago de Sarug sobre perícopes de Lucas e os hinos da Natividade de Santo Efrém
(inteiras) e os parágrafos das Demonstrações de Afraates que repetem frases de Lucas da Peshitta (texto 120 do corpus).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-ori-siriaco.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
G = importlib.import_module('lc-gregos-comum')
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


# Peshitta de Lucas: 4-gramas por capítulo
idx = {}
pes = corpo(120)
caps = re.split(r'<div[^>]*type="chapter"[^>]*n="(\d+)"[^>]*>|<div[^>]*n="(\d+)"[^>]*type="chapter"[^>]*>', pes)
for k in range(1, len(caps), 3):
    c = int(caps[k] or caps[k + 1])
    w = cons(limpa(caps[k + 2]))
    for i in range(len(w) - 3):
        idx.setdefault(tuple(w[i:i + 4]), set()).add(c)
assert len({c for s in idx.values() for c in s}) == 24, 'Peshitta sem 24 capítulos'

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
    C.gravar(c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens com o texto de Lc {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', f'Lc {c}', 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos inteiros que repetem frases do capítulo', 'syr'),
             '\n\n'.join(f'**[Demonstração {d}, § {s}]**\n\n{p}' for n, d, s, p in esc),
             'Escolha por script (frases iguais à Peshitta de Lucas): pode ser o paralelo de Mateus ou de Marcos, e o parágrafo pode só citar. Conferir.')
    for n, d, s, p in l[8:]:
        C.pista(c, 'ori-siriaco', f'Afraates, Demonstração {d}, § {s} (cita o capítulo; passou do teto).')

# Tiago de Sarug: memrás sobre perícopes
MEMRAS = {351: (15, 'sobre o filho pródigo (Lc 15,11-32)'), 352: (18, 'sobre o fariseu e o publicano (Lc 18,9-14)'),
          354: (19, 'sobre Zaqueu (Lc 19,1-10)'), 355: (16, 'sobre o rico e Lázaro (Lc 16,19-31)')}
por = {}
for n, (c, tit) in MEMRAS.items():
    por.setdefault(c, []).append((n, tit, linhas(n)))
for c, l in sorted(por.items()):
    C.gravar(c, 'tiago-de-sarug-memre', 'São Tiago de Sarug, memrás sobre a perícope',
             G.campos('São Tiago (Jacó) de Sarug (c. 451–521)', '; '.join(t for _, t, _ in l), f'Lc {c}', 'Ed. P. Bedjan, pelo Digital Syriac Corpus: conferir páginas',
                      ', '.join(f'https://syriaccorpus.org/{n}' for n, _, _ in l), 'as memrás inteiras', 'syr'),
             '\n\n'.join(f'## Memrá {t}\n\n{x}' for _, t, x in l),
             'Atribuição ao capítulo pelo título da memrá (perícope própria de Lucas).')
hinos = [f'## Hino da Natividade {n - 548}\n\n{linhas(n)}' for n in range(549, 577)]
C.gravar(2, 'efrem-hinos-da-natividade', 'Santo Efrém, Hinos sobre a Natividade (siríaco)',
         G.campos('Santo Efrém, o Sírio (c. 306–373)', 'Hinos sobre a Natividade 1–28', 'Lc 1–2', 'texto do Digital Syriac Corpus (ed. Beck: conferir)', 'https://syriaccorpus.org/549 a /576', 'os 28 hinos', 'syr'),
         '\n\n'.join(hinos), 'Hinos sobre o Natal inteiro (Lc 1–2 e Mt 1–2), não por versículo.')
for c, n, q in ((2, '30', 'o nascimento do Senhor'), (23, '64', 'o bom ladrão')):
    C.pista(c, 'ori-siriaco', f'Narsai, memrá sobre {q}: Digital Syriac Corpus, texto {n}. só pista (fora da comunhão com Roma; não vai ao site).')
C.pista(23, 'ori-siriaco', 'Anônimo siríaco, memrá sobre o ladrão salvo: Digital Syriac Corpus, texto 214; não cortada (autor desconhecido).')
C.pista(1, 'ori-siriaco', 'Tiago de Sarug sobre a Anunciação e a Visitação: não há no Digital Syriac Corpus. Narek e Romano: sem texto no cache.')
C.pista(1, 'ori-siriaco', 'Cirilo de Alexandria, homilias sobre Lucas em siríaco: não estão no corpus; só a versão inglesa de Payne Smith (apoio).')
C.gravar_extras('ori-siriaco')
C.finalizar()
G.registrar('lc-ori-siriaco.py', 'Afraates (passagens), Tiago de Sarug (4 memrás) e Efrém (hinos da Natividade)', list(achados) + list(por) + [2], len(achados) + len(por) + 1, 'Afraates por 4-gramas da Peshitta, não conferido um a um')
print({c: len(l) for c, l in sorted(achados.items())}, {c: sum(len(x[2]) for x in l) for c, l in por.items()}, len('\n'.join(hinos)))
