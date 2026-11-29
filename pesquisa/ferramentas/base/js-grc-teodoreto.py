"""Teodoreto de Ciro, Quaestiones in Octateuchum: Quaestiones in Iesum Nave (PG 80, 457-?), por capítulo de Josué (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-grc-teodoreto.py

Baixa UMA vez o PDF da «Ψηφιακή Πατρολογία» (khazarzar):
https://khazarzar.skeptik.net/pgm/PG_Migne/Theodoretus%20of%20Cyrrhus_PG%2080-84/Quaestiones%20in%20Octateuchum.pdf
para pesquisa/cache/josue/teodoreto-qoct.pdf (e grava o texto .txt; o PDF fica, é o mesmo de Números) e escreve
josue/<ccc>/base/teodoreto-quaestiones-in-iosue.md.

O PDF segue a ed. Fernández Marcos–Sáenz-Badillos (Madri 1979), sem colunas da PG: os números soltos («269», «284») são páginas dessa
edição. O trecho de Josué vai da linha «QUAESTIONES IN JOSUAM» à «QUAESTIONES IN JUDICES» do texto extraído (pdf_linhas). Há um proêmio
sem número (o lema Js 1,1 e Moisés/Jesus como tipos) e as perguntas I–XX, numeradas no corpo; MAPA dá o(s) capítulo(s) de Josué (NV)
de cada uma, lido da pergunta. A pergunta XIX (cidades levíticas, Js 21) continua sem título nos altares de Js 22 e nos discursos
finais de Js 23 e 24: entra nos quatro. Quando uma pergunta serve a dois capítulos, entra nos dois.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in Octateuchum.pdf')
C.baixar(URL, 'teodoreto-qoct.pdf', minimo=1000)
L = C.pdf_linhas('teodoreto-qoct.pdf')

a = next(i for i, l in enumerate(L) if re.match(r'^\d+\s+QUAESTIONES IN JOSUAM', l))
b = next(i for i in range(a + 1, len(L)) if re.match(r'^\d+\s+QUAESTIONES IN JUDICES', L[i]))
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
assert len(pos) == 20, len(pos)
Q = {0: txt[:pos[0][1]].strip()}
fins = [p for n, p in pos[1:]] + [len(txt)]
for (n, p), f in zip(pos, fins):
    Q[n] = txt[p:f].strip().lstrip('{')

MAPA = {0: [1], 1: [1], 2: [1], 3: [5], 4: [5], 5: [5], 6: [5], 7: [6], 8: [2, 6], 9: [6], 10: [7], 11: [8], 12: [8, 10], 13: [9],
        14: [10], 15: [11], 16: [13, 14, 15], 17: [14, 15], 18: [19], 19: [21, 22, 23, 24], 20: [24]}
ROT = {0: 'proêmio (lema Js 1,1; Moisés e Jesus como tipos)', 1: 'I Js 1,1 (o «ministro» de Moisés)', 2: 'II Js 1,3-4 (a terra prometida, o Antilíbano)',
       3: 'III Js 5,2 (circuncidou «pela segunda vez»)', 4: 'IV Js 5,2-3 (facas de pedra)', 5: 'V Js 5,13-14 (o chefe do exército do Senhor)',
       6: 'VI Js 5,15 (descalça as sandálias)', 7: 'VII Js 6 (Jericó posta sob anátema)', 8: 'VIII Raab (Js 2; 6,25)', 9: 'IX Js 6,26 (a maldição)',
       10: 'X Js 7 (Acã)', 11: 'XI Js 8 (a emboscada de Hai)', 12: 'XII o extermínio e os reis enforcados (Js 8,29; 10,24)',
       13: 'XIII Js 9 (os gabaonitas lenhadores)', 14: 'XIV Js 10,13 (o livro «achado»; o sol)', 15: 'XV Js 11,20 (o endurecimento)',
       16: 'XVI Moisés e Josué repartem as sortes (Js 13–15)', 17: 'XVII Js 14,6-15 (Caleb e Hebron)', 18: 'XVIII Js 19,49-50 (Timnat-Será de Josué)',
       19: 'XIX Js 21 (as cidades dos sacerdotes) e, sem título, Js 22 (o altar), Js 23 (a exortação) e Js 24,1-25 (Siquém)', 20: 'XX Js 24,26-27 (a pedra testemunha)'}


def rom(n):
    r = ''
    for v, sy in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            r += sy
            n -= v
    return r


por = {c: [] for c in C.CAPS}
for q, caps in MAPA.items():
    for c in caps:
        por[c].append(q)
n_arq = 0
for cap in C.CAPS:
    qs = por[cap]
    if not qs:
        C.ausente(cap, 'js-teodoreto', 'Teodoreto de Ciro, Quaestiones in Iesum Nave (20 perguntas): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in Iesum Nave, {"proêmio" if q == 0 else "pergunta " + rom(q)}]**\n\n{Q[q]}' for q in qs)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in Octateuchum: Quaestiones in Iesum Nave (in Josuam)',
        'Passagem': f'Js {cap}; ' + '; '.join(ROT[q] for q in qs),
        'Edição': 'PG 80 (as colunas não vêm no PDF); texto da ed. Fernández Marcos–Sáenz-Badillos, Madri 1979',
        'Fonte': URL,
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo (cada uma com a resposta curta)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('O PDF da «Ψηφιακή Πατρολογία» (Univ. do Egeu) segue a edição moderna (1979), que pode ter direito autoral: citação curta na publicação; '
            'o texto da PG 80 (domínio público) é equivalente. Números soltos no texto (269, 284…) são páginas dessa edição, não colunas da PG; os '
            'algarismos romanos no começo de cada pergunta são do livro. A pergunta XIX é longa (Js 21–24 numa só resposta): cortar a parte do capítulo.')
    C.gravar(cap, 'teodoreto-quaestiones-in-iosue', 'Teodoreto de Ciro, Quaestiones in Iesum Nave', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {[("pr" if q == 0 else rom(q)) for q in qs]}  {len(corpo)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('js-teodoreto')
C.finalizar()
