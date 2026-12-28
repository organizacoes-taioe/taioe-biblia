"""Orientais de Ezequiel no Digital Syriac Corpus (cache/2samuel/orientais/sc): os parágrafos das Demonstrações de Afraates que citam
Ezequiel pelo nome; capítulo dado pela leitura do siríaco, não medido. Pistas dos demais orientais.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-ori-siriaco.py"""
import importlib, os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _daniel_comum as C
G = importlib.import_module('dn-gregos-comum')
SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
# capítulo -> [(demonstração, §, versículos)]
AF = {2: [(1, 8, '2,34-35 (a pedra)')], 4: [(15, 7, '4,24'), (20, 13, '4,24')], 6: [(21, 18, '6 (Daniel, figura de Jesus)')], 7: [], 8: [],
      9: [(19, 1, '9,2 ss.'), (19, 8, '9 (a oração e os setenta anos)'), (19, 9, '9,20-23'), (19, 10, '9 (a oração)'), (19, 11, '9,24-27'), (21, 4, '9,24-27'), (23, 46, '9,24')]}
pos = lambda t: re.sub(r'<note\b.*?</note>|<!--.*?-->', ' ', t[t.find('<body'):], flags=re.S)


def secao(n, s):
    b = pos(C.ler(os.path.join(SC, f'{n}.xml')))
    for m in re.finditer(r'<div[^>]*\bn="%d"[^>]*>(.*?)</div>' % s, b, re.S):
        x = re.sub(r'<head.*?</head>', ' ', m.group(1), flags=re.S)
        return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())
    raise SystemExit(f'sem § {s} em {n}')


dem5 = []
b = pos(C.ler(os.path.join(SC, '5.xml')))
for m in re.finditer(r'<div[^>]*\bn="(\d+)"[^>]*>', b):
    dem5.append((5, int(m.group(1)), '2; 7–8'))
feitos = []
for c, l in sorted(AF.items()):
    if c in (7, 8):
        l, nota = dem5, 'A Demonstração 5 (das guerras) inteira: lê os animais e os reinos de Dn 2, 7 e 8.'
    else:
        nota = 'Versículos identificados pela leitura do siríaco (Afraates cita a Peshitta, às vezes de memória); não medidos.'
    blocos = [f'**[Demonstração {d}, § {s_}: Dn {v}]**\n\n{secao(d, s_)}' for d, s_, v in l]
    C.gravar(c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens sobre Dn {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', G.passagem(c), 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos inteiros sobre o capítulo', 'syr'),
             '\n\n'.join(blocos), nota)
    feitos.append(c)
C.pista(3, 'ori-siriaco', 'São Tiago de Sarug, memrás sobre os três jovens e sobre Daniel (ed. Bedjan; dado de memória: conferir): não separadas por capítulo nem procuradas no corpus do cache.')
C.pista(1, 'ori-siriaco', 'São Gregório de Narek, Livro das Lamentações: não há texto no cache; não varrido.')
for c in C.CAPS:
    C.pista(c, 'ori-siriaco', 'Só pista (fora da comunhão com Roma; não vai ao site): Dionísio bar Salibi, comentário literal a Daniel (Digital Syriac Corpus 245); Isho`dad de Merv (CSCO, ed. Van den Eynde); Teodoro bar Koni; Narsai. Não cortados.')
C.gravar_extras('ori-siriaco')
C.finalizar()
G.registrar('dn-ori-siriaco.py', 'Afraates (Digital Syriac Corpus) e pistas orientais', feitos, len(feitos))
print(feitos, len(dem5))
