"""Teodoreto de Ciro, Quaestiones in Octateuchum: Quaestiones in Judices (PG 80, ~col. 485 ss.), por capítulo de Juízes (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-teodoreto.py

Baixa UMA vez o PDF da «Ψηφιακή Πατρολογία» (khazarzar), o mesmo de Josué (cache: teodoreto-qoct.pdf; fica) e escreve
juizes/<ccc>/base/teodoreto-quaestiones-in-iudices.md.
O PDF segue a ed. Fernández Marcos–Sáenz-Badillos (Madri 1979), sem colunas da PG: números soltos («290», «301») são páginas dessa edição.
Trecho: da linha «QUAESTIONES IN JUDICES» à «QUAESTIONES IN RUTH»; 28 perguntas em algarismos romanos. MAPA: capítulo(s) de Juízes (NV) de
cada pergunta, lido do conteúdo (o proêmio: I–II tratam do título do livro e de Jerusalém, Jz 1,8.21).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in Octateuchum.pdf')
C.baixar(URL, 'teodoreto-qoct.pdf', minimo=1000)
L = C.pdf_linhas('teodoreto-qoct.pdf')
a = next(i for i, l in enumerate(L) if re.match(r'^\d+\s+QUAESTIONES IN JUDICES', l))
b = next(i for i in range(a + 1, len(L)) if re.match(r'^\d+\s+QUAESTIONES IN RUTH', L[i]))
txt = '\n'.join(L[a + 1:b])
pos, esp = [], 1
for m in re.finditer(r'(?:(?<=\s)|^)\{?([IVXL]{1,7})(?:[ \t]+|$)', txt, re.M):
    try:
        n = C.romano(m.group(1))
    except Exception:
        continue
    if n == esp:
        pos.append((n, m.start()))
        esp += 1
assert len(pos) == 28, len(pos)
Q = {}
for k, (n, p) in enumerate(pos):
    Q[n] = txt[p:(pos[k + 1][1] if k + 1 < len(pos) else len(txt))].strip().lstrip('{')

MAPA = {1: [1], 2: [1], 3: [1], 4: [1], 5: [1], 6: [1], 7: [1, 2], 8: [3], 9: [1, 3], 10: [4], 11: [4], 12: [4], 13: [6], 14: [6],
        15: [6], 16: [7], 17: [8], 18: [9, 10], 19: [12], 20: [11], 21: [13, 14], 22: [14], 23: [15], 24: [17], 25: [17], 26: [18],
        27: [20], 28: [21]}
ROT = {1: 'I o título «Juízes» e o sentido do livro', 2: 'II Jerusalém tomada e reconstruída (Jz 1,8.21)', 3: 'III Js 15,19: «dá-me uma bênção» (Axa, Jz 1,15)',
       4: 'IV Jobab, cunhado de Moisés (Jz 1,16)', 5: 'V a «cidade das palmeiras» (Jz 1,16)', 6: 'VI Jz 1,19 (Judá e Recab)',
       7: 'VII por que não tomaram todas as cidades; o anjo em Bocim (Jz 1,27–2,19)', 8: 'VIII Jz 3,1-4 (as nações deixadas para provar Israel)',
       9: 'IX Otoniel, irmão de Caleb e filho de Cenez (Jz 3,9; 1,13)', 10: 'X Jabin, rei de Hasor (Jz 4,2)', 11: 'XI Hasor queimada e reconstruída (Jz 4)',
       12: 'XII Débora profetisa (Jz 4,4)', 13: 'XIII Jz 6,14 («vai com essa tua força»)', 14: 'XIV o novilho de Baal (Jz 6,25)', 15: 'XV o velo e o orvalho (Jz 6,36-40)',
       16: 'XVI os que bebem como cão (Jz 7,5)', 17: 'XVII o efod de Gedeão (Jz 8,27)', 18: 'XVIII «semeou-a de sal» (Jz 9,45) e a opressão amonita (Jz 10,6-16)',
       19: 'XIX «dizei Chibolet» (Jz 12,6)', 20: 'XX o voto de Jefté e a filha (Jz 11,30-40)', 21: 'XXI Sansão e a graça do Espírito (Jz 13–14)',
       22: 'XXII o mel no leão morto (Jz 14,8-9)', 23: 'XXIII as raposas de Sansão (Jz 15,4)', 24: 'XXIV o efod e os terafim de Micas (Jz 17,5)',
       25: 'XXV o levita de Belém de Judá (Jz 17,7)', 26: 'XXVI «no vale de Bet-Recob», Jônatas, filho de Gérson (Jz 18,28-30)',
       27: 'XXVII Israel vencido apesar do zelo (Jz 20)', 28: 'XXVIII o rapto das moças de Silo (Jz 21,19-23)'}


def rom(n):
    r = ''
    for v, sy in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            r += sy
            n -= v
    return r


for q in Q:  # conferência pela LXX
    pt = sorted(C.pontuar(Q[q]).items(), key=lambda x: -x[1])[:3]
    print(f'  {rom(q):>6} → {MAPA[q]}  LXX: {pt}')

por = {c: [] for c in C.CAPS}
for q, caps in MAPA.items():
    for c in caps:
        por[c].append(q)
n_arq = 0
for cap in C.CAPS:
    qs = por[cap]
    if not qs:
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in Iudices (28 perguntas): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in Iudices, pergunta {rom(q)}]**\n\n{Q[q]}' for q in qs)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in Octateuchum: Quaestiones in Iudices',
        'Passagem': f'Jz {cap}; ' + '; '.join(ROT[q] for q in qs),
        'Edição': 'PG 80 (as colunas não vêm no PDF); texto da ed. Fernández Marcos–Sáenz-Badillos, Madri 1979',
        'Fonte': URL,
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo (cada uma com a resposta curta; pergunta → capítulo lido do conteúdo, aproximado nas VII, IX, XVIII, XXI)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('O PDF da «Ψηφιακή Πατρολογία» (Univ. do Egeu) segue a edição moderna (1979), que pode ter direito autoral: citação curta na publicação; '
            'o texto da PG 80 (domínio público) é equivalente. Números soltos no texto (290, 301…) são páginas dessa edição, não colunas da PG; os '
            'algarismos romanos no começo de cada pergunta são do livro. A pergunta VII é longa e trata de Jz 1 e de Jz 2 (anjo em Bocim): cortar a parte do capítulo.')
    C.gravar(cap, 'teodoreto-quaestiones-in-iudices', 'Teodoreto de Ciro, Quaestiones in Iudices', campos, corpo, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: {[rom(q) for q in qs]}  {len(corpo)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
