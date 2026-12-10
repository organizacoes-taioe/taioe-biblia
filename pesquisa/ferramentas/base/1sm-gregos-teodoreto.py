"""Teodoreto de Ciro, Quaestiones in libros Regnorum: «Εἰς τὴν πρώτην τῶν Βασιλειῶν» = I Samuel (PG 80, 529–~590), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-gregos-teodoreto.py

Baixa UMA vez o PDF «Quaestiones in libros Regnorum et Paralipomenon.pdf» da «Ψηφιακή Πατρολογία» (khazarzar.skeptik.net, pasta
Theodoretus of Cyrrhus_PG 80-84; em dez/2026 o domínio não resolvia mais, e o PDF veio da cópia do Wayback Machine de 2024-06-19; cache:
teodoreto-reg.pdf). O PDF traz as colunas da PG entre as palavras («80.548»). O livro I é o trecho «ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ» até
«ΕΙΣ ΤΗΝ ΔΕΥΤΕΡΑΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ»: 65 perguntas (Αʹ–ΞΕʹ). MAPA: capítulo(s) de cada pergunta, lido do conteúdo e conferido pela LXX (C.pontuar).
Grava 1samuel/<ccc>/base/teodoreto-quaestiones-in-regnorum.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C

ORIG = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf')
WB = 'http://web.archive.org/web/20240619112846id_/' + ORIG.replace('https://', 'http://')
C.baixar(WB, 'teodoreto-reg.pdf', minimo=100000)
L = C.pdf_linhas('teodoreto-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ'))
b = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΔΕΥΤΕΡΑΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ'))
s = '\n'.join(L[a + 1:b])
ms = list(re.finditer(r'ΕΡΩΤ(?:ΗΣΙΣ|\.)\s*([^\s]+)\s*', s))
assert len(ms) == 65, len(ms)
Q = {k + 1: s[m.start():(ms[k + 1].start() if k + 1 < len(ms) else len(s))].strip() for k, m in enumerate(ms)}
ET = {k + 1: m.group(1).rstrip('.') for k, m in enumerate(ms)}

MAPA = {1: [1], 2: [1], 3: [1, 2], 4: [2], 5: [2], 6: [2], 7: [2, 3], 8: [3], 9: [3], 10: [4, 6], 11: [6], 12: [7], 13: [8], 14: [8],
        15: [9], 16: [9], 17: [9], 18: [10], 19: [10], 20: [10], 21: [10], 22: [10], 23: [11], 24: [9, 12], 25: [12], 26: [13], 27: [13],
        28: [13], 29: [13], 30: [14], 31: [14], 32: [15], 33: [15], 34: [15], 35: [16], 36: [16], 37: [16], 38: [16], 39: [16], 40: [17],
        41: [17], 42: [17], 43: [17], 44: [18], 45: [18], 46: [18], 47: [18], 48: [18], 49: [19], 50: [19], 51: [20], 52: [21], 53: [21],
        54: [21], 55: [21], 56: [24], 57: [24], 58: [25], 59: [25], 60: [26], 61: [26], 62: [28], 63: [28], 64: [28], 65: [30]}
assert sorted(MAPA) == list(range(1, 66))
ROT = {}
for q in Q:
    ROT[q] = re.sub(r'^ΕΡΩΤ(?:ΗΣΙΣ|\.)\s*\S+\s*', '', Q[q])[:90].split('\n')[0].rstrip(' ;·,') + '…'

for q in Q:  # conferência pela LXX
    pt = sorted(C.pontuar(Q[q]).items(), key=lambda x: -x[1])[:3]
    if pt and pt[0][0] not in MAPA[q]:
        print(f'  AVISO pergunta {q} ({ET[q]}) mapa {MAPA[q]} LXX {pt}')

por = {c: [] for c in C.CAPS}
for q, caps in MAPA.items():
    for c in caps:
        por[c].append(q)
n = 0
for cap in C.CAPS:
    qs = por[cap]
    if not qs:
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in libros Regnorum (65 perguntas sobre I Samuel): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in I Regnorum, pergunta {ET[q]}]**\n\n{Q[q]}' for q in qs)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in libros Regnorum et Paralipomenon: Εἰς τὴν πρώτην τῶν Βασιλειῶν (I Samuel)',
        'Passagem': f'1 Sm {cap}; perguntas ' + ', '.join(ET[q] for q in qs),
        'Edição': 'PG 80, 529–~592 (as colunas aparecem no texto, «80.548»)',
        'Fonte': ORIG + ' (domínio fora do ar em 2026-12; baixado da cópia do Wayback Machine, ' + WB + ')',
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo, cada uma com a resposta (pergunta → capítulo lido do conteúdo, aproximado; a pergunta pode tratar também de capítulo vizinho)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG 80 (domínio público); o OCR/digitação deixa hífens e espaços no meio das palavras '
            '(«προ φήτου»). Teodoreto cita aqui Áquila, Símaco, Diodoro; a numeração é a da LXX/Vulgata (I Reg.).')
    C.gravar(cap, 'teodoreto-quaestiones-in-regnorum', 'Teodoreto de Ciro, Quaestiones in I Regnorum (I Samuel)', campos, corpo, nota)
    n += 1
    print(f'1 Sm {cap:2d}: {[ET[q] for q in qs]}  {len(corpo)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
