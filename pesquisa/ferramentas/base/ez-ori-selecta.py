"""Orígenes, Selecta (ἐκλογαί) in Ezechielem, PG 13, pelo OCR do volume no archive.org (cache isaias/gregos/pg13_djvu.txt).
Só as linhas gregas, cortadas pelos cabeçalhos ΚΕΦ. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-ori-selecta.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
G = importlib.import_module('ez-gregos-comum')
URL = 'https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20013_djvu.txt'
L = C.ler(C.baixar(URL, 'gregos/pg13_djvu.txt', minimo=1000000)).split('\n')
# linha (1-based) do cabeçalho -> capítulo (numeral do OCR conferido pelo começo do texto)
CAB = {60050: 1, 60297: 2, 60405: 3, 60758: 4, 61091: 5, 61308: 6, 61601: 7, 62169: 8, 62520: 9, 62660: 10, 62807: 11, 62831: 13,
       62916: 14, 63261: 15, 63278: 16, 63587: 17, 63810: 18, 64008: 19, 64216: 22, 64230: 28, 64296: 29, 64526: 30}
FIM = next(i for i in range(64526, 64800) if 'ΙΝ ΟΒΕΕ' in L[i] or 'ΩΣΒΕ' in L[i]) - 1
assert 'ΚΕΦ' in L[60050 - 1] and 'ΚΕΦ' in L[64526 - 1]


def gr(l):
    a = [c for c in l if c.isalpha()]
    return len(a) > 3 and sum('\u0370' <= c <= '\u03ff' or '\u1f00' <= c <= '\u1fff' for c in a) / len(a) > 0.7


ls = sorted(CAB)
feitos, prob = [], []
for a, b in zip(ls, ls[1:] + [FIM + 1]):
    c = CAB[a]
    t = '\n'.join(x.strip() for x in L[a - 1:b - 1] if gr(x))
    d = G.dominante(c, t)
    if d is None:
        prob.append(f'{c} sem medida ({len(t)} car.)')
    elif d is not True:
        prob.append(f'{c} mede {d[0]} ({d[1]}×{d[2]})')
    nota = ('OCR do volume da PG, só a coluna grega separada por script: há erros de leitura e podem ter caído linhas. Cortado pelos cabeçalhos ΚΕΦ. '
            'Entre um cabeçalho e outro podem estar fragmentos de capítulos vizinhos sem cabeçalho. Transcrever da imagem antes de citar.')
    if c in (11, 19):
        nota += ' Este trecho pode trazer fragmentos dos capítulos seguintes sem cabeçalho (12; 20–21).'
    C.gravar(c, 'origenes-selecta-in-ezechielem', 'Orígenes, Selecta in Ezechielem (catenas)',
             G.campos('Orígenes (c. 185–c. 253; fragmentos de catenas, autoria de cada um a conferir)', 'Selecta in Ezechielem (ἐκλογαί)', G.passagem(c),
                      'PG 13, 767–826', URL, 'os fragmentos sobre o capítulo (grego, por OCR)'), t, nota)
    feitos.append(c)
C.pista(1, 'ori-selecta', 'Orígenes, Selecta in Ezechielem: o OCR da PG 13 tem um segundo bloco (linhas ~57863–60040 de pg13_djvu.txt) que repete a abertura dos Selecta misturada às homilias latinas; não usado.')
for c in (12, 20, 21, 23, 24, 25, 26, 27):
    C.pista(c, 'ori-selecta', f'Orígenes, Selecta in Ezechielem (PG 13, 767–826): sem cabeçalho próprio para o cap. {c} no OCR; havendo fragmento, está no arquivo do cabeçalho anterior ({"11" if c == 12 else "19" if c < 22 else "22"}).')
C.gravar_extras('ori-selecta')
C.finalizar()
G.registrar('ez-ori-selecta.py', 'Orígenes, Selecta in Ezechielem (PG 13, OCR)', feitos, len(feitos), '; '.join(prob))
print(len(feitos), prob, FIM + 1)
