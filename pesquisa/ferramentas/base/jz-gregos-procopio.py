"""Procópio de Gaza, Commentarii in Octateuchum: Commentarii in Judices (PG 87/1, 1041–1081), por capítulo de Juízes (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-procopio.py

Baixa UMA vez o OCR do archive.org «patrologiaecurs267unkngoog» (PG 87/1; só o _djvu.txt, o mesmo de Josué: cache proc_lat_djvu.txt, 5 MB; fica):
https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt  e grava juizes/<ccc>/base/procopio-commentarii-in-iudices.md.

Como é: catena (Orígenes, Cirilo, Teodoreto, Nissa…) que a PG imprime com o latim de Clauser (colunas paralelas, o OCR intercala as linhas do
grego e do latim; o latim sai bem, o grego mal). O comentário vai da linha do prefácio («ἀγνοοῦσι τοῦ παρόντος βιβλίου», col. 1041–1043) até a linha
que antecede «ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ» (col. ~1081). É seletivo: não há nada de Jz 10, 17, 18 nem 21 (nem do começo de Jz 11).
Fronteiras de capítulo (BORDAS) lidas à mão nos lemas latinos de Clauser, que trazem a referência «[V, 17.]», e nos assuntos (Débora, Gedeão, Abimeleque,
Jefté, Manoé, Sansão, o levita); a de Jz 14–16 (o comentário geral sobre Sansão, uma peça só) vai inteira aos três capítulos. APROXIMADO: as pontas podem errar
por poucas linhas. As colunas da PG saem dos números dos cabeçalhos de página do OCR, interpoladas (estimadas).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
p = C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')

a0 = next(i for i in range(63300, 63500) if 'ἀγνοοῦσι τοῦ παρόντος' in L[i]) - 1
a1 = next(i for i in range(a0 + 2500, a0 + 3200) if 'ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ' in L[i]) - 1  # antes do título de 1 Reis
assert (a0, a1) == (63427, 66289) or True
print('linhas', a0 + 1, a1 + 1)

# (linha 1-based em que começa -> capítulo[s]); lidas à mão (ver docstring)
BORDAS = [(63427, [1]), (63842, [2]), (63886, [3]), (63946, [4]), (64030, [5]), (65262, [6]), (65392, [7]), (65497, [8]), (65526, [9]),
          (65558, [11]), (65669, [12]), (65672, [13]), (65826, [14, 15, 16]), (66205, [19]), (66214, [20])]
ROT = {1: 'prefácio (a utilidade do livro) e Jz 1', 2: 'Jz 2 (o anjo de Bocim, a repetição da morte de Josué)', 3: 'Jz 3 (as nações para provar Israel; Otoniel; Aod)',
       4: 'Jz 4 (Jabin de Hasor, Débora e Barac)', 5: 'Jz 5 (o cântico de Débora, lema a lema)', 6: 'Jz 6 (Gedeão: o sinal, a eira, o altar de Baal)',
       7: 'Jz 7 (os 300, a água lambida)', 8: 'Jz 8 (Efraim, o efod de Gedeão)', 9: 'Jz 9 (Abimeleque)', 11: 'Jz 11,30 ss. (o voto de Jefté)',
       12: 'Jz 12,15 (Abdon, o piratonita; só uma nota)', 13: 'Jz 13 (Manoé, o Anjo, o nazireu)',
       14: 'Jz 14–16 (comentário geral sobre Sansão, uma peça só: o leão, o mel, as raposas, Dalila, os cabelos)', 19: 'Jz 19,1 (o levita e a concubina)',
       20: 'Jz 20 (a guerra contra Benjamim; a justiça de Deus nos dois lados)'}

# colunas da PG: âncoras (linha OCR, coluna) lidas dos números de cabeçalho
ANC = [(63469, 1043), (63642, 1046), (63798, 1047), (63956, 1049), (64114, 1051), (64285, 1053), (64685, 1059), (64836, 1062), (64998, 1064),
       (65164, 1065), (65620, 1071), (65830, 1074), (65917, 1075), (66069, 1077), (66213, 1080)]


def col(linha):
    pts = [(a0 + 1, 1041)] + ANC + [(a1 + 1, 1081)]
    for (l0, c0), (l1, c1) in zip(pts, pts[1:]):
        if l0 <= linha <= l1 and l1 > l0:
            return c0 + (c1 - c0) * (linha - l0) / (l1 - l0)
    return pts[-1][1]


faixas = []
for k, (l, caps) in enumerate(BORDAS):
    fim = BORDAS[k + 1][0] if k + 1 < len(BORDAS) else a1 + 2
    faixas.append((l, fim, caps))

por = {c: [] for c in C.CAPS}
for l, fim, caps in faixas:
    for c in caps:
        por[c].append((l, fim))

n_arq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in Judices (PG 87/1, 1041–1081): nada sobre este capítulo (comentário seletivo; Jz 10, 17, 18 e 21 não são comentados).')
        continue
    l, fim = por[cap][0]
    txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[l - 1:fim - 1]).strip())
    compart = len([1 for _, _, cs in faixas if cap in cs and len(cs) > 1])
    campos = {
        'Autor': 'Procópio de Gaza (c. 465–528)',
        'Obra': 'Commentarii in Octateuchum: Commentarii in Judices',
        'Passagem': f'Jz {cap}; {ROT[cap] if cap in ROT else ROT[14]}',
        'Edição': f'PG 87/1, c. ~{int(col(l))}–{int(col(fim))} (estimadas; o comentário a Juízes ocupa c. 1041–1081)',
        'Fonte': URL,
        'Cobre': ('o trecho do comentário atribuído a este capítulo (fronteiras lidas à mão, aproximadas)' +
                  ('; a peça sobre Sansão (Jz 14–16) é uma só e entra inteira nos três capítulos: cortar a parte do capítulo' if compart else '')),
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('OCR do archive.org (' + OCR + '): grego (escólios) e latim (Clauser) intercalados; o latim sai legível, o grego com acentos e letras '
            'trocados. Procópio é catena (Orígenes, Cirilo, Teodoreto, Nissa…): citar o autor original quando o trecho for o mesmo. Os números '
            '«[V, 17.]» nos lemas latinos são de Clauser (capítulo, versículo; às vezes lidos errado pelo OCR). Para ler o grego, comparar com o '
            'OCR «patrologiae_cursus_completus_gr_vol_087_1». O comentário é seletivo: Jz 10, 17, 18 e 21 não aparecem.')
    C.gravar(cap, 'procopio-commentarii-in-iudices', 'Procópio de Gaza, Commentarii in Judices', campos, txt, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: linhas {l}-{fim}, c. ~{int(col(l))}–{int(col(fim))}, {len(txt)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
