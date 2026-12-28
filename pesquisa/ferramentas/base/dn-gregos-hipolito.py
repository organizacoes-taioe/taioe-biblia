"""Santo Hipólito, Comentário a Daniel (GCS 1, ed. Bonwetsch 1897: grego com a tradução alemã do eslavo) e De Christo et
Antichristo, pelo OCR do volume no archive.org (cache cantico/hippolytuswerke01hipp.txt). Cortado pelas páginas (cabeçalhos
«ΕΙΣ TON ΔΑΝΙΗΛ livro, parágrafo»), com o capítulo medido pelo grego de Teodocião.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-gregos-hipolito.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _daniel_comum as C
G = importlib.import_module('dn-gregos-comum')
URL = 'https://archive.org/details/hippolytuswerke01hipp (OCR _djvu.txt)'
L = C.ler(os.path.join(C.RAIZ, 'cache', 'cantico', 'hippolytuswerke01hipp.txt')).split('\n')
assert 'ΔΑΝΙΗΛ' in L[1789] and 'ANTICHRISTO' in L[25351]


def gr(l):
    a = [c for c in l if c.isalpha()]
    return len(a) > 3 and sum('\u0370' <= c <= '\u03ff' or '\u1f00' <= c <= '\u1fff' for c in a) / len(a) > 0.7


def bloco(a, b, so_grego):
    """linhas a..b (1-based, b exclusivo)"""
    x = [l.rstrip() for l in L[a - 1:b - 1] if l.strip() and (not so_grego or gr(l))]
    return '\n'.join(x)


FIM = 22600
# capítulo -> (linha inicial, linha final, livro do comentário)
CAPS = {1: (1781, 4405, 'I'), 13: (1781, 4405, 'I'), 2: (4405, 5823, 'II'), 3: (5823, 9328, 'II'), 4: (9328, 10968, 'III'),
        5: (10968, 12073, 'III'), 6: (12073, 13477, 'III'), 7: (13477, 17396, 'IV'), 8: (17396, 17630, 'IV'), 9: (17630, 19193, 'IV'),
        10: (19193, 19908, 'IV'), 11: (19908, 21645, 'IV'), 12: (21645, FIM, 'IV')}
prob = []
for c, (a, b, livro) in sorted(CAPS.items()):
    b2 = min(b + 130, FIM)  # a página seguinte, onde o capítulo acaba
    g = bloco(a, b2, True)
    d = G.dominante(c, g)
    if d is not True and c not in (1,):
        prob.append(f'{c}: ' + ('sem medida' if d is None else f'mede {d[0]}'))
    nota = ('OCR: há erros de leitura e restos do aparato. Cortado por página (o fim do capítulo anterior e o começo do seguinte podem estar nas pontas). '
            'O grego de Bonwetsch é incompleto: o que falta está só na versão alemã do eslavo (arquivo hipolito-in-danielem-integral.md).')
    if c in (1, 13):
        nota += ' O livro I trata junto a deportação (Dn 1) e Susana (Dn 13): o arquivo é o livro I inteiro, nos dois capítulos.'
    C.gravar(c, 'hipolito-in-danielem', 'Santo Hipólito de Roma, Comentário a Daniel (grego)',
             G.campos('Santo Hipólito de Roma (c. 170–235)', 'Comentário a Daniel, livro ' + livro, G.passagem(c), 'GCS 1 (Bonwetsch, 1897); há edição nova: GCS NF 7 e SC 14',
                      URL, 'as linhas gregas das páginas sobre o capítulo', 'grc'), g, nota)
    C.gravar(c, 'hipolito-in-danielem-integral', 'Santo Hipólito de Roma, Comentário a Daniel (páginas inteiras: grego e alemão do eslavo)',
             G.campos('Santo Hipólito de Roma (c. 170–235)', 'Comentário a Daniel, livro ' + livro, G.passagem(c), 'GCS 1 (Bonwetsch, 1897)', URL,
                      'as páginas inteiras, com aparato', 'grc; de (versão do eslavo)'), bloco(a, b2, False),
             'OCR das páginas inteiras, para completar as lacunas do grego. Edição de 1897; conferir na imagem antes de citar.')
# De Christo et Antichristo
for c, a, b, cobre in ((7, 25352, 28444, 'a obra inteira (Dn 2 e 7, 9,27, 11–12 são o fio dela)'), (2, 26229, 26666, 'os parágrafos XVII–XXIX, sobre a estátua e os animais')):
    C.gravar(c, 'hipolito-de-antichristo', 'Santo Hipólito de Roma, De Christo et Antichristo',
             G.campos('Santo Hipólito de Roma (c. 170–235)', 'De Christo et Antichristo', G.passagem(c), 'GCS 1/2 (Achelis, 1897), pp. 1–47', URL, cobre, 'grc'),
             bloco(a, b, True), 'Só as linhas gregas, por OCR. A numeração romana dos cabeçalhos não entrou: conferir o parágrafo na imagem.')
for c in (9, 11, 12):
    C.pista(c, 'gregos-hipolito', f'Hipólito, De Christo et Antichristo (no arquivo do cap. 7) também usa Dn {c}.')
C.pista(14, 'gregos-hipolito', 'Hipólito, Comentário a Daniel: os quatro livros não comentam Bel e o dragão.')
C.gravar_extras('gregos-hipolito')
C.finalizar()
G.registrar('dn-gregos-hipolito.py', 'Hipólito, Comentário a Daniel (GCS 1) e De Antichristo', list(CAPS), 2 * len(CAPS) + 2, '; '.join(prob))
print(prob, [(c, os.path.getsize(os.path.join(C.pasta_base(c), 'hipolito-in-danielem.md'))) for c in sorted(CAPS)])
