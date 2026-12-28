"""Orientais de Ezequiel no Digital Syriac Corpus (cache/2samuel/orientais/sc): os parágrafos das Demonstrações de Afraates que citam
Ezequiel pelo nome; capítulo dado pela leitura do siríaco, não medido. Pistas dos demais orientais.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-ori-siriaco.py"""
import importlib, os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
G = importlib.import_module('ez-gregos-comum')
SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
# capítulo -> [(demonstração, §, versículos)]
AF = {3: [(14, 45, '3,24-27')], 4: [(12, 3, '4,12-15')], 8: [(16, 3, '8 (e 23)'), (16, 5, '8,12')], 9: [(14, 6, '9,4'), (14, 5, '9')], 12: [(2, 10, '12,22-28')],
      13: [(1, 6, '13,10-15 (e 22,30)')], 14: [(23, 5, '14,13-21')], 15: [(11, 1, '15 e 16,48-49'), (19, 5, '15 (e 19,10-14)')], 16: [(11, 1, '16,48-49'), (20, 17, '16,49'), (21, 3, '16,55'), (21, 4, '16,49.55'), (21, 5, '16,55')],
      17: [(23, 64, '17 (o juramento de Sedecias)'), (23, 65, '17,16-19')], 18: [(7, 10, '18 e 33'), (14, 3, '18,5-9')], 20: [(15, 7, '20,11.25'), (15, 8, '20,11.25')],
      22: [(1, 6, '22,30')], 23: [(22, 16, '23,45'), (16, 3, '23')], 24: [(18, 7, '24,16')], 28: [(5, 7, '28,2-19')], 33: [(7, 2, '33,11'), (8, 17, '33,11'), (7, 10, '33,7-9 e 18')],
      37: [(8, 12, '37,1-10'), (8, 13, '37')]}
pos = lambda t: re.sub(r'<note\b.*?</note>|<!--.*?-->', ' ', t[t.find('<body'):], flags=re.S)


def secao(n, s):
    b = pos(C.ler(os.path.join(SC, f'{n}.xml')))
    for m in re.finditer(r'<div[^>]*\bn="%d"[^>]*>(.*?)</div>' % s, b, re.S):
        x = re.sub(r'<head.*?</head>', ' ', m.group(1), flags=re.S)
        return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())
    raise SystemExit(f'sem § {s} em {n}')


for c, l in sorted(AF.items()):
    blocos = [f'**[Demonstração {d}, § {s}: Ez {v}]**\n\n{secao(d, s)}' for d, s, v in l[:8]]
    C.gravar(c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens sobre Ez {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', G.passagem(c), 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos inteiros que citam o profeta sobre o capítulo', 'syr'),
             '\n\n'.join(blocos), 'Versículos identificados pela leitura do siríaco (Afraates cita a Peshitta, às vezes de memória); não medidos.')
C.pista(1, 'ori-siriaco', 'São Tiago de Sarug, memrá sobre o carro de Ezequiel (ed. Bedjan, Homiliae selectae, vol. IV; dado de memória: conferir): não está no Digital Syriac Corpus do cache; não cortada.')
C.pista(1, 'ori-siriaco', 'São Gregório de Narek, Livro das Lamentações: não há texto no cache; não varrido.')
for c in (1, 37):
    C.pista(c, 'ori-siriaco', 'Santo Efrém, Hinos de Nísibis 37, 43, 58 e 65 (Digital Syriac Corpus 291, 297, 312, 319) nomeiam Ezequiel (ressurreição dos ossos, a conferir): não cortados.')
for c in C.CAPS:
    C.pista(c, 'ori-siriaco', 'Só pista (fora da comunhão com Roma; não vai ao site): Dionísio bar Salibi, comentário literal a Ezequiel (Digital Syriac Corpus 244); Isho`dad de Merv (CSCO, ed. Van den Eynde); Teodoro bar Koni; Narsai (textos 28, 55 e 58). Não cortados.')
C.gravar_extras('ori-siriaco')
C.finalizar()
G.registrar('ez-ori-siriaco.py', 'Afraates (Digital Syriac Corpus) e pistas orientais', list(AF), len(AF))
print(len(AF))
