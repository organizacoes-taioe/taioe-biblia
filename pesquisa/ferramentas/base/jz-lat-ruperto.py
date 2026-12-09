"""Ruperto de Deutz, De Trinitate et operibus eius: In librum Judicum (PL 167, 1019–1060 aprox.), cortado por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-ruperto.py

Baixa UMA vez o texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO; a Bíblia inteira de Ruperto; o mesmo de Josué e Números; cache `cc_10873.txt`)
e grava juizes/<ccc>/base/ruperto-in-librum-iudicum.md. O «In librum Judicum» (linhas «IN LIBRUM JUDICUM COMMENTARIORUM» até o capítulo sobre Rute) tem 27 capítulos curtos,
cada um com um título que diz o assunto; leitura espiritual por figuras (Débora, Jael, Gedeão, Sansão), não versículo a versículo. O cap. XXVIII em diante já é Rute (fica fora).
Mapa capítulo de Ruperto → Jz (pelos títulos): I–III Jz 1 (os doze juízes; Otoniel e Axa, também Jz 3,9: cap. II); IV–VIII Jz 4–5 (IV Baraque e Débora; V cântico
segundo Jerônimo = Jz 5; VI–VII Sísara e Jael; VIII o cântico, sentido místico); IX–X Jz 6 (Gedeão e o anjo; o velo); XI Jz 7; XII Jz 11 (Jefté); XIII–XIV Jz 13;
XV–XVI Jz 14 (o leão e o mel; o casamento); XVII–XX Jz 15 (as raposas, a queixada, a fonte); XXI–XXV Jz 16 (Gaza, Dalila, a morte); XXVI Jz 17–21 (Mica, a tribo de Dã,
o crime de Gabaá, num só capítulo: aproximado); XXVII Jz 17, 18, 19, 21 («naqueles dias não havia rei em Israel»). Jz 2, 8–10 e 12 não têm capítulo próprio.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

IDNO = 10873
URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO'
L = C.cc_linhas(IDNO)
a_jud = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM JUDICUM COMMENTARIORUM', l))
ini = {}
prev = 0
for i in range(a_jud, a_jud + 2500):
    m = re.match(r'^\s*CAPUT (PRIMUM|[IVXL]+)\.?', L[i])
    if m:
        n = 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))
        if n == prev + 1:
            ini[n] = i
            prev = n
assert sorted(ini) == list(range(1, 30)), sorted(ini)
FIM_JZ = ini[28]   # o cap. XXVIII é o começo de Rute
ns = sorted(ini)
fim = {n: ini[n + 1] for n in range(1, 29)}
fim[27] = FIM_JZ
a_jos = a_jud

MAPA = {1: [1, 2, 3], 3: [2], 4: [4, 6, 7], 5: [5, 6, 7, 8], 6: [9, 10], 7: [11], 11: [12], 13: [13, 14], 14: [15, 16], 15: [17, 18, 19, 20],
        16: [21, 22, 23, 24, 25], 17: [26, 27], 18: [26, 27], 19: [26, 27], 20: [26], 21: [26, 27]}
APROX = {2, 6, 7, 26, 27}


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


n_arq = 0
for cap in C.CAPS:
    if cap not in MAPA:
        continue
    partes, txts = [], []
    for n in MAPA[cap]:
        txt = C.cortar(L, ini[n], fim[n])
        partes.append(n)
        txts.append(f'**[Ruperto, In librum Judicum, cap. {rom(n)}: {titulo(n)}]**\n\n{txt}')
    corpo = '\n\n'.join(txts)
    ed = C.edicao_pl(167, corpo)
    ap = [rom(n) for n in partes if n in APROX]
    aprox = (' (aproximado nos caps. ' + ', '.join(ap) + ')') if ap else ''
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129), beneditino (escritor, não canonizado)',
        'Obra': 'De Trinitate et operibus eius: In librum Judicum (livro único, 27 capítulos)',
        'Passagem': f'Jz {cap}; Ruperto, cap. ' + ', '.join(rom(n) for n in partes) + aprox,
        'Edição': ed + ' (Migne, Patrologia Latina 167; texto revisto do Corpus Corporum)',
        'Fonte': URL,
        'Cobre': 'os capítulos de Ruperto que comentam este capítulo de Juízes (leitura espiritual por figuras; cada capítulo dele entra inteiro, por assunto, não versículo a versículo)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Texto do Corpus Corporum (idno 10873); as marcas [col. NNNN] são as colunas da PL 167 e as notas de Migne ficam no texto. '
            'Ruperto trata o livro por figuras de Cristo e da Igreja; os capítulos dele não seguem os de Juízes um a um (ver o mapa no script). '
            + ('Os caps. XXVI e XXVII cobrem juntos Jz 17–21 e entram inteiros em cada capítulo. ' if cap >= 17 else '')
            + 'O cap. II (Otoniel e Axa) é Jz 1,12-15 e retoma Jz 3,9.')
    C.gravar(cap, 'ruperto-in-librum-iudicum', 'Ruperto de Deutz, In librum Judicum', campos, corpo, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: caps ' + ','.join(rom(n) for n in partes) + f'  {len(corpo)//1024} KB  {ed}')
for cap in C.CAPS:
    if cap not in MAPA:
        C.ausente(cap, 'ruperto', f'Ruperto de Deutz, In librum Judicum (PL 167): sem capítulo próprio sobre Jz {cap}')
C.gravar_extras('ruperto')
print(n_arq, 'arquivos')
C.finalizar()
