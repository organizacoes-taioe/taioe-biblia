"""Teodoreto de Ciro, Quaestiones in libros Regnorum: «Εἰς τὴν τετάρτην τῶν Βασιλειῶν» = II Reis (4 Reinos; PG 80, ~737–801), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2rs-gregos-teodoreto.py

Mesmo PDF «Quaestiones in libros Regnorum et Paralipomenon.pdf» da «Ψηφιακή Πατρολογία» dos scripts de 1 e 2 Samuel e 1 Reis (cache teodoreto-reg.pdf; Wayback Machine 2024-06-19; khazarzar fora do ar).
O livro IV é o trecho «ΕΙΣ ΤΗΝ ΤΕΤΑΡΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ» até o fim do volume dos Paralipômenos: 57 perguntas (Αʹ a ΝΖʹ). MAPA: capítulo(s) NV de cada pergunta, lido do
conteúdo (as perguntas seguem a ordem do livro) e conferido pela LXX onde ela é citada (C.pontuar). Numeração hebraica. A pergunta 19 (ariōth) traz também Naamã (cap. 5) e o machado (6,1-7);
a 52, o cerco de Senaquerib e a doença de Ezequias (19–20); a 54, o fim de Manassés e Josias (22); a 49, o fim do reino do Norte (17) e Ezequias (18).
Grava 2reis/<ccc>/base/teodoreto-quaestiones-in-regnorum.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_gregos as G, _2reis_comum as C

ORIG = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf')
WB = 'http://web.archive.org/web/20240619112846id_/' + ORIG.replace('https://', 'http://')
G.garantir(WB, 'teodoreto-reg.pdf', minimo=100000)
L = C.pdf_linhas('teodoreto-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΤΕΤΑΡΤΗΝ'))
b = next(i for i, l in enumerate(L) if i > a and 'ΠΑΡΑΛΕΙΠΟΜ' in l)
s = '\n'.join(L[a + 1:b])
ms = list(re.finditer(r'ΕΡΩΤ(?:ΗΣΙΣ|\.)\s*([^\s]+)\s*', s))
assert len(ms) == 57, len(ms)
Q = {k + 1: s[m.start():(ms[k + 1].start() if k + 1 < len(ms) else len(s))].strip() for k, m in enumerate(ms)}
COLS = [(m.start(), int(m.group(1))) for m in re.finditer(r'80\.(\d{3})', s)]


def cols(q):
    ini = ms[q - 1].start()
    fim = ms[q].start() if q < len(ms) else len(s)
    ant = [c for p, c in COLS if p < ini]
    dentro = [c for p, c in COLS if ini <= p < fim]
    return ([ant[-1]] if ant else []) + dentro


MAPA = {1: [1, 3], 2: [1], 3: [1], 4: [1], 5: [1], 6: [2], 7: [2], 8: [2], 9: [2], 10: [2], 11: [3], 12: [3], 13: [3], 14: [4], 15: [4], 16: [4], 17: [4], 18: [4],
        19: [4, 5, 6], 20: [6], 21: [6], 22: [6], 23: [8], 24: [8], 25: [8], 26: [9], 27: [9], 28: [9], 29: [9], 30: [9], 31: [9], 32: [10], 33: [10], 34: [10],
        35: [11], 36: [11], 37: [11], 38: [11], 39: [11, 12], 40: [12], 41: [13], 42: [13], 43: [14], 44: [14], 45: [14], 46: [15], 47: [16], 48: [16], 49: [17, 18],
        50: [17, 18], 51: [18], 52: [18, 19, 20], 53: [20], 54: [21, 22], 55: [23], 56: [23], 57: [23]}
assert sorted(MAPA) == list(range(1, 58))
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
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in libros Regnorum (57 perguntas sobre IV Regum): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in IV Regnorum, pergunta {q}]**\n\n{Q[q]}' for q in qs)
    cs = [c for q in qs for c in cols(q)]
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in libros Regnorum et Paralipomenon: Εἰς τὴν τετάρτην τῶν Βασιλειῶν (II Reis)',
        'Passagem': f'2 Rs {cap}; perguntas ' + ', '.join(map(str, qs)),
        'Edição': f'PG 80, c. {min(cs)}–{max(cs)} (colunas lidas das marcas «80.xxx» do PDF)' if cs else 'PG 80, ~737–801',
        'Fonte': ORIG + ' (fora do ar em 2026-12; baixado da cópia do Wayback Machine, ' + WB + ')',
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo, cada uma com a resposta (pergunta → capítulo lido do conteúdo, aproximado; a pergunta pode tratar também de capítulo vizinho; numeração hebraica)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG 80 (domínio público); a digitação deixa hífens e espaços no meio das palavras '
            '(«προ φήτου»), e o número de algumas perguntas sai solto («Κ ʹ»). Teodoreto cita aqui Áquila, Símaco, Josefo; numeração da LXX (IV Reg.). '
            'Perguntas longas (19, 49, 52, 54) cobrem vários capítulos e aparecem inteiras em cada um.')
    C.gravar(cap, 'teodoreto-quaestiones-in-regnorum', 'Teodoreto de Ciro, Quaestiones in IV Regnorum (II Reis)', campos, corpo, nota)
    n += 1
    print(f'2 Rs {cap:2d}: perguntas {qs}  {len(corpo)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
