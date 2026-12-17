"""Procópio de Gaza, Commentarii in librum secundum Paralipomenon: «Εἰς τὴν δευτέραν τῶν Παραλειπομένων» (PG 87/1, c. ~1209–1221), por capítulo (NV = LXX).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2cr-gregos-procopio.py

Mesmo OCR do archive.org dos scripts de Samuel, Reis e I Crônicas (patrologiaecurs267unkngoog, PG 87/1; _djvu.txt). O comentário a II Par. vai da linha «IN SECUNDUM LIBRUM PARALIPOMENON» (76804)
até o «MONITUM» dos Provérbios (77678): catena de notas de verso («Vers. N»), quase toda de Teodoreto (a mesma matéria do comentário corrido; ver teodoreto-quaestiones-in-paralipomena.md), com Símaco e Áquila;
grego (catena) e latim (Hamberger, em PG) em colunas que o OCR intercala por página. FRONTEIRAS: as tabelas ML (latim) e MG (grego) abaixo, de linha do OCR -> capítulos, foram lidas à mão
no conteúdo dos lemas (os «CAP.» do latim são cabeçalhos de página e o OCR os lê mal: «LL» = III, «ΧΙ» = XII, «XIIV» = XIV; «ΚΕΦΑΛ. AB/ΑΓ/AA/AE» do grego = 32/33/34/35).
O comentário não tem nada para os caps. 1, 4, 6, 27, 31 (e 22–23 só vêm juntos aos de Joás). OCR do grego ruim, o latim sai legível. Grava 2cronicas/<ccc>/base/procopio-commentarii-in-paralipomena.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_gregos as G, _2cronicas_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(G.garantir(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(76750, 76900) if 'IN SECUNDUM LIBRUM PARALIPOMENON' in L[i])      # índice 0-based
A1 = next(i for i in range(77600, 77800) if L[i].strip() == 'MONITUM')
print('linhas (1-based)', A0 + 1, A1)
reg = lambda s, rx: len(re.findall(rx, s))
G_RX, L_RX = '[Ͱ-Ͽἀ-῿]', '[A-Za-z]'


def divide(l):
    g, la, atual = [], [], 'L'
    for w in l.split():
        a, b = reg(w, G_RX), reg(w, L_RX)
        if a > b:
            atual = 'G'
        elif b > a:
            atual = 'L'
        (g if atual == 'G' else la).append(w)
    return ' '.join(g), ' '.join(la)


LG, LL = {}, {}
for i in range(A0, A1):
    LG[i], LL[i] = divide(L[i])
    if reg(LG[i], r'\w') < 4:
        LG[i] = ''
    if reg(LL[i], r'\w') < 4:
        LL[i] = ''
TXT = {'G': LG, 'L': LL}

# (linha 1-based do OCR, padrão que deve estar nela, capítulos)
ML = [(76869, r'CAP\. I', [2, 3]), (76889, r'Ex civitate David', [5]), (76902, r'CAP\. VII', [7, 8, 9]), (76917, r'CAP\. X', [10, 11]), (76941, r'CAP\. ', [12]),
      (76984, r'CAP\. ', [13]), (77002, r'CAP\. XIIV', [14, 15]), (77025, r'CAP\. XVI', [16]), (77145, r'CAP\. XV', [17, 18]), (77159, r'CAP\. XIX', [19]),
      (77228, r'CAP\. XX', [20]), (77262, r'CAP\. XXI', [21]), (77292, r'CAP\. XXIV', [24]), (77335, r'CAP\. XXV', [25]), (77338, r'CAP\. XXVI', [26]),
      (77407, r'CAP\. XXVIII', [28]), (77417, r'CAP\. XXIX', [29]), (77554, r'Porro vero, inquit', [30]), (77563, r'CAP\. XXXII', [32]), (77600, r'CAP\. XXXIII', [33]),
      (77615, r'XXXIV', [34]), (77620, r'CAP\. XXXV', [35]), (77635, r'Porro reliquorum', [36])]
MG = [(A0 + 1, r'IN SECUNDUM', [2, 3]), (76836, r'ΚΕΦΑΛ', [5]), (76842, r'ΚΕΦΑΛ', [7, 8, 9]), (76855, r'ΚΕΦΑΛ', [10, 11]), (76962, r'ΚΕΦΑΛ', [12, 13]),
      (77051, r'ΚΕΦΑΛ', [14, 15]), (77064, r'ΚΕΦΑΛ', [15]), (77074, r'ΚΕΦΑΛ', [16]), (77109, r'ΚΕΦΑΛ', [17]), (77123, r'ΚΕΦΑΛ', [18, 19]), (77185, r'ΚΕΦΑΛ', [20]),
      (77318, r'ΚΕΦΑΛ', [21, 22, 23, 24]), (77367, r'ΚΕΦΑΛ', [25]), (77372, r'KEMA', [26]), (77441, r'ΚΕΦΑΛ', [28]), (77447, r'ΚΕΦΑΛ', [29]), (77479, r'Καὶ προϊὼν', [30]),
      (77487, r'ΚΕΦΑΛ', [32]), (77529, r'ΚΕΦΑΛ', [33]), (77542, r'ΚΕΦΑΛ', [34]), (77651, r'ΚΕΦΑΛ', [35]), (77667, r'κατὰ τοὺς λοιποὺς', [36])]
for nome, M in (('latim', ML), ('grego', MG)):
    for ln, pat, caps in M:
        assert re.search(pat, L[ln - 1]), (nome, ln, pat, L[ln - 1][:60])
    assert [m[0] for m in M] == sorted(m[0] for m in M)
# o grego de Procópio antes de «Τὴν Σιῶν» (5,2) é 2-3; a nota de 5 começa na linha da «Σιῶν»
isi = next(i for i in range(A0, A0 + 40) if 'Σιῶν' in L[i] or 'Σιὼν' in L[i])
MG.insert(1, (isi + 1, r'', [5]))
MG.sort(key=lambda m: m[0])


def caps_de(tab, i):
    c = None
    for m, _p, cc in tab:
        if i + 1 >= m:
            c = cc
    return c


SEG = {}   # cap -> [(lang, a, b)]
for c, tab in (('G', MG), ('L', ML)):
    for i in range(tab[0][0] - 1, A1):
        if not TXT[c][i]:
            continue
        for cap in caps_de(tab, i):
            lst = SEG.setdefault(cap, [])
            achou = [k for k, x in enumerate(lst) if x[0] == c and i - x[2] <= 12 and i >= x[2]]
            if achou:
                k = achou[-1]
                lst[k] = (c, lst[k][1], i)
            else:
                lst.append((c, i, i))


def coluna(i):
    return int(1209 + (i - A0) * 12 / (A1 - A0))


n, feitos, arqs = 0, [], []
for cap in C.CAPS:
    segs = [s for s in sorted(SEG.get(cap, []), key=lambda s: s[1]) if reg('\n'.join(TXT[s[0]][k] for k in range(s[1], s[2] + 1)), r'\w') > 30]
    if not segs:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in II Paralipomena (PG 87/1, ~1209–1221): nenhuma nota a este capítulo no OCR (a catena é curta: só comenta os caps. 2, 3, 5, 7–21, 24–26, 28–30, 32–36).')
        continue
    partes, cols = [], []
    for lg, a, b in segs:
        t = '\n'.join(TXT[lg][k] for k in range(a, b + 1) if TXT[lg][k])
        partes.append(f'[OCR, linhas {a + 1}–{b + 1}; {"latim (Hamberger)" if lg == "L" else "grego (catena)"}]\n\n{t}')
        cols += [coluna(a), coluna(b)]
    corpo = '\n\n'.join(partes)
    campos = {'Autor': 'Procópio de Gaza (c. 465–528)', 'Obra': 'Commentarii in librum secundum Paralipomenon: Εἰς τὴν δευτέραν τῶν Παραλειπομένων (II Crônicas)', 'Passagem': f'2 Cr {cap}',
              'Edição': f'PG 87/1, c. ~{min(cols)}–{max(cols)} (estimadas; o comentário a II Par. ocupa c. ~1209–1221)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'as notas de verso da catena a este capítulo (latim e grego em blocos separados; o corte por capítulo é feito à mão sobre os lemas, aproximado; o OCR pode deslocar um trecho para o capítulo vizinho)',
              'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('OCR do archive.org: grego (catena) e latim (Hamberger) em blocos; o latim sai legível, o grego com acentos e letras trocados, e as duas colunas se misturam em algumas linhas. Procópio é catena: quase tudo é '
            'Teodoreto (Quaestiones in Paralipomena; ver teodoreto-quaestiones-in-paralipomena.md, grego limpo), com Símaco e Áquila. Os cabeçalhos «CAP.» do latim são de página e o OCR os lê mal (por isso o '
            'corte é pelo conteúdo dos lemas). As notas dos caps. 2–3 (Hiram, medidas do templo) e 7–9 (salmos de Davi, ligna, Joel) vêm juntas; 14–15, 17–18, 21–24 também.')
    C.gravar(cap, 'procopio-commentarii-in-paralipomena', 'Procópio de Gaza, Commentarii in II Paralipomena (II Crônicas)', campos, corpo, nota)
    n += 1
    feitos.append(cap)
    arqs.append(f'{cap:03d}/base/procopio-commentarii-in-paralipomena.md')
    print(f'2 Cr {cap:2d}: {sum(1 for s in segs if s[0]=="G")} blocos gregos + {sum(1 for s in segs if s[0]=="L")} latinos, {len(corpo)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
G.registrar('2cr-gregos-procopio', 'Procópio de Gaza, Commentarii in II Paralipomena (PG 87/1, ~1209–1221, OCR archive.org)', feitos, arqs,
            'OCR do grego ruim; colunas latim/grego intercaladas; corte por capítulo à mão sobre os lemas; 2/3, 7–9, 14/15, 17/18 e 21–24 juntos')
