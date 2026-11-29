"""Ruperto de Deutz, De Trinitate et operibus eius: In librum Josue (PL 167, 999-1024), cortado por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-ruperto.py

Baixa UMA vez o texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO; a Bíblia inteira de Ruperto; o mesmo
de Números; cache `cc_10873.txt`) e grava josue/<ccc>/base/ruperto-in-librum-iosue.md. O «In librum Josue» é um só livro de 23 capítulos curtos
(linhas «IN LIBRUM JOSUE COMMENTARIORUM» até «IN LIBRUM JUDICUM»), cada um com um título que diz o assunto; é leitura espiritual (o Josué como
oitavo espelho de Cristo), não versículo a versículo. Mapa capítulo de Ruperto → Js NV:
I–IX Js 1 (I: Josué, oitavo espelho de Cristo; II: Js 1,1; III–V: as três falas do Senhor; VI: morte de Moisés, o Jordão e a partilha;
VII: 1,5-9; VIII: 1,10-11, «transi per medium castrorum»; IX: os rubenitas e gaditas, 1,12-18); X–XII Js 2 (os espiões, Raab, o mendacio, o fio
escarlate); XIII Js 3 (as águas do Jordão); XIV Js 4 (as doze pedras); XV–XVII Js 5 (circuncisão, a faca de pedra, o maná que cessa); XVIII Js 5,13-15
(o homem de espada); XIX–XX Js 6 (Jericó; «maldito o que reconstruir»);
XXI Js 7 (Acã); XXII Js 10 (os reis caem e o sol parado; toca também Js 9,1-2 e 11,1-5); XXIII Js 13, 14 e 18 (a terra repartida «in funiculo
distributionis»; capítulo final, fecha o livro: Js 13,6; 14,2; 18,10 e 19; a atribuição é aproximada e o capítulo entra inteiro em cada um).
Não há texto de Ruperto sobre Js 12, 15–17, 19–24 além desse fecho (ver _ausentes).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

IDNO = 10873
URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO'
L = C.cc_linhas(IDNO)
a_jos = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM JOSUE COMMENTARIORUM', l))
a_jud = next(i for i, l in enumerate(L) if i > a_jos and re.match(r'^\s+IN LIBRUM JUDICUM COMMENTARIORUM', l))
ini = {}
for i in range(a_jos, a_jud):
    m = re.match(r'^\s*CAPUT (PRIMUM|[IVXL]+)\.', L[i])
    if m:
        ini[1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))] = i
assert sorted(ini) == list(range(1, 24)), sorted(ini)
ns = sorted(ini)
fim = {n: (ini[ns[k + 1]] if k + 1 < len(ns) else a_jud) for k, n in enumerate(ns)}

# o cap. II tem uma marca «3200: (CAPUT I.)» no meio (nota de Migne); o regex acima só pega «CAPUT» no começo da linha, então não conta

MAPA = {1: list(range(1, 10)), 2: [10, 11, 12], 3: [13], 4: [14], 5: [15, 16, 17, 18], 6: [19, 20], 7: [21], 10: [22],
        13: [23], 14: [23], 18: [23]}


def rom(n):
    r = ''
    for v, sy in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            r += sy
            n -= v
    return r


def titulo(n):
    t = ' '.join(x.strip() for x in L[ini[n]:ini[n] + 3] if x.strip() and not x.strip().startswith(('---', '___')))
    t = re.sub(r'^.*?CAPUT (PRIMUM|[IVXL]+)\.?\s*(\d+\s+)?', '', t)
    t = re.sub(r'\[\d+\].*$', '', t)
    return t.strip()[:160]


FINAL = {13: 'Js 13,6-7', 14: 'Js 14,2', 18: 'Js 18,10'}
n_arq = 0
for cap in C.CAPS:
    if cap not in MAPA:
        continue
    partes, txts = [], []
    for n in MAPA[cap]:
        txt = C.cortar(L, ini[n], fim[n])
        partes.append(n)
        txts.append(f'**[Ruperto, In librum Josue, cap. {rom(n)}: {titulo(n)}]**\n\n{txt}')
    corpo = '\n\n'.join(txts)
    ed = C.edicao_pl(167, corpo)
    aprox = ' (aproximado: o cap. XXIII é o fecho do livro e trata de toda a partilha)' if cap in FINAL else ''
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129), beneditino (escritor, não canonizado)',
        'Obra': 'De Trinitate et operibus eius: In librum Josue (livro único, 23 capítulos)',
        'Passagem': f'Js {cap}; Ruperto, cap. ' + ', '.join(rom(n) for n in partes) + aprox,
        'Edição': ed + ' (Migne, Patrologia Latina 167; texto revisto do Corpus Corporum)',
        'Fonte': URL,
        'Cobre': 'os capítulos de Ruperto que comentam este capítulo de Josué (sentido literal e depois alegórico, por assunto, não versículo a versículo)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Texto do Corpus Corporum (idno 10873); as marcas [col. NNNN] são as colunas da PL 167 e as notas de Migne ficam no texto. '
            'Ruperto trata o livro por figuras de Cristo e da Igreja; os capítulos dele não seguem os de Josué um a um (ver o mapa no script).')
    C.gravar(cap, 'ruperto-in-librum-iosue', 'Ruperto de Deutz, In librum Josue', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: caps ' + ','.join(rom(n) for n in partes) + f'  {len(corpo)//1024} KB  {ed}')
for cap in (8, 9, 11, 12, 15, 16, 17, 19, 20, 21, 22, 23, 24):
    C.ausente(cap, 'ruperto', f'Ruperto de Deutz, In librum Josue (PL 167, 999–1024): sem capítulo próprio sobre Js {cap}'
              + ('; só o fecho (cap. XXIII) sobre a partilha da terra, que cobre também este capítulo' if cap in (15, 16, 17, 19) else ''))
C.gravar_extras('ruperto')
print(n_arq, 'arquivos')
C.finalizar()
