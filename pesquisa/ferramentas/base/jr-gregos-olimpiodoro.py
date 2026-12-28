"""Olimpiodoro de Alexandria, fragmentos (escólios) sobre Jeremias, PG 93, pelo OCR do volume no archive.org. Só as linhas gregas,
cortadas pelos cabeçalhos ΚΕΦ. Lamentações e Baruc (linha 56882 em diante) ficam fora. Uso: python3 -I -X utf8 .../jr-gregos-olimpiodoro.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')
URL = 'https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20093_djvu.txt'
L = C.ler(C.baixar(URL, 'gregos/pg93_djvu.txt', minimo=1000000)).split('\n')
# linha do cabeçalho -> capítulo (numeral do OCR conferido pela medida da LXX e pela sequência)
CAB = {48394: 1, 48476: 2, 48792: 3, 48987: 4, 49387: 5, 49461: 6, 49723: 7, 49814: 8, 50100: 9, 50185: 10, 50255: 11,
       50492: 12, 50799: 13, 50929: 14, 51196: 15, 51515: 16, 51587: 17, 51843: 18, 51932: 19, 51960: 20, 52254: 21, 52285: 22,
       52341: 23, 52657: 24, 52669: 25, 52949: 26, 52981: 27, 53009: 28, 53055: 29, 53279: 30, 53422: 31, 53976: 32, 54070: 33, 54327: 34,
       54366: 35, 54380: 36, 54408: 37, 54459: 38, 54636: 39, 54703: 40, 54722: 41, 54732: 42, 54770: 43, 54793: 44, 54834: 45,
       55013: 46, 55158: 47, 55181: 48, 55510: 49, 55878: 50, 56220: 51, 56829: 52}
# além dos cabeçalhos ΚΕΦ., várias fronteiras vêm dos lemas (9, 10, 11, 13, 17, 31, 32, 34, 39, 44, 47, 49)
FIM = 56882


def gr(l):
    a = [c for c in l if c.isalpha()]
    return len(a) > 3 and sum('\u0370' <= c <= '\u03ff' or '\u1f00' <= c <= '\u1fff' for c in a) / len(a) > 0.7


ls = sorted(CAB)
feitos, prob = [], []
for a, b in zip(ls, ls[1:] + [FIM]):
    c = CAB[a]
    t = '\n'.join(x.strip() for x in L[a - 1:b - 1] if gr(x))
    if len(t) < 40:
        prob.append(f'{c} curto/ilegível')
        continue
    d = G.dominante(c, t)
    if d is None:
        prob.append(f'{c} sem medida')
    elif d is not True:
        prob.append(f'{c} mede {d}')
    C.gravar(c, 'olimpiodoro-in-jeremiam', 'Olimpiodoro de Alexandria, Fragmenta in Jeremiam',
             G.campos('Olimpiodoro, diácono de Alexandria (séc. VI)', 'Fragmenta (escólios) in Jeremiam', G.passagem(c), 'PG 93, 627–726 (colunas a conferir)', URL,
                      'os escólios sobre o capítulo (grego, por OCR)'), t,
             'OCR do volume da PG, só a coluna grega separada por script: há erros de leitura e podem ter caído linhas. Cortado pelos cabeçalhos ΚΕΦ. '
             'Capítulos sem cabeçalho legível podem estar no arquivo anterior. Transcrever da imagem antes de citar.')
    feitos.append(c)
C.gravar_extras('gregos-olimpiodoro')
C.finalizar()
G.registrar('jr-gregos-olimpiodoro.py', 'Olimpiodoro, fragmentos (PG 93, OCR)', feitos, len(feitos), '; '.join(prob))
print(len(feitos), prob)
