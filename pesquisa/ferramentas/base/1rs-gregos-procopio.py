"""Procópio de Gaza, Commentarii in libros Regum: «Εἰς τὴν τρίτην τῶν Βασιλειῶν» = I Reis (PG 87/1, c. ~1148–1180), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-gregos-procopio.py

Mesmo OCR do archive.org dos scripts de 1 e 2 Samuel (patrologiaecurs267unkngoog, PG 87/1; _djvu.txt; o baixar o acha em cache/1samuel):
https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt . O comentário a III Regum vai da linha «IN LIBRUM TERTIUM REGUM» (71825)
até o título grego «ΕΙΣ ΤΗΝ ΤΕΤΑΡΤΗΝ» (74382). Catena (Teodoreto quase inteiro, Áquila/Símaco/Teodócio, Josefo) com lemas da LXX e o latim de Lavater (blocos seguidos por página).
FRONTEIRAS:
- Latim: os títulos «CAP. n» do OCR (numeração da Vulgata; o cap. IV do Lavater inclui, da v. 31 em diante, hebr. 5,10-14, que vai ao cap. 5; o «CAP. XX [XXI]» traz primeiro Nabot,
  hebr. 21, e a partir da v. 10 [«Si sufficerit pulvis Samariae»] o cap. 20; o «CAP. XXII» é o 22).
- Grego: os blocos (37, lidos da análise de escrita do OCR) foram ligados ao capítulo pela semelhança com as perguntas de Teodoreto (que 1rs-gregos-teodoreto.py já mapeou) e,
  nos fracos, pelo conteúdo lido à mão (tabela GREGO). Os títulos «ΚΕΦΑΛ.» do catenista não servem (numeração própria, OCR ilegível). Grego de um capítulo vem às vezes após o latim do seguinte: APROXIMADO.
Grava 1reis/<ccc>/base/procopio-commentarii-in-regna.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(71800, 71850) if 'IN LIBRUM TERTIUM REGUM' in L[i]) + 2   # 1ª linha (1-based) após o título
A1 = next(i for i in range(74300, 74400) if 'TETAPTHN' in L[i] or 'ΤΕΤΑΡΤΗΝ' in L[i]) + 1  # 1-based: linha do título grego do livro seguinte (exclusive)
print('linhas', A0, A1)

# blocos gregos (1-based, inclusivos) -> capítulos NV
GREGO = [(71860, 71897, [1]), (71907, 71923, [1]), (71945, 71959, [1]), (71976, 72012, [1]), (72110, 72142, [2]), (72176, 72201, [2, 5]), (72214, 72250, [3, 4]),
         (72296, 72334, [4, 5]), (72437, 72494, [5, 6]), (72510, 72524, [6]), (72535, 72573, [6]), (72617, 72659, [6, 7]), (72787, 72857, [8, 9]), (72864, 72911, [10, 11]),
         (72936, 72952, [11]), (72992, 73004, [12]), (73079, 73114, [12, 14]), (73136, 73152, [12, 13]), (73172, 73190, [12, 13]), (73212, 73236, [14]), (73260, 73305, [15]),
         (73419, 73473, [16]), (73494, 73510, [17]), (73520, 73571, [17]), (73630, 73647, [18]), (73737, 73791, [18]), (73813, 73830, [19]), (73840, 73858, [19, 21]),
         (73881, 73919, [20, 21]), (73959, 73973, [20]), (74044, 74081, [20]), (74104, 74122, [22]), (74143, 74162, [22]), (74172, 74216, [22]), (74269, 74277, [22]),
         (74349, 74365, [22])]
# marcas latinas (1-based): linha do título «CAP.» -> capítulo NV (a partir dela); cortes extras dentro do cap. IV e do «XX [XXI]»
MARCAS_LA = [(71828, 1), (72018, 2), (72255, 3), (72290, 4), (72344, 5), (72358, 5), (72388, 6), (72585, 7), (72689, 8), (72759, 9), (72769, 10), (72951, 11), (72978, 12),
             (73076, 13), (73235, 14), (73309, 15), (73341, 16), (73387, 17), (73613, 18), (73714, 19), (73863, 21), (73933, 20), (74035, 22)]


def cap_la(ln):
    c = 1
    for m, cc in MARCAS_LA:
        if ln >= m:
            c = cc
    return c


SEG = {}  # cap -> [(a, b, lg)]  (1-based, inclusivo em a, exclusivo em b)
gr = sorted(GREGO)
pos = A0
for a, b, caps in gr:
    if a > pos:
        cortes = [pos] + [m for m, _ in MARCAS_LA if pos < m < a] + [a]
        for x, y in zip(cortes, cortes[1:]):
            SEG.setdefault(cap_la(x), []).append((x, y, 'la'))
    for c in caps:
        SEG.setdefault(c, []).append((a, b + 1, 'grc'))
    pos = b + 1
if pos < A1:
    cortes = [pos] + [m for m, _ in MARCAS_LA if pos < m < A1] + [A1]
    for x, y in zip(cortes, cortes[1:]):
        SEG.setdefault(cap_la(x), []).append((x, y, 'la'))


def coluna(ln):  # PG 87/1: números de coluna lidos do OCR a cada ~80 linhas (1149 em 71895 … 1179 em 74320), interpolados
    return 1149 + int(30 * (ln - 71895) / (74320 - 71895))


n = 0
for cap in C.CAPS:
    segs = [s for s in sorted(SEG.get(cap, [])) if '\n'.join(L[s[0] - 1:s[1] - 1]).strip()]
    util = [s for s in segs if len(re.findall(r'\w', '\n'.join(L[s[0] - 1:s[1] - 1]))) > 60]
    if not util:
        C.ausente(cap, 'gregos', 'Procópio de Gaza, Commentarii in III Regum (PG 87/1, ~1148–1180): nenhum comentário a este capítulo no OCR.')
        continue
    partes, cols, ng, nl = [], [], 0, 0
    for a, b, lg in util:
        t = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a - 1:b - 1]).strip())
        partes.append(f'[OCR, linhas {a}–{b - 1}; {"latim (Lavater)" if lg == "la" else "grego (catena)"}]\n\n{t}')
        cols += [coluna(a), coluna(b - 1)]
        ng += lg == 'grc'
        nl += lg == 'la'
    corpo = '\n\n'.join(partes)
    campos = {'Autor': 'Procópio de Gaza (c. 465–528)', 'Obra': 'Commentarii in libros Regum: Εἰς τὴν τρίτην τῶν Βασιλειῶν (I Reis)', 'Passagem': f'1 Rs {cap}',
              'Edição': f'PG 87/1, c. ~{min(cols)}–{max(cols)} (estimadas pelos números de coluna do OCR; o comentário a III Reg. ocupa c. ~1148–1180)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'os trechos do comentário atribuídos a este capítulo (latim: títulos «CAP.» do OCR; grego: blocos ligados ao capítulo pelo conteúdo e por Teodoreto; aproximado; grego e latim vêm em blocos separados)',
              'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('OCR do archive.org: grego (escólios) e latim (Lavater) em blocos seguidos; o latim sai legível, o grego com acentos e letras trocados. Procópio é catena: grande parte é Teodoreto '
            '(Quaestiones in Regn.), com Áquila, Símaco, Teodócio e Josefo: citar o autor original quando o trecho for o mesmo. Para o grego limpo, comparar com Teodoreto '
            '(teodoreto-quaestiones-in-regnorum.md). A numeração do latim de Lavater (Vulgata) já está convertida à hebraica.')
    C.gravar(cap, 'procopio-commentarii-in-regna', 'Procópio de Gaza, Commentarii in III Regum (I Reis)', campos, corpo, nota)
    n += 1
    print(f'1 Rs {cap:2d}: {ng} blocos gregos + {nl} latinos, {len(corpo)//1024 or 1} KB, c. {min(cols)}–{max(cols)}')
print(n, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
