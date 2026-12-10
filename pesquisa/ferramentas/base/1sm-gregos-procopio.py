"""Procópio de Gaza, Commentarii in libros Regum: «Εἰς τὴν πρώτην τῶν Βασιλειῶν» = I Samuel (PG 87/1, ~1080–1120), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-gregos-procopio.py

Usa o mesmo OCR do archive.org do script de Juízes (patrologiaecurs267unkngoog, PG 87/1; só o _djvu.txt, cache proc_lat_djvu.txt, copiado de cache/juizes; fica):
https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt . O outro OCR do archive.org (patrologiae_cursus_completus_gr_vol_087_1) é muito pior
(o latim sai como «grego»); descartado.
Como é: catena (Teodoreto quase inteiro, Orígenes, Aquila/Símaco/Teodócio, Diodoro) com lemas da LXX e o latim de Lavater (colunas paralelas; o OCR põe o bloco grego e o latim
em seguida, e o latim sai legível, o grego com acentos trocados). O comentário vai da linha «ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ TON ΒΑΣΙΛΕΙΩΝ» (~66280) até «IN LIBRUM SECUNDUM REGUM» (~69547).
FRONTEIRAS: os títulos «ΚΕΦΑΛ. n'» (grego) e «CAP. n.» (latim, numeração de Lavater) do OCR, lidos à mão (tabela G/L abaixo); o grego de cada capítulo vem antes do latim dele
na página (±60 linhas), por isso cada capítulo vai da primeira marca (grega ou latina) até a marca latina do capítulo seguinte; o trecho que mistura o fim de um capítulo com o começo do outro
entra nos dois (APROXIMADO). Lavater numera 28–30 como XXVII–XXIX [LXX entre colchetes: XXVIII–XXX]. Sem comentário (e sem marca): 1 Sm 23, 27 e 31.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(66000, 66400) if 'ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ' in L[i]) + 1       # linha 1-based
A1 = next(i for i in range(69400, 69700) if 'IN LIBRUM SECUNDUM REGUM' in L[i]) - 1  # antes de «ΕΙΣ ΤΗΝ ΔΕΥΤΕΡΑΝ»
print('linhas', A0, A1)

# capítulo: (linha da marca grega ou None, linha da marca latina ou None)
GL = {1: (66330, 66409), 2: (66370, 66448), 3: (66731, 66804), 4: (66897, 66886), 5: (None, 66925), 6: (66954, 67015), 7: (67083, 67100), 8: (67121, 67134),
      9: (67217, 67170), 10: (67297, 67284), 11: (None, 67443), 12: (67398, 67458), 13: (None, 67474), 14: (67628, 67549), 15: (67681, 67747), 16: (67932, 67903),
      17: (68027, None), 18: (68238, 68168), 19: (68341, 68395), 20: (68378, 68432), 21: (68609, 68533), 22: (68779, 68796), 24: (68929, 68853), 25: (68945, 68876),
      26: (69213, 69156), 28: (69257, 69197), 29: (69403, 69435), 30: (69431, 69463)}
caps = sorted(GL)
start = {c: min(x for x in GL[c] if x) for c in caps}
start[1] = A0
FAIXAS = {}
for k, c in enumerate(caps):
    prox = caps[k + 1] if k + 1 < len(caps) else None
    if prox:
        fim = max(start[prox], GL[prox][1] or 0)
    else:
        fim = A1 + 1
    if k + 1 < len(caps) and fim <= start[c]:
        fim = start[prox] if start[prox] > start[c] else start[c] + 40
    FAIXAS[c] = (start[c], fim)
# 4 e 5: o grego do cap. 5 (sem marca) cai entre 66897 e 66954; fica no 5 também
FAIXAS[5] = (66897, FAIXAS[5][1])
# 11: só o latim (o grego do 11 não tem marca; vem dentro do 10)
EXTRA = {24: [(68929, 68945)], 26: [(69213, 69257)]}
ROT = {1: 'prólogo, Elcana e Ana (1 Sm 1)', 2: 'o cântico de Ana (1 Sm 2,1-10) e os filhos de Eli', 3: 'o chamado de Samuel; a lâmpada de Deus (1 Sm 3)', 4: 'Eli, a arca tomada (1 Sm 3,14; 4)',
       5: 'Dagon, as hemorroidas (1 Sm 5,6)', 6: 'a arca no campo dos filisteus (1 Sm 6)', 7: 'Astarote (1 Sm 7,4)', 8: 'os filhos de Samuel (1 Sm 8)', 9: 'Saul, belo e grande (1 Sm 9)',
       10: 'Saul beijado e ungido; sinais (1 Sm 10)', 11: 'Naás: «arrancar o olho direito» (1 Sm 11,2)', 12: 'Samuel renuncia (1 Sm 12)', 13: 'Saul «filho de um ano» (1 Sm 13,1)',
       14: 'o efod; Jônatas (1 Sm 14)', 15: 'Deus «se arrepende» (1 Sm 15,11 ss.)', 16: 'Davi ungido (1 Sm 16)', 17: 'Golias (1 Sm 17)', 18: 'Davi e Saul (1 Sm 18)', 19: 'Mical, Naiot (1 Sm 19)',
       20: 'Jônatas e Davi (1 Sm 20)', 21: 'os pães da proposição, Aquis (1 Sm 21)', 22: 'Doeg e os sacerdotes de Nobe (1 Sm 22)', 24: 'a gruta (1 Sm 24)', 25: 'Nabal (1 Sm 25)',
       26: 'Davi poupa Saul (1 Sm 26)', 28: 'Davi guarda de Aquis; a pitonisa de Endor (1 Sm 28)', 29: 'os sátrapas e Davi (1 Sm 29)', 30: 'Siceleg e os amalecitas (1 Sm 30)'}
NUMS = [(i + 1, int(m.group())) for i, l in enumerate(L) if (m := re.fullmatch(r'(?:108\d|109\d|11[01]\d|1120)', l.strip())) and A0 - 50 <= i + 1 <= A1 + 20]


def colunas(a, b):
    ant = [n for i, n in NUMS if i <= a]
    dentro = [n for i, n in NUMS if a < i <= b]
    xs = ([ant[-1]] if ant else []) + dentro
    return (min(xs), max(xs)) if xs else None


n = 0
for cap in C.CAPS:
    if cap not in FAIXAS:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in I Regum (PG 87/1, ~1080–1120): nenhum comentário a este capítulo (catena seletiva; sem marca de capítulo no OCR).')
        continue
    a, b = FAIXAS[cap]
    txt = '\n'.join(L[a - 1:b - 1]).strip()
    for xa, xb in EXTRA.get(cap, []):  # o grego deste capítulo que cai dentro da faixa do capítulo vizinho
        txt += f'\n\n[... mais adiante na mesma página do OCR (linhas {xa}-{xb}), o grego deste capítulo:]\n\n' + '\n'.join(L[xa - 1:xb - 1]).strip()
    txt = re.sub(r'\n{3,}', '\n\n', txt)
    cs = colunas(a, b)
    ed = f'PG 87/1, c. ~{cs[0]}–{cs[1]} (estimadas pelos números de página do OCR; o comentário a I Reg. ocupa c. ~1080–1120)' if cs else 'PG 87/1, ~1080–1120'
    campos = {'Autor': 'Procópio de Gaza (c. 465–528)', 'Obra': 'Commentarii in libros Regum: Εἰς τὴν πρώτην τῶν Βασιλειῶν (I Samuel)', 'Passagem': f'1 Sm {cap}; {ROT[cap]}',
              'Edição': ed, 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'o trecho do comentário atribuído a este capítulo (fronteiras lidas dos títulos «ΚΕΦΑΛ.»/«CAP.» do OCR; aproximado; o fim do capítulo anterior e o começo deste podem se repetir)',
              'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('OCR do archive.org: grego (escólios) e latim (Lavater) em blocos seguidos; o latim sai legível, o grego com acentos e letras trocados. Procópio é catena: grande parte é Teodoreto '
            '(Quaestiones in Regn.), com Orígenes, Aquila, Símaco, Teodócio e Diodoro: citar o autor original quando o trecho for o mesmo. «C. L.» ao fim de um escólio é sigla do editor. '
            'Para o grego limpo, comparar com Teodoreto (teodoreto-quaestiones-in-regnorum.md).')
    C.gravar(cap, 'procopio-commentarii-in-regna', 'Procópio de Gaza, Commentarii in I Regum (I Samuel)', campos, txt, nota)
    n += 1
    print(f'1 Sm {cap:2d}: linhas {a}-{b} {len(txt)//1024 or 1} KB {cs}')
print(n, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
