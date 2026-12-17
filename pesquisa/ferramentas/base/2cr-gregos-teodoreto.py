"""Teodoreto de Ciro, Quaestiones in libros Regnorum et Paralipomenon: «Εἰς τὴν δευτέραν τῶν Παραλειπομένων» (II Crônicas; PG 80, ~820–858), por capítulo (NV = LXX).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2cr-gregos-teodoreto.py

Mesmo PDF «Quaestiones in libros Regnorum et Paralipomenon.pdf» da «Ψηφιακή Πατρολογία» dos scripts de Samuel, Reis e I Crônicas (cache teodoreto-reg.pdf; Wayback 2024-06-19; khazarzar fora do ar).
Para II Paralipômenos Teodoreto também não faz perguntas capítulo a capítulo: há um comentário corrido em ordem do livro (do fim do PDF) e UMA pergunta («ΕΡΩΤ. Αʹ»: Roboão e a palavra de Aías, 2 Cr 10,15).
Divido por frases (MAPA: frases a..b -> capítulos, lido do conteúdo). Muito de 2 Cr é paralelo de 3-4 Reinos: Teodoreto remete às «Quaestiones» de lá («ἐν τῇ τετάρτῃ τῶν Βασιλειῶν ἡρμηνεύσαμεν»).
Grava 2cronicas/<ccc>/base/teodoreto-quaestiones-in-paralipomena.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_gregos as G, _2cronicas_comum as C

ORIG = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf')
WB = 'http://web.archive.org/web/20240619112846id_/' + ORIG.replace('https://', 'http://')
G.garantir(WB, 'teodoreto-reg.pdf', minimo=100000)
L = C.pdf_linhas('teodoreto-reg.pdf')
a = next(i for i, l in enumerate(L) if l.replace('∆', 'Δ').startswith('ΕΙΣ ΤΗΝ ΔΕΥΤΕΡΑΝ ΤΩΝ ΠΑΡΑΛΕΙΠΟΜ'))
t = re.sub(r'\s+', ' ', ' '.join(L[a + 1:]))
SS = [s for s in re.split(r'(?<=[.;·])\s+', t)]
assert 400 < len(SS) < 480, len(SS)
# (frase inicial, frase final, capítulos) — frases numeradas como em SS (conferido no texto)
MAPA = [(0, 1, [1]), (2, 10, [2]), (11, 16, [3]), (17, 24, [5]), (25, 28, [7]), (29, 29, [8]), (30, 34, [9]), (35, 39, [10]), (40, 45, [11]), (46, 52, [12]),
        (53, 73, [13]), (74, 85, [14]), (86, 111, [15]), (112, 127, [16]), (128, 138, [17]), (139, 140, [18]), (141, 167, [19]), (168, 213, [20]), (214, 239, [21]),
        (240, 246, [22]), (247, 250, [23]), (251, 271, [24]), (272, 291, [25]), (292, 320, [26]), (321, 326, [27]), (327, 360, [28]), (361, 373, [29]),
        (374, 383, [30]), (384, 385, [31]), (386, 409, [32]), (410, 426, [33]), (426, 426, [34]), (427, 435, [35]), (436, 439, [36])]
VERIF = {(0, 1): 'Γαβαὼν', (35, 39): 'ΕΡΩΤ', (139, 140): 'Μιχαίαν', (292, 320): 'λέπρα', (410, 426): 'Μανασσῆς', (436, 439): 'Κύρου', (86, 111): 'Ἀζαρίας', (386, 409): 'Σεναχηρεὶμ'}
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
    return ([ant[-1]] if ant else [820]) + dentro


por = {c: [] for c in C.CAPS}
for i, j, caps in MAPA:
    for c in caps:
        por[c].append((i, j))
n, feitos, arqs = 0, [], []
for cap in C.CAPS:
    trechos = por[cap]
    if not trechos:
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in II Paralipomena (PG 80, ~820–858; comentário corrido + 1 pergunta): nada sobre este capítulo.')
        continue
    partes, cs = [], []
    for i, j in trechos:
        txt = re.sub(r'\s*80\.\d{3}\s*', ' ', ' '.join(SS[i:j + 1]))
        txt = re.sub(r'\bΕΡΩΤ\. Αʹ\.', '\n\n**ΕΡΩΤΗΣΙΣ Αʹ.**', txt)
        partes.append(f'**[Teodoreto, In II Paralipomena, ~col. {cols_de(i, j)[0]}–{cols_de(i, j)[-1]}]**\n\n{txt.strip()}')
        cs += cols_de(i, j)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in libros Regnorum et Paralipomenon: Εἰς τὴν δευτέραν τῶν Παραλειπομένων (II Crônicas)',
        'Passagem': f'2 Cr {cap}',
        'Edição': f'PG 80, c. {min(cs)}–{max(cs)} (colunas lidas das marcas «80.xxx» do PDF; II Par. começa em ~820)',
        'Fonte': ORIG + ' (fora do ar em 2026-12; baixado da cópia do Wayback Machine, ' + WB + ')',
        'Cobre': 'as frases do comentário corrido de Teodoreto (e a «Pergunta 1», sobre 10,15, no cap. 10) que tratam deste capítulo (corte por conteúdo, aproximado; numeração da NV = LXX)',
        'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG 80 (domínio público); a digitação deixa hífens e espaços no meio das palavras. Teodoreto não fez perguntas capítulo a capítulo '
            'para II Par.: o comentário segue o livro em ordem (nenhum comentário para 2 Cr 4 e 6; 34 só a remissão a 4 Reinos). Os capítulos paralelos de 3–4 Reinos (Salomão, Roboão, Asa, Josafá, Joás, Ezequias, Josias) '
            'têm também as «Quaestiones» sobre Reis, já na base de lá, a que Teodoreto remete.')
    C.gravar(cap, 'teodoreto-quaestiones-in-paralipomena', 'Teodoreto de Ciro, Quaestiones in II Paralipomena (II Crônicas)', campos, '\n\n'.join(partes), nota)
    n += 1
    feitos.append(cap)
    arqs.append(f'{cap:03d}/base/teodoreto-quaestiones-in-paralipomena.md')
    print(f'2 Cr {cap:2d}: {len(trechos)} trecho(s), {sum(len(p) for p in partes)//1024 or 1} KB')
print(n, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
G.registrar('2cr-gregos-teodoreto', 'Teodoreto de Ciro, In II Paralipomena (PG 80, ~820–858)', feitos, arqs, 'comentário corrido, sem perguntas por capítulo; corte por frases, aproximado')
