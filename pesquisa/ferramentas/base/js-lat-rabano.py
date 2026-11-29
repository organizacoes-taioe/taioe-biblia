"""Rábano Mauro, Commentaria in librum Josue (PL 108, 1001-1108), cortado por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-rabano.py

Baixa UMA vez o texto 8894 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiJ) e grava
josue/<ccc>/base/rabano-commentaria-in-iosue.md.
Como corta: o comentário (3 livros, com capítulos próprios de Rábano que não coincidem com os de Josué) vai versículo a
versículo: cada trecho do texto bíblico aparece entre «…» no começo de um parágrafo, com um número de nota de Migne ([17], [38]…).
Cada citação é localizada na Nova Vulgata por sequências de 4 palavras (C.lema); o trecho vai da citação à seguinte e pertence ao
capítulo da citação (o capítulo nunca recua). Três citações não reconhecidas ([49], [239], [315]) recebem o capítulo certo à mão.
As notas de Migne «(CAP. XIII.)» conferem os começos de capítulo. Rábano é compilação: Orígenes (Rufino; a nota «Ex Adamantio»),
Agostinho («Ex Augustino»), Isidoro, Gregório, Bachiário; as marcas ficam no texto. O texto de Orígenes é o das Homilias sobre Josué.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiJ'
GRUPO = 'rabano'
L = C.cc_linhas(8894)
TXT = '\n'.join(L)
NOTAS = {int(a): C.romano(b) for a, b in re.findall(r'^\s+(\d+): \(CAP\. ([IVXL]+)\.?\)', TXT, flags=re.M)}
OVER = {49: 3, 239: 13, 315: 19}

# 1. citações-lema
lemas = []  # (linha, n.º da nota, capítulo, verso)
for i, l in enumerate(L):
    m = re.match(r'^\s*(?:\[(\d+)\])?\s*«\s*(.*)', l)
    if not m:
        continue
    prox_cab = any(re.match(r'^\s+(CAPUT|LIBER)', L[j]) for j in range(max(0, i - 4), i))
    if not (m.group(1) or prox_cab):
        continue
    n = int(m.group(1)) if m.group(1) else None
    lm = C.lema(' '.join(L[i:i + 6]))
    cap = OVER.get(n) or (lm[0] if lm else None)
    lemas.append((i, n, cap, lm[1] if lm else None))
# capítulo nunca recua; sem reconhecimento, herda
cur, rot = 1, []
for i, n, cap, v in lemas:
    if cap is not None and cap > cur:
        cur = cap
    rot.append((i, n, cur, v))

# conferência com as notas «(CAP. X)»
for i, n, cap, v in rot:
    if n in NOTAS and NOTAS[n] != cap:
        print(f'  AVISO: nota {n} diz CAP. {NOTAS[n]}, mas o corte deu Js {cap},{v}')

# 2. blocos: da citação (ou do cabeçalho de capítulo/livro logo antes) até a citação seguinte
cabs = [i for i, l in enumerate(L) if re.match(r'^\s+(CAPUT|LIBER) ', l)]


def inicio(i, anterior):
    j = i
    for c in cabs:
        if anterior < c < i and i - c <= 6:
            j = min(j, c)
    return j


def rotulo(i):
    liv = cap_r = None
    for j in range(i, -1, -1):
        m = re.match(r'^\s+LIBER (\w+)', L[j])
        if m and liv is None:
            liv = m.group(1).capitalize()
        m = re.match(r'^\s+CAPUT (\w+)', L[j])
        if m and cap_r is None:
            cap_r = m.group(1).capitalize() if m.group(1) == 'PRIMUM' else m.group(1)
        if liv and cap_r:
            break
    return f'Liber {liv}, caput {cap_r}'


por = {c: [] for c in C.CAPS}
starts = []
prev = -1
for i, n, cap, v in rot:
    starts.append(inicio(i, prev))
    prev = i
starts[0] = 0
fins = starts[1:] + [len(L)]
for (i, n, cap, v), a, b in zip(rot, starts, fins):
    por[cap].append((n, v, rotulo(i), C.cortar(L, a, b)))

narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Rábano Mauro, Commentaria in Iosue: nenhum trecho sobre Js {cap}.')
        continue
    partes = []
    for n, v, rt, t in por[cap]:
        partes.append(f'**[Rábano, {rt}; nota {n} de Migne' + (f'; v. {v}' if v else '') + ']**\n\n' + t)
    corpo = '\n\n'.join(partes)
    rots = sorted({rt for n, v, rt, t in por[cap]})
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in librum Josue (compilação, 3 livros)',
        'Passagem': f'Js {cap}; ' + '; '.join(rots),
        'Edição': C.edicao_pl(108, corpo),
        'Fonte': URL,
        'Cobre': 'todos os trechos do comentário que partem de versículos deste capítulo (cada citação «…» até a seguinte)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte por citação do texto bíblico (4-gramas na Nova Vulgata): preciso no limite dos versículos, mas o capítulo pode '
            'incluir a coda de um comentário que passa ao capítulo seguinte. Compilação: as marcas «Ex Adamantio» (Orígenes, Homilias sobre '
            'Josué, na versão de Rufino), «Ex Augustino», «Ex Isidoro» ficam nas notas de Migne, no texto. Texto da PL revisto no Corpus '
            'Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentaria-in-iosue', 'Rábano Mauro, Commentaria in librum Josue', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    print(f'Js {cap:2d}:', len(por[cap]), 'trechos', sum(len(t) for *_, t in por[cap]), 'bytes')
C.gravar_extras(GRUPO)
C.finalizar()
