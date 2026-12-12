"""Teodoreto de Ciro, Quaestiones in libros Regnorum: «Εἰς τὴν δευτέραν τῶν Βασιλειῶν» = II Samuel (PG 80, ~592–668), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-gregos-teodoreto.py

Mesmo PDF «Quaestiones in libros Regnorum et Paralipomenon.pdf» da «Ψηφιακή Πατρολογία» do script de I Samuel (cache teodoreto-reg.pdf; Wayback Machine 2024-06-19, khazarzar fora do ar).
O livro II é o trecho «ΕΙΣ ΤΗΝ ΔΕΥΤΕΡΑΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ» até «ΕΙΣ ΤΗΝ ΤΡΙΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ»: 45 perguntas (Αʹ–ΜΕʹ). MAPA: capítulo(s) de cada pergunta, lido do conteúdo e
conferido pela LXX (C.pontuar), também por trechos das perguntas longas (a ΚΔʹ trata de 2 Sm 10–12; a ΚΗʹ, de 13–15; a ΜΓʹ, de 21–23). A ΜΕʹ termina falando do banquete de Adonias (1 Rs 1).
Grava 2samuel/<ccc>/base/teodoreto-quaestiones-in-regnorum.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C

ORIG = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf')
WB = 'http://web.archive.org/web/20240619112846id_/' + ORIG.replace('https://', 'http://')
C.baixar(WB, 'teodoreto-reg.pdf', minimo=100000)
L = C.pdf_linhas('teodoreto-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΔΕΥΤΕΡΑΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ'))
b = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΤΡΙΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ'))
s = '\n'.join(L[a + 1:b])
ms = list(re.finditer(r'ΕΡΩΤ(?:ΗΣΙΣ|\.)\s*([^\s]+)\s*', s))
assert len(ms) == 45, len(ms)
Q = {k + 1: s[m.start():(ms[k + 1].start() if k + 1 < len(ms) else len(s))].strip() for k, m in enumerate(ms)}
ET = {k + 1: m.group(1).rstrip('.') for k, m in enumerate(ms)}

MAPA = {1: [1], 2: [1], 3: [1], 4: [1], 5: [1], 6: [1], 7: [1], 8: [2], 9: [2], 10: [2], 11: [3], 12: [3], 13: [3], 14: [3], 15: [5], 16: [5], 17: [5],
        18: [5], 19: [6], 20: [6], 21: [7], 22: [8], 23: [8, 9], 24: [10, 11, 12], 25: [12], 26: [12], 27: [12], 28: [13, 14, 15], 29: [15], 30: [15, 16, 17],
        31: [16], 32: [17], 33: [18], 34: [18], 35: [19], 36: [19], 37: [19], 38: [20], 39: [20], 40: [20], 41: [20], 42: [21], 43: [21, 22, 23],
        44: [23], 45: [24]}
assert sorted(MAPA) == list(range(1, 46))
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
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in libros Regnorum (45 perguntas sobre II Samuel): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in II Regnorum, pergunta {ET[q]}]**\n\n{Q[q]}' for q in qs)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in libros Regnorum et Paralipomenon: Εἰς τὴν δευτέραν τῶν Βασιλειῶν (II Samuel)',
        'Passagem': f'2 Sm {cap}; perguntas ' + ', '.join(ET[q] for q in qs),
        'Edição': 'PG 80, ~592–668 (as colunas aparecem no texto, «80.548»)',
        'Fonte': ORIG + ' (domínio fora do ar em 2026-12; baixado da cópia do Wayback Machine, ' + WB + ')',
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo, cada uma com a resposta (pergunta → capítulo lido do conteúdo, aproximado; a pergunta pode tratar também de capítulo vizinho)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG 80 (domínio público); o OCR/digitação deixa hífens e espaços no meio das palavras '
            '(«προ φήτου»). Teodoreto cita aqui Áquila, Símaco, Diodoro; a numeração é a da LXX/Vulgata (II Reg.).')
    C.gravar(cap, 'teodoreto-quaestiones-in-regnorum', 'Teodoreto de Ciro, Quaestiones in II Regnorum (II Samuel)', campos, corpo, nota)
    n += 1
    print(f'2 Sm {cap:2d}: {[ET[q] for q in qs]}  {len(corpo)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
