"""Teodoreto de Ciro, Quaestiones in libros Regnorum: «Εἰς τὴν τρίτην τῶν Βασιλειῶν» = I Reis (3 Reinos; PG 80, ~665–760), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-gregos-teodoreto.py

Mesmo PDF «Quaestiones in libros Regnorum et Paralipomenon.pdf» da «Ψηφιακή Πατρολογία» dos scripts de 1 e 2 Samuel (cache teodoreto-reg.pdf; Wayback Machine 2024-06-19; khazarzar fora do ar).
O livro III é o trecho «ΕΙΣ ΤΗΝ ΤΡΙΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ» até «ΕΙΣ ΤΗΝ ΤΕΤΑΡΤΗΝ»: 68 perguntas. MAPA: capítulo(s) NV de cada pergunta, lido do conteúdo
e conferido pela LXX (C.pontuar). Numeração hebraica (a LXX/Vg 4,21-34 = hebr. 5,1-14).
Grava 1reis/<ccc>/base/teodoreto-quaestiones-in-regnorum.md.
Se o PDF não estiver em cache/1reis, o baixar o acha em cache/1samuel (ou baixa do Wayback).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

ORIG = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf')
WB = 'http://web.archive.org/web/20240619112846id_/' + ORIG.replace('https://', 'http://')
C.baixar(WB, 'teodoreto-reg.pdf', minimo=100000)
L = C.pdf_linhas('teodoreto-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΤΡΙΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ'))
b = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΤΕΤΑΡΤΗΝ'))
s = '\n'.join(L[a + 1:b])
ms = list(re.finditer(r'ΕΡΩΤ(?:ΗΣΙΣ|\.)\s*([^\s]+)\s*', s))
assert len(ms) == 68, len(ms)
Q = {k + 1: s[m.start():(ms[k + 1].start() if k + 1 < len(ms) else len(s))].strip() for k, m in enumerate(ms)}

MAPA = {1: [1], 2: [1], 3: [1], 4: [2], 5: [2], 6: [2], 7: [2], 8: [2], 9: [2], 10: [5], 11: [4], 12: [3], 13: [3], 14: [3], 15: [4], 16: [4, 5], 17: [5], 18: [5],
        19: [9], 20: [5], 21: [5], 22: [6], 23: [5, 6], 24: [6], 25: [7], 26: [7], 27: [8], 28: [8], 29: [8], 30: [8, 9], 31: [9], 32: [9], 33: [10], 34: [10], 35: [10],
        36: [10, 11], 37: [11], 38: [11], 39: [12], 40: [12], 41: [12], 42: [12, 14], 43: [12, 13], 44: [13], 45: [12, 14], 46: [14], 47: [15], 48: [15], 49: [14],
        50: [16], 51: [17], 52: [17], 53: [17], 54: [17], 55: [18], 56: [18], 57: [18], 58: [18], 59: [19], 60: [19], 61: [21], 62: [20, 21], 63: [20], 64: [20],
        65: [20], 66: [20], 67: [22], 68: [22]}
assert sorted(MAPA) == list(range(1, 69))
for q in Q:  # conferência pela LXX (avisos só informativos; muitas perguntas são curtas e sem 4-grama)
    pt = sorted(C.pontuar(Q[q]).items(), key=lambda x: -x[1])[:3]
    if pt and pt[0][1] >= 5 and pt[0][0] not in MAPA[q]:
        print(f'  AVISO pergunta {q} mapa {MAPA[q]} LXX {pt}')
por = {c: [] for c in C.CAPS}
for q, caps in MAPA.items():
    for c in caps:
        por[c].append(q)
n = 0
for cap in C.CAPS:
    qs = por[cap]
    if not qs:
        C.ausente(cap, 'gregos', 'Teodoreto de Ciro, Quaestiones in libros Regnorum (68 perguntas sobre III Regum): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in III Regnorum, pergunta {q}]**\n\n{Q[q]}' for q in qs)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in libros Regnorum et Paralipomenon: Εἰς τὴν τρίτην τῶν Βασιλειῶν (I Reis)',
        'Passagem': f'1 Rs {cap}; perguntas ' + ', '.join(map(str, qs)),
        'Edição': 'PG 80, ~665–760 (as colunas aparecem no texto, «80.669»)',
        'Fonte': ORIG + ' (fora do ar em 2026-12; baixado da cópia do Wayback Machine, ' + WB + ')',
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo, cada uma com a resposta (pergunta → capítulo lido do conteúdo, aproximado; a pergunta pode tratar também de capítulo vizinho; numeração hebraica)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG 80 (domínio público); a digitação deixa hífens e espaços no meio das palavras '
            '(«προ φήτου»), e o número de algumas perguntas sai solto («Κ ʹ»). Teodoreto cita aqui Áquila, Símaco, Josefo; numeração da LXX (III Reg.).')
    C.gravar(cap, 'teodoreto-quaestiones-in-regnorum', 'Teodoreto de Ciro, Quaestiones in III Regnorum (I Reis)', campos, corpo, nota)
    n += 1
    print(f'1 Rs {cap:2d}: perguntas {qs}  {len(corpo)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
