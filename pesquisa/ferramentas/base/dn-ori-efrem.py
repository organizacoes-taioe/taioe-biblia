"""Santo Efrém, In Danielem explanatio (Assemani, Opera syr.-lat., t. II, Roma 1740): a coluna latina do OCR (cache jo/efrem2_djvu.txt),
cortada pelos títulos CAP. legíveis e por âncoras conferidas. APROXIMADO. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-ori-efrem.py [ver]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _daniel_comum as C
G = importlib.import_module('dn-gregos-comum')
ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2'
L = C.ler(C.baixar('', 'efrem2_djvu.txt', minimo=100000)).split('\n')
A0, A1 = 50995, 56911
assert 'HOSEAM' in L[56911]


def latino(l):
    s = re.sub(r'\s', '', l)
    if not s or sum(c.isascii() and c.isalpha() for c in s) / len(s) < 0.85:
        return False
    w = l.split()
    ruim = sum(1 for x in w if re.search('[a-z][A-Z]', x) or len(x) == 1 and x not in 'aàeè&')
    return ruim / len(w) < 0.3 and sum(map(len, w)) / len(w) >= 2.4 and not re.search('IN DANIEL|PROPHETAM', l)


linhas, num = [], []
for i in range(A0, A1):
    if latino(L[i]) or re.search(r'\bCA[PD]', L[i]):
        linhas.append(L[i].rstrip())
        num.append(i + 1)
if 'ver' in sys.argv:
    import collections
    for n, l in zip(num, linhas):
        if re.search(r'CA[PD]|Nabucho|Sufann|Balt|Dari|[Ll]eon|hebdom|[Ss]omni|Michael|Cyr|Bel\b|[Dd]raco', l):
            print(n, l[:90])
    sys.exit()
# capítulo -> linha do arquivo OCR onde começa (títulos CAP. legíveis; 6, 8, 9 e 12 pela abertura do comentário)
INI = {1: A0 + 1, 2: 51105, 3: 51887, 4: 51967, 5: 52330, 6: 52745, 7: 53111, 8: 53785, 9: 54385, 10: 54837, 11: 55364, 12: 56505}
font = f'https://archive.org/details/{ID} (OCR _djvu.txt)'
ordem = sorted(INI)
prob = []
for k, c in enumerate(ordem):
    b = INI[ordem[k + 1]] if k + 1 < len(ordem) else A1 + 1
    seg = '\n'.join(l for n, l in zip(num, linhas) if INI[c] <= n < b)
    p = C.cap_vg(seg, palavras=None)
    if p and max(p, key=p.get) != c and max(p.values()) > p.get(c, 0):
        prob.append(f'{c} mede {max(p, key=p.get)}')
    C.gravar(c, 'efrem-in-danielem', 'Santo Efrém, o Sírio, In Danielem explanatio',
             G.campos('Santo Efrém, o Sírio (c. 306–373; atribuído)', 'In Danielem prophetam explanatio (tradução latina)', G.passagem(c),
                      'J. S. Assemani, Opera omnia syr. et lat., t. II, Roma 1740, pp. 203 ss. (conferir)', font, 'o capítulo (ou o que há dele)', 'la (do siríaco)'),
             seg, 'OCR da coluna latina (s longo lido como f; siríaco cortado; pode haver restos de margem). Corte por script, APROXIMADO nas fronteiras. '
             'Comenta a Peshitta; a margem pode trazer excertos de cadeias (conferir a autoria na imagem).')
for c in (13, 14):
    C.pista(c, 'ori-efrem', 'Santo Efrém, In Danielem (Assemani II): o comentário acaba no cap. 12; nada achado sobre Susana ou Bel (não conferido na imagem).')
C.gravar_extras('ori-efrem')
C.finalizar()
G.registrar('dn-ori-efrem.py', 'Efrém, In Danielem (Assemani II, latim do OCR)', ordem, len(ordem), '; '.join(prob))
print(len(ordem), prob)
