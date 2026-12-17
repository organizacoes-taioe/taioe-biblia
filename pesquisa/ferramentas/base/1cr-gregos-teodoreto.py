"""Teodoreto de Ciro, Quaestiones in libros Regnorum et Paralipomenon: «Εἰς τὴν πρώτην τῶν Παραλειπομένων» (I Crônicas; PG 80, 801–820), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1cr-gregos-teodoreto.py

Mesmo PDF «Quaestiones in libros Regnorum et Paralipomenon.pdf» da «Ψηφιακή Πατρολογία» dos scripts de Samuel e Reis (cache teodoreto-reg.pdf; Wayback 2024-06-19; khazarzar fora do ar).
Para I Paralipômenos Teodoreto não faz 57 perguntas: há um comentário corrido em ordem do livro (hypothesis + notas) e UMA pergunta («ΕΡΩΤΗΣΙΣ Αʹ»: o éfode de Davi, 1 Cr 15,27).
Divido por frases (MAPA: frases a..b -> capítulos da NV, lido do conteúdo). A genealogia sacerdotal (hebr. 5,27-41 = LXX 6,1-15) vai ao cap. 5 e a dos levitas (hebr. 6 = LXX 6,16-81) ao cap. 6, pela NV.
Grava 1cronicas/<ccc>/base/teodoreto-quaestiones-in-paralipomena.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_gregos as G, _1cronicas_comum as C

ORIG = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf')
WB = 'http://web.archive.org/web/20240619112846id_/' + ORIG.replace('https://', 'http://')
G.garantir(WB, 'teodoreto-reg.pdf', minimo=100000)
L = C.pdf_linhas('teodoreto-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ ΤΩΝ ΠΑΡΑΛΕΙΠΟΜ'))
b = next(i for i, l in enumerate(L) if i > a and l.startswith('ΕΙΣ ΤΗΝ ΔΕΥΤΕΡΑΝ ΤΩΝ ΠΑΡΑΛΕΙΠΟΜ'))
t = ' '.join(L[a + 1:b])
t = re.sub(r'\s+', ' ', t)
SS = [s for s in re.split(r'(?<=[.;·])\s+', t)]
assert 150 < len(SS) < 200, len(SS)
SS = [SS[0] + ' ' + SS[1]] + SS[2:]  # a 1ª frase («Τῆς βίβλου… δηλοῖ.») junta-se à seguinte (numeração do rascunho)
# (frase inicial, frase final, capítulos) — a numeração das frases é a de SS (conferida no cache do rascunho)
MAPA = [(0, 2, [1]), (3, 5, [2, 3]), (6, 14, [5]), (15, 18, [5]), (19, 31, [6]), (32, 45, [9]), (46, 61, [9]), (62, 79, [10]), (80, 84, [11]), (85, 88, [12]),
        (89, 94, [13]), (95, 107, [15, 16]), (108, 112, [16]), (113, 121, [21]), (122, 137, [22]), (138, 142, [23, 24]), (143, 150, [25]), (151, 154, [26]),
        (155, 175, [28]), (176, 184, [29])]
# conferência: palavras-chave de cada trecho
VERIF = {(0, 2): 'Παραλειπομ', (6, 14): 'Ῥουβεὶμ', (15, 18): 'Σαδοὺκ', (62, 79): 'Σαοὺλ', (89, 94): 'Ὀζὰ', (99, 99): 'ΕΡΩΤΗΣΙΣ', (113, 121): 'ἄγγελον', (155, 175): 'παράδειγμα'}
for (i, j), kw in VERIF.items():
    assert kw in ' '.join(SS[i:j + 1]), (i, j, kw)
COLS = [(m.start(), int(m.group(1))) for m in re.finditer(r'80\.(\d{3})', t)]
pos = [0]
for s in SS:
    pos.append(pos[-1] + len(s) + 1)


def cols_de(i, j):
    ini, fim = pos[i], pos[j + 1]
    ant = [c for p, c in COLS if p < ini]
    dentro = [c for p, c in COLS if ini <= p < fim]
    return ([ant[-1]] if ant else [801]) + dentro


por = {c: [] for c in C.CAPS}
for i, j, caps in MAPA:
    for c in caps:
        por[c].append((i, j))
n, feitos, arqs = 0, [], []
for cap in C.CAPS:
    trechos = por[cap]
    if not trechos:
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in Paralipomena (PG 80, 801–820; comentário corrido + 1 pergunta sobre I Par.): nada sobre este capítulo.')
        continue
    partes, cs = [], []
    for i, j in trechos:
        txt = re.sub(r'\s*80\.\d{3}\s*', ' ', ' '.join(SS[i:j + 1]))
        txt = re.sub(r'\bΕΡΩΤΗΣΙΣ Αʹ\.', '\n\n**ΕΡΩΤΗΣΙΣ Αʹ.**', txt)
        partes.append(f'**[Teodoreto, In I Paralipomena, ~col. {cols_de(i, j)[0]}–{cols_de(i, j)[-1]}]**\n\n{txt.strip()}')
        cs += cols_de(i, j)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in libros Regnorum et Paralipomenon: Εἰς τὴν πρώτην τῶν Παραλειπομένων (I Crônicas)',
        'Passagem': f'1 Cr {cap}',
        'Edição': f'PG 80, c. {min(cs)}–{max(cs)} (colunas lidas das marcas «80.xxx» do PDF; início do livro em 801)',
        'Fonte': ORIG + ' (fora do ar em 2026-12; baixado da cópia do Wayback Machine, ' + WB + ')',
        'Cobre': 'as frases do comentário corrido de Teodoreto (e a «Pergunta 1», sobre o éfode, no cap. 15–16) que tratam deste capítulo (corte por conteúdo, aproximado; numeração hebraica)',
        'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG 80 (domínio público); a digitação deixa hífens e espaços no meio das palavras. Teodoreto não fez perguntas capítulo a capítulo '
            'para I Par.: o comentário segue o livro em ordem (nenhum comentário para 1 Cr 4, 7, 8, 14, 17–20, 27). As genealogias sacerdotais e levíticas, que a LXX põe no cap. 6, estão '
            'aqui nos caps. 5 e 6 pela NV. Os capítulos paralelos de 1–2 Sm (Davi e a arca; Ornã) têm também as «Quaestiones» sobre Samuel e Reis, já na base de lá.')
    C.gravar(cap, 'teodoreto-quaestiones-in-paralipomena', 'Teodoreto de Ciro, Quaestiones in I Paralipomena (I Crônicas)', campos, '\n\n'.join(partes), nota)
    n += 1
    feitos.append(cap)
    arqs.append(f'{cap:03d}/base/teodoreto-quaestiones-in-paralipomena.md')
    print(f'1 Cr {cap:2d}: {len(trechos)} trecho(s), {sum(len(p) for p in partes)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
G.registrar('1cr-gregos-teodoreto', 'Teodoreto de Ciro, In I Paralipomena (PG 80, 801–820)', feitos, arqs, 'comentário corrido, sem perguntas por capítulo; corte por frases, aproximado')
