"""Procópio de Gaza, Commentarii in librum primum Paralipomenon: «Εἰς τὴν πρώτην τῶν Παραλειπομένων» (PG 87/1, c. 1201–1208), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1cr-gregos-procopio.py

Mesmo OCR do archive.org dos scripts de Samuel e Reis (patrologiaecurs267unkngoog, PG 87/1; _djvu.txt; o baixar o acha em cache/1samuel). O comentário a I Par. vai da linha «IN PRIMUM LIBRUM PARALIPOMENON»
(76192) até «IN SECUNDUM LIBRUM PARALIPOMENON» (76804): proêmio (resumo do livro, sobretudo os caps. 1–10, em prosa) e depois notas de verso ao livro, sobretudo de Teodoreto (a mesma matéria da Pergunta 1 e do comentário
corrido); grego (catena) e latim (Lavater) em colunas que o OCR intercala. FRONTEIRAS: títulos «CAP. n» do latim e «ΚΕΦΑΛ. n'» do grego (LXX = NV nos caps. 11–29; o OCR leu os dois «CAP. XXII» e os dois «CAP. XXVII»
do latim: o 2.º é 23 (com o 24) e 28; o grego «ΚΙ'» é 23); no proêmio, âncoras por palavra (Natã, Rúben, Coré, cativeiro, sepultura de Saul). Notas de Lavater/catena para os caps. 1–10 só no proêmio.
OCR do grego ruim, o latim sai legível. Grava 1cronicas/<ccc>/base/procopio-commentarii-in-paralipomena.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_gregos as G, _1cronicas_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(G.garantir(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(76150, 76250) if 'IN PRIMUM LIBRUM PARALIPOMENON' in L[i])      # índice 0-based
A1 = next(i for i in range(76700, 76900) if 'IN SECUNDUM LIBRUM PARALIPOMENON' in L[i])
print('linhas (1-based)', A0 + 1, A1)
reg = lambda s, rx: len(re.findall(rx, s))
G_RX, L_RX = '[Ͱ-Ͽἀ-῿]', '[A-Za-z]'


def divide(l):
    """Separa a linha do OCR em (grego, latim) pelas palavras: as duas colunas se misturam na mesma linha."""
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
for i in range(A0 - 45, A1):
    LG[i], LL[i] = divide(L[i])
    if reg(LG[i], r'\w') < 4:
        LG[i] = ''
    if reg(LL[i], r'\w') < 4:
        LL[i] = ''
TXT = {'G': LG, 'L': LL, 'R': {i: L[i] for i in range(A0 - 45, A1)}}
R = list(range(A0, A1))
# marcadores (fim do proêmio = antes do «CAP. XI»)
def acha(rx, de=A0, ate=A1, lang='L', flags=0):
    for i in range(max(de, A0 - 45), ate):
        if re.search(rx, TXT[lang][i], flags):
            return i
    return None

FIM_PRO = acha(r'^\s*CAP\. XI\.', lang='L')
assert FIM_PRO
# latim: (índice de início, capítulos)
ML = [(acha(r'PROOEMIUM', lang='L'), [1]), (acha(r'Discimus hinc', lang='L'), [2, 3]), (acha(r'Ruben, eo quod|Ad.\s*$', lang='L'), [5]),
      (acha(r'seditiosum Core', lang='L'), [6]), (acha(r'Preterea historicus', lang='L'), [9]), (acha(r'Sepultura quoque Saulis', lang='L'), [10]),
      (FIM_PRO, [11]), (acha(r'^\s*CAP\. XII\.', lang='L'), [12]), (acha(r'^\s*CAP\. XIII\.', lang='L'), [13]), (acha(r'^\s*CAP\. XV\.', lang='L'), [15]),
      (acha(r'^\s*CAP\. XVI\.', lang='L'), [16]), (acha(r'Quomodo igitur David in', lang='L'), [21]), (acha(r'^\s*CAP\. XXII\.\s*$', lang='L'), [22])]
i23 = acha(r'^\s*CAP\. XXII\. ?.{0,3}$', de=ML[-1][0] + 3, lang='L')
ML += [(i23, [23, 24]), (acha(r'^\s*CAP\. XXV\.', lang='L'), [25]), (acha(r'^\s*CAP\. XXVI\.', lang='L'), [26]), (acha(r'^\s*CAP\. XXVII\.', lang='L'), [27])]
i28 = acha(r'^\s*CAP\. XXVII\.', de=ML[-1][0] + 2, lang='L')
ML += [(i28, [28]), (acha(r'^\s*CAP\. XXIX\.', lang='L'), [29])]
# grego
MG = [(acha(r'ΠΡΟΟΙΜΙΟΝ', lang='G') or A0, [1]), (acha(r'Ναθ[άαὰ]ν', lang='G'), [2, 3]), (acha(r'Ῥουθ[ὴη]ν|Ρουθ[ὴη]ν|πρωτατοχ|πρωτοτοκ', lang='G'), [5]),
      (acha(r'Κορὲ τῷ|ἑπαναστὰς Κορὲ|Κορὲ', lang='G'), [6]), (acha(r'αἰχμαλω', de=A0 + 20, lang='G'), [9]), (acha(r'τάφου Σαοὺλ', lang='G'), [10]),
      (acha(r'ΚΕΦ[ΛΑ]+\.\s*[ΙΙ][ΛΑ][’\'΄]', lang='G'), [11]), (acha(r'ΚΕΦ[ΛΑ]+\.\s*IB', lang='R'), [12]), (acha(r'ΚΕΦ[ΛΑ]+\.\s*II', lang='R'), [13]),
      (acha(r'ΚΕΦ[ΛΑ]+\.\s*ΙΕ', lang='R'), [15]), (acha(r'ΚΕΦ[ΛΑ]+\.\s*IG', lang='R'), [16]), (acha(r'Πῶς οὖν θυσιαστήριον', lang='G'), [21]),
      (acha(r'Ὅτι αἵματα πολλὰ', lang='G'), [22]), (acha(r'ΚΕΦ[ΛΑ]+\.\s*ΚΙ', lang='R'), [23, 24]), (acha(r'ΚΕΦ[ΛΑ]+\.\s*KE', lang='R'), [25]),
      (acha(r'ΚΕΦ[ΛΑ]+\.\s*KG', lang='R'), [26]), (acha(r'ΚΕΦ[ΛΑ]+\.\s*KZ', lang='R'), [27]),
      (acha(r'ΚΕΦ[ΛΑ]+\.\s*KH', lang='R'), [28]), (acha(r'ΚΕΦ[ΛΑ]+\.\s*K8', lang='R'), [29])]
for nome, M in (('latim', ML), ('grego', MG)):
    print(nome, [(None if m[0] is None else m[0] + 1, m[1]) for m in M])
    assert all(m[0] is not None for m in M), [m for m in M if m[0] is None]
    assert [m[0] for m in M] == sorted(m[0] for m in M), 'marcadores fora de ordem'


def caps_de(tab, i):
    c = None
    for m, cc in tab:
        if i >= m:
            c = cc
    return c

# linhas do grego do proêmio que vêm antes do título latino (PROÊMIO grego começa por volta de A0+4)
SEG = {}   # cap -> [(lang, a, b)]
for c, tab in (('G', MG), ('L', ML)):
    for i in range(tab[0][0], A1):
        if not TXT[c][i]:
            continue
        for cap in caps_de(tab, i):
            lst = SEG.setdefault(cap, [])
            achou = [k for k, x in enumerate(lst) if x[0] == c and i - x[2] <= 6 and i >= x[2]]
            if achou:
                k = achou[-1]
                lst[k] = (c, lst[k][1], i)
            else:
                lst.append((c, i, i))


def coluna(i):
    return int(1201 + (i - A0) * 8 / (A1 - A0))


n, feitos, arqs = 0, [], []
for cap in C.CAPS:
    segs = [s for s in sorted(SEG.get(cap, []), key=lambda s: s[1]) if reg('\n'.join(TXT[s[0]][k] for k in range(s[1], s[2] + 1)), r'\w') > 30]
    if not segs:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in I Paralipomena (PG 87/1, ~1201–1208): nenhuma nota a este capítulo no OCR (a catena é curta e só comenta os caps. 1–6, 9–13, 15, 16, 21–29).')
        continue
    partes, cols = [], []
    for lg, a, b in segs:
        t = '\n'.join(TXT[lg][k] for k in range(a, b + 1) if TXT[lg][k])
        partes.append(f'[OCR, linhas {a + 1}–{b + 1}; {"latim (Lavater)" if lg == "L" else "grego (catena)"}]\n\n{t}')
        cols += [coluna(a), coluna(b)]
    corpo = '\n\n'.join(partes)
    campos = {'Autor': 'Procópio de Gaza (c. 465–528)', 'Obra': 'Commentarii in librum primum Paralipomenon: Εἰς τὴν πρώτην τῶν Παραλειπομένων (I Crônicas)', 'Passagem': f'1 Cr {cap}',
              'Edição': f'PG 87/1, c. ~{min(cols)}–{max(cols)} (estimadas; o comentário a I Par. ocupa c. ~1201–1208)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'os trechos da catena a este capítulo (latim de Lavater e grego em blocos separados; para os caps. 1–10 só o proêmio, cortado por palavra-âncora; o OCR pode deslocar um trecho para o capítulo vizinho)',
              'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('OCR do archive.org: grego (catena) e latim (Lavater) em blocos; o latim sai legível, o grego com acentos e letras trocados, e as duas colunas se misturam em algumas linhas. Procópio é catena: quase tudo é '
            'Teodoreto (Quaestiones in Paralipomena; ver teodoreto-quaestiones-in-paralipomena.md, grego limpo), com Áquila e Símaco. Os dois «CAP. XXII» e os dois «CAP. XXVII» do latim foram '
            'lidos como 22/23-24 e 27/28; o «ΚΙ\'» do grego é o 23.')
    C.gravar(cap, 'procopio-commentarii-in-paralipomena', 'Procópio de Gaza, Commentarii in I Paralipomena (I Crônicas)', campos, corpo, nota)
    n += 1
    feitos.append(cap)
    arqs.append(f'{cap:03d}/base/procopio-commentarii-in-paralipomena.md')
    print(f'1 Cr {cap:2d}: {sum(1 for s in segs if s[0]=="G")} blocos gregos + {sum(1 for s in segs if s[0]=="L")} latinos, {len(corpo)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
G.registrar('1cr-gregos-procopio', 'Procópio de Gaza, Commentarii in I Paralipomena (PG 87/1, ~1201–1208, OCR archive.org)', feitos, arqs,
            'OCR do grego ruim; colunas latim/grego intercaladas; caps. 1–10 só pelo proêmio, por âncoras; 23/24 juntos')
