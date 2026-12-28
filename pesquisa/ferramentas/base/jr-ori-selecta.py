"""Orígenes, Selecta (ἐκλογαί) in Jeremiam, PG 13, pelo OCR do volume da PG no archive.org (cache isaias/gregos/pg13_djvu.txt).
Só as linhas gregas, cortadas pelos cabeçalhos ΚΕΦ. legíveis. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-ori-selecta.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')
URL = 'https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20013_djvu.txt'
L = C.ler(C.baixar(URL, 'gregos/pg13_djvu.txt', minimo=1000000)).split('\n')
# linha (1-based) do cabeçalho -> capítulo (numeral do OCR conferido pela medida da LXX)
CAB = {40183: 1, 40244: 2, 40268: 3, 40404: 5, 40464: 7, 40478: 8, 40487: 10, 40544: 11, 40776: 12, 40910: 13, 41117: 15, 41667: 16,
       41898: 17, 42161: 22, 42432: 23, 42630: 24, 42832: 29, 43034: 30, 43085: 31, 43376: 32, 43489: 38, 43584: 40, 43658: 41,
       43741: 44, 43811: 45, 43865: 48, 44009: 49, 44122: 50, 44628: 51}
FIM = next(i for i in range(44900, 45200) if 'ΘΡΗΝΟΥΣ' in L[i])


def gr(l):
    a = [c for c in l if c.isalpha()]
    return len(a) > 3 and sum('\u0370' <= c <= '\u03ff' or '\u1f00' <= c <= '\u1fff' for c in a) / len(a) > 0.7


ls = sorted(CAB)
feitos, prob = [], []
for a, b in zip(ls, ls[1:] + [FIM + 1]):
    c = CAB[a]
    t = '\n'.join(x.strip() for x in L[a - 1:b - 1] if gr(x))
    if len(t) < 150:
        prob.append(f'{c} curto/ilegível')
        continue
    d = G.dominante(c, t)
    if d is None:
        prob.append(f'{c} sem medida')
    elif d is not True:
        prob.append(f'{c} mede {d[0]}')
    C.gravar(c, 'origenes-selecta-in-jeremiam', 'Orígenes, Selecta in Jeremiam (catenas)',
             G.campos('Orígenes (c. 185–c. 253; fragmentos de catenas, autoria de cada um a conferir)', 'Selecta in Jeremiam (ἐκλογαί)', G.passagem(c),
                      'PG 13, 543–606', URL, 'os fragmentos sobre o capítulo (grego, por OCR)'), t,
             'OCR do volume da PG, só a coluna grega separada por script: há erros de leitura e podem ter caído linhas. Cortado pelos cabeçalhos ΚΕΦ. '
             'Entre um cabeçalho e outro podem estar fragmentos de capítulos vizinhos sem cabeçalho. Transcrever da imagem antes de citar.')
    feitos.append(c)
C.gravar_extras('gregos-origenes-selecta')
C.finalizar()
G.registrar('jr-ori-selecta.py', 'Orígenes, Selecta in Jeremiam (PG 13, OCR)', feitos, len(feitos), '; '.join(prob))
print(len(feitos), prob, FIM + 1)
