"""Orientais dos Doze no Digital Syriac Corpus (cache/2samuel/orientais/sc): os parágrafos das Demonstrações de Afraates que citam um
profeta menor pelo nome; capítulo dado pela leitura do siríaco, não medido. Pistas dos demais orientais.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-ori-siriaco.py"""
import importlib, os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
C = G.C
SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
AF = {('oseias', 1): [(3, 6, '1,4')], ('oseias', 6): [(19, 3, '6,4-5')], ('oseias', 10): [(1, 11, '10,12')], ('oseias', 12): [(16, 3, '12,1 (ou 5,6)')],
      ('oseias', 14): [(14, 2, '14,2-3')], ('amos', 7): [(10, 1, '7,14-15'), (10, 5, '7,14-15'), (14, 45, '7,12-16')],
      ('jonas', 2): [(4, 8, '2'), (4, 12, '2'), (12, 7, '2,1'), (23, 54, '2')], ('jonas', 3): [(3, 7, '3'), (7, 9, '3')], ('jonas', 4): [(14, 5, '4,10-11'), (14, 36, '2 e 4')],
      ('miqueias', 2): [(19, 3, '2,3.10 e 3,7')], ('ageu', 1): [(19, 6, '1,8; 2,4')], ('ageu', 2): [(19, 6, '2,4')],
      ('zacarias', 2): [(16, 1, '2,15')], ('zacarias', 4): [(1, 8, '4,7'), (19, 11, '4')], ('zacarias', 12): [(21, 17, '12,12')],
      ('zacarias', 14): [(1, 11, '14,6-7'), (17, 10, '14,6-7'), (19, 4, '14,5')],
      ('malaquias', 1): [(15, 7, '1,10')], ('malaquias', 2): [(13, 10, '2,17'), (19, 5, '2,11 (Afraates nomeia Miqueias)')], ('malaquias', 3): [(3, 14, '3,1'), (20, 11, '3,10')]}
pos = lambda t: re.sub(r'<note\b.*?</note>|<!--.*?-->', ' ', t[t.find('<body'):], flags=re.S)


def secao(n, s):
    b = pos(C.ler(os.path.join(SC, f'{n}.xml')))
    for m in re.finditer(r'<div[^>]*\bn="%d"[^>]*>(.*?)</div>' % s, b, re.S):
        x = re.sub(r'<head.*?</head>', ' ', m.group(1), flags=re.S)
        return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())
    raise SystemExit(f'sem § {s} em {n}')


feitos = []
for (p, c), l in AF.items():
    blocos = [f'**[Demonstração {d}, § {s}: {G.SIGLA[p]} {v}]**\n\n{secao(d, s)}' for d, s, v in l[:8]]
    G.gravar(p, c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens sobre {G.SIGLA[p]} {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', G.passagem(p, c), 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos inteiros que citam o profeta sobre o capítulo', 'syr'),
             '\n\n'.join(blocos), 'Versículos identificados pela leitura do siríaco (Afraates cita a Peshitta, às vezes de memória); não medidos.')
    feitos.append((p, c))
for p in G.ORDEM:
    M = G.LIVROS[p]
    for c in M.CAPS:
        M.pista(c, 'ori-siriaco', 'Só pista (fora da comunhão com Roma; não vai ao site): Dionísio bar Salibi (comentários aos profetas, Digital Syriac Corpus), Isho`dad de Merv (CSCO), Teodoro bar Koni, Narsai. Não cortados.')
M = G.LIVROS['jonas']
M.pista(1, 'ori-siriaco', 'São Tiago de Sarug, memrá sobre Jonas (ed. Bedjan), e o sermão de Santo Efrém sobre Nínive e Jonas (ed. Beck, CSCO): dados de memória, conferir; não há texto no cache.')
M.pista(1, 'ori-siriaco', 'São Gregório de Narek, Livro das Lamentações: não há texto no cache; não varrido.')
G.gravar_extras('ori-siriaco')
G.finalizar()
G.registrar('dz-ori-siriaco.py', 'Afraates (Digital Syriac Corpus) e pistas orientais', feitos, len(feitos))
print(len(feitos))
