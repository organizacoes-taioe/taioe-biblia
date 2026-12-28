"""Lacunas dos textos digitais, completadas pelo OCR da PG no archive.org (item PatrologiaGraeca; djvu.txt em cache/isaias/gregos/):
Cirilo, PG 70, cols. 1177–1232 (fim de 53, 54, 55,1–9). Só as linhas gregas (vocabulário do próprio Cirilo); a coluna latina sai.
Uso (depois de is-gregos-corridos.py cir): python3 -I -X utf8 pesquisa/ferramentas/base/is-gregos-pg-ocr.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')
URL = 'https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20'
P70 = URL + '070_djvu.txt'
VOC = set()
for rel in ('esdras/cir-Commentarius-in-Isaiam-prophetam.pdf.txt', 'tobias/teodoreto-Commentaria-in-Isaiam.pdf.txt'):
    for l in G.do_cache(rel):
        VOC.update(G.norm(l))


def grega(l):
    w = G.norm(l)
    if not w:
        return False
    ok = sum(1 for p in w if p in VOC or p.replace('χ', 'κ') in VOC or p.replace('δ', 'β') in VOC)
    longas = sum(1 for p in w if len(p) > 3 and (p in VOC or p.replace('χ', 'κ') in VOC))
    lat = len(re.findall('[a-zA-Z]', l))
    return ok / len(w) >= 0.55 and (longas or len(w) <= 3 and ok == len(w)) and lat < 0.25 * len(''.join(w))


def gregas(linhas):
    out = []
    for l in linhas:
        s = l.strip()
        if grega(s):
            out.append(s)
    return '\n'.join(out)


L = C.ler(C.baixar(P70, 'gregos/pg70_djvu.txt', minimo=100000)).split('\n')


def acha(rx, de):
    return next(i for i in range(de, len(L)) if re.search(rx, L[i]))


a = acha('διασώσῃ πιστεύσαντας', 88000)
a = acha('αἰώνιον', a) + 1
b = max(i for i in range(a, a + 1600) if re.search(r'ΤΟΜΟΣ Β', L[i]))
c = acha('Οἱ διψῶντες, πορ', b)
d = acha('καταδῇὴ ὑετὸς', c)
partes = {53: gregas(L[a:b]), 54: gregas(L[b:c]), 55: gregas(L[c:d])}
AVISO = ('OCR do volume da PG (archive.org), só a coluna grega, separada por script: há erros de leitura (κ lido χ, β lido δ), palavras partidas e '
         'linhas que podem ter caído ou restos de nota. Transcrever da imagem antes de citar.')
for cap, t in partes.items():
    print(cap, len(t), sorted(C.pontuar(re.sub(r'-\s*\n', '', t)).items(), key=lambda x: -x[1])[:3], (a, b, c, d))
    q = os.path.join(C.JOS, f'{cap:03d}', 'base', 'cirilo-in-isaiam.md')
    cab = f'[PG 70, entre as cols. 1176 e 1233, pelo OCR do archive.org]'
    if cap == 54:
        C.gravar(cap, 'cirilo-in-isaiam', 'São Cirilo de Alexandria, Commentarius in Isaiam prophetam',
                 G.campos('São Cirilo de Alexandria (c. 376–444)', 'Commentarius in Isaiam prophetam', 'Is 54', 'PG 70, entre as cols. 1176 e 1233', P70, 'o capítulo inteiro (OCR)'),
                 t, AVISO)
        continue
    x = C.ler(q)
    pronto = cap == 55 and '[fim do trecho em OCR]' in x
    inteiro = x
    x = x.split('\n\n[PG 70, entre as cols.')[0].split('\n[fim do trecho em OCR]\n\n')
    if cap == 53:
        base = x[0].rstrip('\n') + '\n\n' + cab + '\n\n' + t + '\n'
        base = base.replace('- Cobre: incompleto (lacuna do texto digital: PG 70, 1177–1232)', '- Cobre: o capítulo inteiro (o fim por OCR)')
        base = base.replace(' O PDF salta da col. 1176 para a 1233: falta o fim do cap. 53, o cap. 54 e 55,1–9.', ' O PDF salta da col. 1176 para a 1233: o fim do capítulo, abaixo da marca, vem do OCR da PG. ' + AVISO)
    elif not pronto:
        corpo = x[-1]
        cabec, resto = corpo.split('\n\n> ', 1) if '\n\n> ' in corpo else (x[0].split('\n\n> ')[0], x[0].split('\n\n> ', 1)[1])
        nota, resto = resto.split('\n\n', 1)
        cabec = cabec.replace('- Cobre: incompleto (lacuna do texto digital: PG 70, 1177–1232)', '- Cobre: o capítulo inteiro (vv. 1–9 por OCR)')
        nota = nota.split(' Primeiro lema achado')[0].split(' O PDF salta')[0] + ' O PDF salta da col. 1176 para a 1233: os vv. 1–9, até a marca, vêm do OCR da PG. ' + AVISO
        base = cabec + '\n\n> ' + nota + '\n\n' + cab + '\n\n' + t + '\n[fim do trecho em OCR]\n\n' + resto
    if pronto:
        base = inteiro
    if P70 not in base:
        base = re.sub(r'^(- Fonte: .*)$', lambda m: m.group(1) + f' | OCR da lacuna: {P70}', base, count=1, flags=re.M)
    with open(q, 'w', encoding='utf-8', newline='\n') as f:
        f.write(base)
C.gravar_extras('gregos-cirilo')  # sem pistas: apaga as antigas da lacuna
G.registrar('is-gregos-pg-ocr.py', 'Cirilo, lacuna PG 70 (OCR)', [53, 54, 55], 3, 'OCR grego; conferir na imagem')
