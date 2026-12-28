"""Teofilato de Ócrida, comentário a Oseias, Habacuc, Jonas, Naum e Miqueias (PG 126), pelo OCR do volume no archive.org: só as
linhas gregas, cortadas pelas citações da LXX (o capítulo nunca recua). Hesíquio de Jerusalém, «Capítulos» (sumários) dos doze
(PG 93, OCR já no cache), inteiros no cap. 1 de cada livro.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-gregos-teofilato.py [ver]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
C = G.C
URL = 'https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20{}_djvu.txt'


def gr(l):
    a = [c for c in l if c.isalpha()]
    return len(a) > 3 and sum('\u0370' <= c <= '\u03ff' or '\u1f00' <= c <= '\u1fff' for c in a) / len(a) > 0.7


L = C.ler(C.baixar(URL.format('126'), 'pg126_djvu.txt', minimo=1000000)).split('\n')
LIM = [('oseias', 39553, 58438), ('habacuc', 58438, 64820), ('jonas', 64820, 69534), ('naum', 69534, 75435), ('miqueias', 75435, 85984)]
assert 'ΩΣΗ' in L[39555] and 'ΙΩΝΑΝ' in L[64825] and 'ΜΙΧ' in L[75434]
feitos, prob = [], []
for p, a, b in LIM:
    M = G.LIVROS[p]
    linhas = [L[i].strip() for i in range(a - 1, b - 1) if gr(L[i])]
    partes = {}
    for l, c in zip(linhas, G.por_dp(M, linhas)):
        partes.setdefault(c, []).append(l)
    for c, ls in sorted(partes.items()):
        t = '\n'.join(ls)
        d = G.conferir(p, c, t)
        if d is not True:
            prob.append(f'{G.SIGLA[p]} {c}: {d}')
        if 'ver' in sys.argv:
            print(p, c, len(ls), d)
            continue
        G.gravar(p, c, 'teofilato-in-prophetas', f'Teofilato de Ócrida, comentário a {G.NOME[p]}',
                 G.campos('Teofilato de Ócrida (c. 1050–depois de 1107)', f'Expositio in prophetam {G.NOME[p]}', G.passagem(p, c), 'PG 126, 565–1190 (colunas a conferir)',
                          URL.format('126'), 'o comentário ao capítulo (grego, por OCR)'), t,
                 'OCR do volume da PG, só a coluna grega separada por script: há erros de leitura e podem ter caído linhas. Corte pelas citações (APROXIMADO nas pontas). Transcrever da imagem antes de citar.')
        feitos.append((p, c))
    falta = [c for c in M.CAPS if c not in partes]
    if falta:
        prob.append(f'{G.SIGLA[p]} sem {falta}')
for p in G.ORDEM:
    if p not in [x[0] for x in LIM]:
        for c in G.LIVROS[p].CAPS:
            G.LIVROS[p].pista(c, 'gregos-teofilato', f'Teofilato de Ócrida: a PG 126 (vista no OCR) traz Oseias, Habacuc, Jonas, Naum e Miqueias; o de {G.NOME[p]} não foi achado.')

H = C.ler(os.path.join(C.RAIZ, 'cache', 'jeremias', 'gregos', 'pg93_djvu.txt')).split('\n')
HE = [('oseias', 111114), ('joel', 111437), ('amos', 111528), ('abdias', 111818), ('jonas', 111872), ('miqueias', 112084), ('naum', 112225),
      ('habacuc', 112327), ('sofonias', 112451), ('ageu', 112550), ('zacarias', 112595), ('malaquias', 113126), (None, 113211)]
for k, (p, a) in enumerate(HE[:-1]):
    assert 'ΚΕΦ' in H[a - 1], p
    t = '\n'.join(H[i].strip() for i in range(a - 1, HE[k + 1][1] - 1) if gr(H[i]))
    if 'ver' in sys.argv:
        print('hes', p, len(t))
        continue
    G.gravar(p, 1, 'hesiquio-capitula-prophetarum', f'Hesíquio de Jerusalém, capítulos (sumários) de {G.NOME[p]}',
             G.campos('Hesíquio de Jerusalém (séc. V)', 'Stichēron dos doze profetas (capitula)', f'{G.SIGLA[p]} (o livro inteiro)', 'PG 93, 1339 ss. (conferir)',
                      URL.format('093'), 'os sumários do livro inteiro'), t, 'Sumário numerado do livro inteiro; a numeração dos parágrafos é do autor, não a dos capítulos. OCR, só o grego.')
    feitos.append((p, 1))
if 'ver' not in sys.argv:
    G.gravar_extras('gregos-teofilato')
    G.finalizar()
    G.registrar('dz-gregos-teofilato.py', 'Teofilato (PG 126) e Hesíquio (PG 93), OCR', feitos, len(feitos), '; '.join(prob))
print(len(feitos), prob)
