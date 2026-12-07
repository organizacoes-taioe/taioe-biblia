"""Teodoreto de Ciro, Quaestiones in Octateuchum: Quaestiones in Leviticum (PG 80, 297 ss.), por capítulo do Levítico (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-gregos-teodoreto.py

Usa o PDF da khazarzar (cache/levitico/teodoreto-qoct.pdf, copiado de cache/exodo/) e grava levitico/<ccc>/base/teodoreto-quaestiones-in-leviticum.md.
Trecho: da linha «QUAESTIONES IN LEVITICUM» à «QUAESTIONES IN NUMEROS»; 38 perguntas em algarismos romanos. MAPA: capítulo(s) NV de cada pergunta,
lido do conteúdo (conferido em parte pela pontuação pela LXX, impressa). A LXX da base (Rahlfs/eliranwong) segue a numeração do hebraico em Lv 5–6.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in Octateuchum.pdf')
C.baixar(URL, 'teodoreto-qoct.pdf', minimo=1000)
L = C.pdf_linhas('teodoreto-qoct.pdf')
a = next(i for i, l in enumerate(L) if re.match(r'^\d*\s*QUAESTIONES IN LEVITICUM', l))
b = next(i for i in range(a + 1, len(L)) if re.match(r'^\d+\s+QUAESTIONES IN NUMEROS', L[i]))
txt = ' '.join(L[a:b])
txt = re.sub(r'^\d*\s*QUAESTIONES IN LEVITICUM\s+', '', txt)
pos, esp = [], 1
for m in re.finditer(r'(?:(?<=\s)|^)([IVXLC]{1,8})\s+(?=[Α-ΩἈ-ῼ"«])', txt):
    try:
        n = C.romano(m.group(1))
    except Exception:
        continue
    if n == esp:
        pos.append((n, m.start()))
        esp += 1
assert len(pos) == 38, len(pos)
Q = {}
for k, (n, p) in enumerate(pos):
    Q[n] = txt[p:(pos[k + 1][1] if k + 1 < len(pos) else len(txt))].strip()

# pergunta -> capítulos NV (lido do conteúdo de cada pergunta)
MAPA = {1: [1, 2, 3, 4], 2: [5], 3: [6], 4: [6], 5: [6], 6: [7], 7: [7], 8: [8], 9: [10], 10: [10], 11: [11], 12: [11], 13: [11],
        14: [12], 15: [13], 16: [13], 17: [13], 18: [13, 14], 19: [14], 20: [15], 21: [15], 22: [16], 23: [17], 24: [18], 25: [18],
        26: [18], 27: [19], 28: [19], 29: [19, 20], 30: [21], 31: [22], 32: [23], 33: [24], 34: [24], 35: [25], 36: [26], 37: [26], 38: [27]}


def rom(n):
    r = ''
    for v, sy in ((50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            r += sy
            n -= v
    return r


def tit(q):
    return re.sub(r'^[IVXL]+\s+', '', Q[q])[:70].rstrip(' ,;.') + '…'


for q in Q:  # conferência: capítulos mais pontuados pela LXX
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
        C.ausente(cap, 'gregos-teodoreto', 'Teodoreto de Ciro, Quaestiones in Leviticum (38 perguntas): nenhuma pergunta sobre este capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Teodoreto, Quaestiones in Leviticum, pergunta {rom(q)}]**\n\n{Q[q]}' for q in qs)
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in Octateuchum: Quaestiones in Leviticum',
        'Passagem': f'Lv {cap}; ' + '; '.join(f'{rom(q)} «{tit(q)}»' for q in qs),
        'Edição': 'PG 80, 297 ss. (as colunas não vêm no PDF); texto da ed. Fernández Marcos–Sáenz-Badillos, Madri 1979',
        'Fonte': URL,
        'Cobre': 'as perguntas de Teodoreto sobre este capítulo, cada uma com a resposta (pergunta → capítulo lido do conteúdo; numeração NV)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('O PDF da «Ψηφιακή Πατρολογία» (Univ. do Egeu) segue a edição moderna (1979), que pode ter direito autoral: citação curta na publicação; '
            'o texto da PG 80 (domínio público) é equivalente. Números soltos no texto (154, 155…) são páginas dessa edição, não colunas da PG. '
            'A pergunta I (a razão dos sacrifícios) é geral e cobre Lv 1–5: entra inteira nos capítulos 1 a 4; cortar a parte do capítulo. '
            'Capítulo de cada pergunta lido do conteúdo (NV = hebraico).')
    C.gravar(cap, 'teodoreto-quaestiones-in-leviticum', 'Teodoreto de Ciro, Quaestiones in Leviticum', campos, corpo, nota)
    n_arq += 1
    print(f'Lv {cap:2d}: {[rom(q) for q in qs]}')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
