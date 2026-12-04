"""Rábano Mauro, Commentaria in Exodum (PL 108, 9–246; 4 livros, versículo a versículo), cortado por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-rabano.py

Baixa UMA vez o texto 8893 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInEx) e grava exodo/<ccc>/base/rabano-commentaria-in-exodum.md.
Como corta (diferente de Josué: aqui o versículo comentado vem em texto corrido, sem «…» e sem marca de início): o texto é dividido em blocos
de ~6 linhas (sem partir uma nota de rodapé de Migne); cada bloco ganha a pontuação de capítulo = n.º de 4-gramas distintos do bloco que estão na
Nova Vulgata do Êxodo nesse capítulo (4-gramas em até 3 capítulos); as notas de Migne «(Exod. XV)» dão um reforço (+30) ao capítulo do versículo,
quando o lema da frase anterior à nota concorda com a nota. O capítulo nunca recua (programação dinâmica: o caminho de maior soma, que fica no
capítulo anterior em caso de empate); o comentário que segue o último versículo de um capítulo fica nele, até o lema seguinte.
É aproximado nas fronteiras (±6 linhas). Os 4 livros de Rábano têm capítulos próprios (L. I: 24 caps. até o Pascha; L. II: 15 até o Decálogo;
L. III: 18 até as leis e o tabernáculo; L. IV: 24), listados no cabeçalho de cada trecho. Rábano é compilação (Orígenes, Agostinho, Jerônimo,
Isidoro, Gregório, Beda; as marcas «[Ex Origene.]», «[Ex Augustino.]» ficam no texto).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInEx'
GRUPO = 'latinos-rabano'
L = C.cc_linhas(8893)
TXT = '\n'.join(L)
IDX = C.indice(4)
NOTAS = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\s+(\d+): \(([^)\n]*)\)', TXT, flags=re.M)}
SEP = re.compile(r'^_{20,}\s*$')
COL = re.compile(r'^\[col\. \w+\]$')

# blocos: ~6 linhas, sem terminar dentro de um bloco de notas (de «____» até a próxima «[col.» ou linha de texto)
blocos, a, em_nota, n_lin = [], 0, False, 0
for i, l in enumerate(L):
    s = l.strip()
    if SEP.match(s):
        em_nota = True
    elif em_nota and COL.match(s):
        em_nota = False
    if s and not SEP.match(s) and not COL.match(s) and not em_nota:
        n_lin += 1
    if n_lin >= 6 and not em_nota and (i + 1 >= len(L) or not re.match(r'^\s+\d+: \(', L[i + 1])):
        blocos.append((a, i + 1))
        a, n_lin = i + 1, 0
if a < len(L):
    blocos.append((a, len(L)))
NB = len(blocos)
N = 40
# pontuação por 4-gramas
S = []
for a, b in blocos:
    w = C.norm('\n'.join(l for l in L[a:b] if not re.match(r'^\s+\d+: \(', l)))
    seen, sc = set(), [0] * (N + 1)
    for k in range(len(w) - 3):
        g = tuple(w[k:k + 4])
        if g in seen:
            continue
        seen.add(g)
        cvs = IDX.get(g)
        if cvs:
            caps = {c for c, v in cvs}
            if len(caps) <= 3:
                for c in caps:
                    sc[c] += 1
    S.append(sc)
# reforço das notas «(Exod. N)»
ROM = C.romano
bloco_de = {}
off = 0
pos_lin = []
for i, l in enumerate(L):
    pos_lin.append(off)
    off += len(l) + 1
import bisect
n_ref = 0
for m in re.finditer(r'\[(\d+)\]', TXT):
    n = int(m.group(1))
    t = NOTAS.get(n, '')
    r = re.match(r'\s*Exod\.? (?:cap\. )?([IVXL]+)', t)
    if not r:
        continue
    refc = ROM(r.group(1))
    antes = re.sub(r'_{10,}.*?\n\n', '', TXT[max(0, m.start() - 500):m.start()], flags=re.S)
    lm = C.lema(' '.join(C.norm(antes)[-40:]), minimo=2)
    if not lm or abs(lm[0] - refc) > 1:
        continue
    li = bisect.bisect_right(pos_lin, m.start()) - 1
    bi = next(k for k, (a, b) in enumerate(blocos) if a <= li < b)
    S[bi][lm[0]] += 30
    n_ref += 1
# DP monótono (empate: fica no capítulo anterior)
NEG = -10 ** 9
dp = [[NEG] * (N + 1) for _ in range(NB)]
bp = [[0] * (N + 1) for _ in range(NB)]
for c in range(1, N + 1):
    dp[0][c] = S[0][c] if c == 1 else NEG
for b in range(1, NB):
    melhor, arg = NEG, 0
    for c in range(1, N + 1):
        if dp[b - 1][c] > melhor:
            melhor, arg = dp[b - 1][c], c
        dp[b][c] = melhor + S[b][c]
        bp[b][c] = arg
c = max(range(1, N + 1), key=lambda x: dp[NB - 1][x])
cadeia = [0] * NB
for b in range(NB - 1, -1, -1):
    cadeia[b] = c
    c = bp[b][c]
print(n_ref, 'notas-âncora;', NB, 'blocos')

# cabeçalhos de Rábano
cabs = []
liv = None
for i, l in enumerate(L):
    m = re.match(r'^\s+LIBER (\w+)\.', l)
    if m:
        liv = m.group(1).capitalize()
    if re.match(r'^\s+INCIPIUNT COMMENTARIA IN EXODUM', l):
        liv = 'Primus'
    m = re.match(r'^\s+CAPUT (\w+)\.', l)
    if m:
        cabs.append((i, f'L. {liv or "Primus"}, caput ' + ('I' if m.group(1) == 'PRIMUM' else m.group(1))))


def rotulos(a, b):
    r = [t for i, t in cabs if a <= i < b]
    return r


por = {c: [] for c in C.CAPS}
ini = 0
for b in range(NB):
    if b + 1 == NB or cadeia[b + 1] != cadeia[b]:
        por[cadeia[b]].append((blocos[ini][0], blocos[b][1]))
        ini = b + 1
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Rábano Mauro, Commentaria in Exodum: nenhum trecho sobre Êx {cap}.')
        continue
    a, b = por[cap][0][0], por[cap][-1][1]
    corpo = C.cortar(L, a, b)
    rots = rotulos(a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in Exodum (compilação, 4 livros)',
        'Passagem': f'Êx {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de capítulo de Rábano'),
        'Edição': C.edicao_pl(108, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário, versículo a versículo, ao capítulo (aproximado ±6 linhas nas fronteiras; da primeira à última linha atribuída)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte aproximado por 4-gramas da Nova Vulgata (o versículo comentado vem em texto corrido) e pelas notas «(Exod. N)» de Migne; o capítulo nunca recua. '
            'Os capítulos de Rábano (L. I–IV) não coincidem com os do Êxodo; o trecho pode abrir com o fim do comentário ao capítulo anterior. '
            'Compilação: marcas «[Ex Origene.]», «[Ex Augustino.]» etc. ficam no texto. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]» e as notas de Migne.')
    C.gravar(cap, 'rabano-commentaria-in-exodum', 'Rábano Mauro, Commentaria in Exodum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    if por[cap]:
        a, b = por[cap][0][0], por[cap][-1][1]
        print(f'Êx {cap:2d}: linhas {a}-{b} ({len(por[cap])} partes)', rotulos(a, b)[:1], rotulos(a, b)[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
