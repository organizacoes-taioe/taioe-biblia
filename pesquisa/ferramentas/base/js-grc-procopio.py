"""Procópio de Gaza, Commentarii in Octateuchum: Commentarii in Josue (PG 87/1, 993-1042), por capítulo de Josué (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-grc-procopio.py

Baixa UMA vez o OCR do archive.org «patrologiaecurs267unkngoog» (PG 87/1; só o _djvu.txt):
https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt  (cache: proc_lat_djvu.txt, 5 MB; o
mesmo de Números) e grava josue/<ccc>/base/procopio-commentarii-in-iosue.md.

Como é: catena (Orígenes, Cirilo, Teodoreto…) que a PG imprime com o latim de Clauser e, em parte, os escólios gregos em duas colunas;
o OCR intercala as linhas dos dois idiomas (o latim sai bem; o grego, mal, com acentos e letras trocados). O comentário a Josué vai das
linhas ~59572 («COMMENTARII IN JOSUE», col. 993) a ~63424 (começo do prefácio a Juízes, col. 1042; a PG imprime «COMMENTARII IN JUDICES»
no cabeçalho já na col. 1041, mas o texto ainda é de Js 22). **O comentário acaba em Js 22**: não há nada de Js 23 e 24. Sem título de
capítulo nem número de versículo: o texto é cortado em unidades de ~1500 caracteres (em linhas em branco), e cada unidade vai ao capítulo
que mais bate, em ordem (programação dinâmica: o capítulo nunca recua), com a soma de (a) palavras-chave gregas e latinas (KW) e
(b) 4-gramas gregos em comum com a LXX do capítulo (`C.pontuar`, peso 3) e (c) as referências «[VII, 1.]» que Clauser põe no lema latino (peso 25). Aproximado: as fronteiras podem errar por uma unidade.
De Js 7 em diante as fronteiras de capítulo (BORDAS) foram lidas à mão nos lemas e assuntos; antes disso vale a atribuição automática. Procópio pula Js 12, 20, 23 e 24.
As colunas da PG saem dos números dos cabeçalhos, interpoladas (estimadas).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
p = C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')

a0 = next(i for i in range(59000, 60000) if re.search(r'COMMENTAR\S*\s+IN\s+JOSUE', L[i]))
a1 = next(i for i in range(a0 + 3000, a0 + 4500) if 'ἀγνοοῦσι τοῦ παρόντος' in L[i])
a1 = a1 - 2  # antes do cabeçalho do prefácio a Juízes (as 2 linhas anteriores são o cabeçalho e uma linha em branco)

# Fronteiras de capítulo a partir de Js 7, lidas à mão nos lemas de Clauser («[VII, 1.]», «[XXII, 4.]»…) e nos assuntos (linha do OCR → capítulo
# que começa nela). O comentário pula Js 12 e Js 20 e acaba em Js 22; antes de Js 7 vale a atribuição automática (abaixo).
BORDAS = [(61431, 7), (61634, 8), (61656, 9), (61697, 10), (61891, 11), (61964, 13), (62200, 14), (62367, 15), (62797, 16), (62833, 17),
          (62930, 18), (63097, 19), (63203, 21), (63255, 22)]
cortes = {b for b, _ in BORDAS}
blocos, ini, acum = [], a0, 0
for i in range(a0, a1):
    acum += len(L[i]) + 1
    if (i + 1) in cortes or (acum >= 1500 and not L[i].strip()):
        if i + 1 in cortes and i + 1 > ini:
            blocos.append((ini, i + 1))
            ini, acum = i + 1, 0
        elif i + 1 not in cortes:
            blocos.append((ini, i + 1))
            ini, acum = i + 1, 0
if ini < a1:
    blocos.append((ini, a1))

# palavras-chave: as latinas do KW_LAT mais gregas (stems sem sigma final; norm_lat tira acento e põe minúscula)
KWG = {
    1: ['τετελευτηκε', 'διαβηθι', 'ανδριζου', 'ιχνει', 'αντιλιβαν', 'κραταιου', 'ευφρατ'],
    2: ['ρααβ', 'πορν', 'κοκκιν', 'κατασκοπ', 'ιεριχω'],
    3: ['ιορδαν', 'κιβωτ', 'ιερει', 'διαβ'],
    4: ['λιθου', 'δωδεκα', 'γαλγαλ'],
    5: ['περιτομ', 'περιετεμ', 'μαχαιρ', 'πετριν', 'αρχιστρατηγ', 'υποδημα', 'πασχα', 'φασεκ', 'μαννα'],
    6: ['ιεριχω', 'σαλπιγγ', 'τειχ', 'αναθεμα', 'περιεκυκλ'],
    7: ['αχαρ', 'αχαν', 'γαι', 'ψιλην', 'χρυσην', 'αναθεματ', 'αχωρ'],
    8: ['ενεδρ', 'εβαλ', 'γαριζιν', 'γαι', 'θυσιαστηρ'],
    9: ['γαβαων', 'ξυλοκοπ', 'υδροφορ', 'παλαι', 'αρτου'],
    10: ['ηλιος', 'σεληνη', 'ανταιμ', 'γαβαων', 'χαλαζ', 'σπηλαι', 'μακηδα', 'ειστηκει'],
    11: ['ιαβιν', 'μηρων', 'ασωρ', 'ενακιμ', 'ιππου'],
    12: ['βασιλεις', 'τριακοντα'],
    13: ['πρεσβυτ', 'ρουβην', 'γαδ', 'βαλααμ', 'φυλιστι', 'γεσσουρι'],
    14: ['χαλεβ', 'χεβρων', 'εβρων', 'τεσσαρακοντα'],
    15: ['ιουδα', 'αχσα', 'γοθονιηλ', 'κοθονιηλ', 'ιεβουσαι', 'νοτον', 'ρισων'],
    16: ['εφραιμ', 'γαζερ'],
    17: ['μανασσ', 'σαλπααδ', 'θυγατερ', 'αρματα σιδηρ'],
    18: ['σηλω', 'σκηνην', 'βενιαμιν', 'κληρου', 'επτα φυλ'],
    19: ['συμεων', 'ζαβουλων', 'ισσαχαρ', 'ασηρ', 'νεφθαλ', 'δαν', 'θαμνασαχ', 'θαμνας'],
    20: ['φυγαδ', 'φονευ', 'καταφυγ', 'πολεις'],
    21: ['λευιτ', 'λευι', 'κααθ', 'γηρσων', 'μεραρι', 'πολεις', 'κληρων', 'ανατολ'],
    22: ['βωμον', 'ρουβην', 'φινεες', 'μαρτυριον', 'ἡμισου', 'περαν', 'ιορδανου', 'θυσιαστηρι', 'ημισους'],
    23: ['πρεσβυτ', 'γηρα'],
    24: ['συχεμ', 'συχεμ', 'δρυ', 'λιθον', 'οστα'],
}
KW = {c: list(KW_ for KW_ in C.KW_LAT.get(c, [])) + KWG.get(c, []) for c in C.CAPS}


EXTRA = {5: ['gilgal', 'γαλγαλ'], 7: ['achan', 'praevaricati', 'prevaricati', 'prævaricati', 'emecabor', 'chlamydis', 'πλημμελ', 'σιναρ', 'ψιλην'],
         8: ['bethel', 'gaebal', 'gebal', 'ligno gemino', 'cum gaso', 'βαιθηλ', 'γαιβαλ'], 9: ['gabaonit', 'gabaon', 'γαβαων', 'γαδαων'],
         10: ['ioshua', 'solem', 'βεθωρων', 'bethor'], 18: ['silo', 'σηλω', 'tabernacul', 'σκηνην'], 14: ['caleb', 'chaleb', 'hebron']}
for _c, _ks in EXTRA.items():
    KW[_c] = KW[_c] + _ks
REF = re.compile(r'[\[\(\|]\s*([IVXLΥΠΙΧ]{1,6})\s*[,.;]\s*(\d{1,2})')


def refs(t):
    """Capítulos citados por Clauser no lema: «[VII, 1.]» (o OCR confunde Υ/V, Π/II)."""
    out = {}
    for m in REF.finditer(t):
        r = m.group(1).replace('Υ', 'V').replace('Π', 'II').replace('Ι', 'I').replace('Χ', 'X')
        try:
            n = C.romano(r)
        except Exception:
            continue
        if 1 <= n <= 24 and 1 <= int(m.group(2)) <= 70:
            out[n] = out.get(n, 0) + 1
    return out


def pont(t):
    kwn = {c: [C.norm_lat(k) for k in ks] for c, ks in KW.items()}
    nt = C.norm_lat(t)
    s = [sum(min(nt.count(k), 4) for k in kwn[c]) for c in C.CAPS]
    for c, v in C.pontuar(t).items():
        s[c - 1] += 3 * v
    for c, v in refs(t).items():
        s[c - 1] += 25 * min(v, 2)
    return s


def cap_borda(a):
    cs = [c for l, c in BORDAS if l <= a]
    return cs[-1] if cs else None


S = [pont('\n'.join(L[a:b])) for a, b in blocos]
for k, (a, b) in enumerate(blocos):  # antes de 61431: só Js 1–6; depois, o capítulo da fronteira
    cb = cap_borda(a)
    for c in range(24):
        if (cb is None and c >= 6) or (cb is not None and c + 1 != cb):
            S[k][c] = -10 ** 6
N, n, NEG = 24, len(S), -10 ** 9
dp = [[NEG] * N for _ in range(n)]
bp = [[0] * N for _ in range(n)]
for c in range(N):
    dp[0][c] = S[0][c] if c == 0 else NEG
for b in range(1, n):
    melhor, arg = NEG, 0
    for c in range(N):
        if dp[b - 1][c] > melhor:
            melhor, arg = dp[b - 1][c], c
        dp[b][c] = melhor + S[b][c]
        bp[b][c] = arg
c = max(range(N), key=lambda x: dp[n - 1][x])
cap_de = [0] * n
for b in range(n - 1, -1, -1):
    cap_de[b] = c + 1
    c = bp[b][c]

# âncoras de coluna
cab = [i for i in range(a0, a1) if re.search(r'^\s*\d{3,4}\s*$|COMMENTAR', L[i])]
anc = []
for i in range(a0, a1):
    nums = [int(x) for x in re.findall(r'\b(\d{3,4})\b', L[i]) if 990 <= int(x) <= 1045] if len(L[i]) < 40 else []
    if nums:
        anc.append((i, max(nums)))


def linear(linha):
    return 993 + (linha - a0) / (a1 - a0) * (1042 - 993)


mono, ult = [], 0
for i, nn in anc:
    if nn >= ult and abs(nn - linear(i)) <= 6:
        mono.append((i, nn))
        ult = nn
anc = [(a0, 993)] + mono + [(a1, 1042)]


def col(linha):
    for (i0, n0), (i1, n1) in zip(anc, anc[1:]):
        if i0 <= linha <= i1 and i1 > i0:
            return n0 + (n1 - n0) * (linha - i0) / (i1 - i0)
    return linear(linha)


por = {}
for (a, b), cap in zip(blocos, cap_de):
    por.setdefault(cap, []).append((a, b))

n_arq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, 'js-procopio', 'Procópio de Gaza, Commentarii in Josue (PG 87/1, 993–1042): sem unidade atribuída a este capítulo (o comentário acaba em Js 22).' if cap > 22 else
                  'Procópio de Gaza, Commentarii in Josue (PG 87/1, 993–1042): sem unidade atribuída a este capítulo pela heurística (comentário seletivo).')
        continue
    trechos = por[cap]
    a, b = trechos[0][0], trechos[-1][1]
    txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip())
    campos = {
        'Autor': 'Procópio de Gaza (c. 465–528)',
        'Obra': 'Commentarii in Octateuchum: Commentarii in Josue',
        'Passagem': f'Js {cap}; {len(trechos)} unidade(s) de ~1500 caracteres do OCR (atribuição aproximada, ver Nota)',
        'Edição': f'PG 87/1, c. ~{int(col(a))}–{int(col(b))} (estimadas; o comentário a Josué ocupa c. 993–1042)',
        'Fonte': URL,
        'Cobre': 'as unidades de texto atribuídas a este capítulo; pode faltar ou sobrar meia página nas pontas',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('OCR do archive.org (' + OCR + '): grego (escólios) e latim (Clauser) intercalados; o latim sai legível, o grego com acentos e letras '
            'trocados. Procópio é catena (Orígenes, Cirilo, Teodoreto, Nissa…): citar o autor original quando o trecho for o mesmo. Divisão por capítulo '
            'heurística (palavras-chave e 4-gramas da LXX, em ordem): conferir os limites. Para ler o grego, comparar com o OCR '
            '«patrologiae_cursus_completus_gr_vol_087_1». O comentário de Procópio a Josué acaba em Js 22.')
    C.gravar(cap, 'procopio-commentarii-in-iosue', 'Procópio de Gaza, Commentarii in Josue', campos, txt, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {len(trechos)} unid., linhas {a}-{b}, c. ~{int(col(a))}–{int(col(b))}, {len(txt)//1024} KB')
print(n_arq, 'arquivos;', 'blocos:', n, 'linhas', a0, a1)
print('capítulos sem bloco:', [c for c in C.CAPS if c not in por])
C.gravar_extras('js-procopio')
C.finalizar()
