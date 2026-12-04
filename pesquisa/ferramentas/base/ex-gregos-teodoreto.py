"""Teodoreto de Ciro, Quaestiones in Octateuchum: Quaestiones in Exodum (PG 80, 225 ss.), por capítulo do Êxodo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-gregos-teodoreto.py

Baixa o PDF da khazarzar (cache/exodo/teodoreto-qoct.pdf) e grava exodo/<ccc>/base/teodoreto-quaestiones-in-exodum.md.
O PDF segue a ed. Fernández Marcos–Sáenz-Badillos (1979), sem colunas da PG. Trecho: da linha «QUAESTIONES IN EXODUM I» à «QUAESTIONES IN
LEVITICUM»; 72 perguntas em algarismos romanos no corpo (achadas em sequência). MAPA: capítulo(s) NV de cada pergunta, lido da pergunta
(a LXX difere: Q50 sobre o ladrão de bois é Êx 21,37 LXX = 22,1 NV; Q51 = 22,27 NV; Q52 = 22,30 NV).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in Octateuchum.pdf')
C.baixar(URL, 'teodoreto-qoct.pdf', minimo=1000)
L = C.pdf_linhas('teodoreto-qoct.pdf')
a = next(i for i, l in enumerate(L) if re.match(r'^QUAESTIONES IN EXODUM', l))
b = next(i for i in range(a + 1, len(L)) if re.match(r'^\d+\s+QUAESTIONES IN LEVITICUM', L[i]))
txt = ' '.join(L[a:b])
txt = re.sub(r'^QUAESTIONES IN EXODUM\s+', '', txt)
pos, esp = [], 1
for m in re.finditer(r'(?:(?<=\s)|^)([IVXLC]{1,8})\s+(?=[Α-ΩἈ-ῼ"«])', txt):
    try:
        n = C.romano(m.group(1))
    except Exception:
        continue
    if n == esp:
        pos.append((n, m.start()))
        esp += 1
assert len(pos) == 72, len(pos)
Q = {}
for k, (n, p) in enumerate(pos):
    Q[n] = txt[p:(pos[k + 1][1] if k + 1 < len(pos) else len(txt))].strip()

MAPA = {1: [1], 2: [1], 3: [2], 4: [2], 5: [3], 6: [3], 7: [3], 8: [3], 9: [4], 10: [4], 11: [4], 12: [4, 7], 13: [5], 14: [4], 15: [6],
        16: [6], 17: [7], 18: [7], 19: [7], 20: [7], 21: [9], 22: [11, 12], 23: [3, 11], 24: [12, 13], 25: [14], 26: [15], 27: [14],
        28: [17], 29: [16], 30: [16], 31: [16], 32: [16], 33: [17], 34: [17], 35: [19], 36: [19], 37: [20], 38: [20], 39: [20],
        40: [20], 41: [20], 42: [20], 43: [20], 44: [20], 45: [21], 46: [21], 47: [21], 48: [21], 49: [21], 50: [22], 51: [22],
        52: [22], 53: [23], 54: [23], 55: [23], 56: [23], 57: [23], 58: [23], 59: [23], 60: [25, 26, 27], 61: [29], 62: [29],
        63: [29], 64: [29], 65: [31], 66: [32], 67: [32], 68: [32], 69: [34], 70: [26], 71: [31, 35], 72: [40]}


def rom(n):
    r = ''
    for v, sy in ((50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            r += sy
            n -= v
    return r


def tit(q):
    return re.sub(r'^[IVXL]+\s+', '', Q[q])[:70].rstrip(' ,;.') + '…'


por = {c: [] for c in C.CAPS}
for q, caps in MAPA.items():
    for c in caps:
        por[c].append(q)
n_arq = 0
for cap in C.CAPS:
    qs = por[cap]
    if not qs:
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in Exodum (72 perguntas): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in Exodum, pergunta {rom(q)}]**\n\n{Q[q]}' for q in qs)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in Octateuchum: Quaestiones in Exodum',
        'Passagem': f'Êx {cap}; ' + '; '.join(f'{rom(q)} «{tit(q)}»' for q in qs),
        'Edição': 'PG 80, 225 ss. (as colunas não vêm no PDF); texto da ed. Fernández Marcos–Sáenz-Badillos, Madri 1979',
        'Fonte': URL,
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo, cada uma com a resposta (pergunta → capítulo lido do conteúdo; numeração NV)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('O PDF da «Ψηφιακή Πατρολογία» (Univ. do Egeu) segue a edição moderna (1979), que pode ter direito autoral: citação curta na publicação; '
            'o texto da PG 80 (domínio público) é equivalente. Números soltos no texto (101, 125…) são páginas dessa edição, não colunas da PG. '
            'Perguntas longas que cobrem vários capítulos (XII o endurecimento de Faraó, Êx 4–11; XXIV a Páscoa; LX o tabernáculo, Êx 25–27) entram inteiras '
            'em cada capítulo indicado: cortar a parte do capítulo.')
    C.gravar(cap, 'teodoreto-quaestiones-in-exodum', 'Teodoreto de Ciro, Quaestiones in Exodum', campos, corpo, nota)
    n_arq += 1
    print(f'Êx {cap:2d}: {[rom(q) for q in qs]}')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
