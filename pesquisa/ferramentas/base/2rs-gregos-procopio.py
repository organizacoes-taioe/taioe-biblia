"""Procópio de Gaza, Commentarii in libros Regum: «Εἰς τὴν τετάρτην τῶν Βασιλειῶν» = II Reis (PG 87/1, c. ~1181–1201), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2rs-gregos-procopio.py

Mesmo OCR do archive.org dos scripts de 1 e 2 Samuel e 1 Reis (patrologiaecurs267unkngoog, PG 87/1; _djvu.txt; o baixar o acha em cache/1samuel):
https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt . O comentário a IV Regum vai da linha «IN LIBRUM QUARTUM REGUM» (74388)
até «COMMENTARII IN LIB. I. PARALIP.» (76177). Catena (Teodoreto quase inteiro, Áquila/Símaco/Teodócio, Josefo) em grego, com o latim de Lavater em blocos paralelos.
FRONTEIRAS (aqui o OCR deixou os títulos, ao contrário de 1 Rs):
- Latim: títulos «CAP. n [hebr.]» do OCR. A numeração de Lavater segue a LXX/catena (22 capítulos; o hebr. 7 está dentro do 6, e o «CAP. VII» é o hebr. 8); o colchete traz o capítulo
  hebraico, que é o da NV (tabela MARCAS_LA, conferida pelo versículo-lema). O «CAP. II» começa em 1,17 (Joram, «Quia filium non habebat»), que vai ao cap. 1.
- Grego: títulos «ΚΕΦΑΛ. n'» do catenista (mesma numeração dos 22 capítulos; tabela HEADS); idem, a 1ª pergunta do «ΚΕΦΑΛ. Β'» é 1,17.
OCR do grego é ruim (acentos, letras trocadas); o latim sai legível.
Grava 2reis/<ccc>/base/procopio-commentarii-in-regna.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_gregos as G, _2reis_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(G.garantir(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(74300, 74450) if 'IN LIBRUM QUARTUM REGUM' in L[i]) + 2   # 1ª linha (1-based) após o título
A1 = next(i for i in range(76100, 76250) if 'COMMENTARII IN LIB. I. PARALIP' in L[i]) + 1  # 1-based: linha do título do livro seguinte (exclusive)
print('linhas', A0, A1)

# (linha 1-based do título, capítulo NV) do latim; o 2º marcador do cap. 1 é o «CAP. II» de Lavater, que abre em 1,17
MARCAS_LA = [(A0, 1), (74585, 2), (74689, 3), (74732, 4), (74946, 5), (74992, 6), (75081, 8), (75237, 9), (75268, 10), (75341, 11), (75584, 12), (75598, 13), (75614, 14),
             (75631, 15), (75640, 16), (75715, 17), (75792, 18), (75948, 19), (75971, 20), (75982, 21), (76030, 22), (76032, 23)]
# (linha do «ΚΕΦΑΛ.» do catenista, capítulo NV): catenista 1..22 -> NV 1,2,3,4,5,6,8,9,...,23
HEADS = [(74441, 1), (74506, 2), (74707, 3), (74769, 4), (74885, 5), (75028, 6), (75116, 8), (75202, 9), (75233, 10), (75395, 11), (75504, 12), (75515, 13), (75530, 14),
         (75551, 15), (75559, 16), (75751, 17), (75814, 18), (75888, 19), (75914, 20), (75921, 21), (76092, 22), (76096, 23)]
# 1ª pergunta do «ΚΕΦΑΛ. Β'» (1,17) e do «CAP. II» latino: linhas que ainda são do cap. 1
GR_1_17 = (74506, 74515)
LA_1_17 = (74574, 74585)

reg = lambda s, rx: len(re.findall(rx, s))
G_RX, L_RX = '[Ͱ-Ͽἀ-῿]', '[A-Za-z]'


def classe(l):
    a, b = reg(l, G_RX), reg(l, L_RX)
    return 'G' if a > b and a > 4 else ('L' if b >= a and b > 4 else '-')


def cap_de(tab, ln):
    c = None
    for m, cc in tab:
        if ln >= m:
            c = cc
    return c


cls = {}
for ln in range(A0, A1):
    cls[ln] = classe(L[ln - 1])
# alisa: trechos de ≤2 linhas de uma classe entre duas da outra viram a da vizinhança (palavra grega solta no latim e vice-versa)
seq = [(ln, cls[ln]) for ln in range(A0, A1) if cls[ln] != '-']
for _ in range(2):
    for i in range(1, len(seq) - 1):
        if seq[i][1] != seq[i - 1][1] and seq[i - 1][1] == seq[i + 1][1]:
            seq[i] = (seq[i][0], seq[i - 1][1])
    for i in range(1, len(seq) - 2):
        if seq[i][1] != seq[i - 1][1] and seq[i][1] == seq[i + 1][1] and seq[i - 1][1] == seq[i + 2][1]:
            seq[i] = (seq[i][0], seq[i - 1][1]); seq[i + 1] = (seq[i + 1][0], seq[i - 1][1])
SEG = {}  # cap -> [(lg, a, b)]  (linhas 1-based, b inclusivo)
for ln, c in seq:
    if c == 'G':
        cap = cap_de(HEADS, ln)
        if GR_1_17[0] <= ln < GR_1_17[1]:
            cap = 1
    else:
        cap = cap_de(MARCAS_LA, ln)
        if LA_1_17[0] <= ln < LA_1_17[1]:
            cap = 1
    if cap is None:
        continue
    lst = SEG.setdefault(cap, [])
    if lst and lst[-1][0] == c and ln - lst[-1][2] <= 6:
        lst[-1] = (c, lst[-1][1], ln)
    else:
        lst.append((c, ln, ln))


def coluna(ln):
    return int(1181 + (ln - 74470) * 18 / (76007 - 74470))


n = 0
for cap in C.CAPS:
    segs = [s for s in sorted(SEG.get(cap, []), key=lambda s: s[1]) if reg('\n'.join(L[s[1] - 1:s[2]]), r'\w') > 60]
    if not segs:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in IV Regum (PG 87/1, ~1181–1201): nenhum comentário a este capítulo no OCR (a catena não comenta o cap. 7, nem 24–25).')
        continue
    partes, cols, ng, nl = [], [], 0, 0
    for lg, a, b in segs:
        t = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a - 1:b]).strip())
        partes.append(f'[OCR, linhas {a}–{b}; {"latim (Lavater)" if lg == "L" else "grego (catena)"}]\n\n{t}')
        cols += [coluna(a), coluna(b)]
        ng += lg == 'G'
        nl += lg == 'L'
    corpo = '\n\n'.join(partes)
    campos = {'Autor': 'Procópio de Gaza (c. 465–528)', 'Obra': 'Commentarii in libros Regum: Εἰς τὴν τετάρτην τῶν Βασιλειῶν (II Reis)', 'Passagem': f'2 Rs {cap}',
              'Edição': f'PG 87/1, c. ~{min(cols)}–{max(cols)} (estimadas pelos números de coluna do OCR; o comentário a IV Reg. ocupa c. ~1181–1201)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'os trechos do comentário a este capítulo (latim: títulos «CAP.» de Lavater; grego: títulos «ΚΕΦΑΛ.» do catenista; blocos separados por língua; o OCR pode deslocar um trecho para o capítulo vizinho)',
              'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('OCR do archive.org: grego (catena) e latim (Lavater) em blocos seguidos; o latim sai legível, o grego com acentos e letras trocados. Procópio é catena: grande parte é Teodoreto '
            '(Quaestiones in Regn.), com Áquila, Símaco, Teodócio e Josefo: citar o autor original quando o trecho for o mesmo. Para o grego limpo, comparar com Teodoreto '
            '(teodoreto-quaestiones-in-regnorum.md). Os capítulos de Lavater/catena (22) foram convertidos à numeração hebraica da NV; o hebr. 7 está no «cap. 6» do catenista.')
    C.gravar(cap, 'procopio-commentarii-in-regna', 'Procópio de Gaza, Commentarii in IV Regum (II Reis)', campos, corpo, nota)
    n += 1
    print(f'2 Rs {cap:2d}: {ng} blocos gregos + {nl} latinos, {len(corpo)//1024 or 1} KB, c. {min(cols)}–{max(cols)}')
print(n, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
