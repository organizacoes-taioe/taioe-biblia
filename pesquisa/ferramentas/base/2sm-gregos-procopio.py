"""Procópio de Gaza, Commentarii in libros Regum: «Εἰς τὴν δευτέραν τῶν Βασιλειῶν» = II Samuel (PG 87/1, c. ~1119–1148), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-gregos-procopio.py

Mesmo OCR do archive.org do script de I Samuel (patrologiaecurs267unkngoog, PG 87/1; só o _djvu.txt, cache proc_lat_djvu.txt):
https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt . O comentário a II Reis (= II Samuel) vai da linha «IN LIBRUM SECUNDUM REGUM» (~69547)
até «IN LIBRUM TERTIUM REGUM» (~71825). Catena (Teodoreto quase inteiro, Aquila/Símaco/Teodócio, Diodoro) com lemas da LXX, e o latim de Lavater (blocos seguidos).
FRONTEIRAS: os títulos «ΚΕΦΑΛ. n'» (grego, numeração própria do catenista, ilegível no OCR) e «CAP. n [N]» (latim, Lavater; o número entre colchetes é o capítulo padrão) foram
lidos à mão e traduzidos para o capítulo NV pelo conteúdo do lema (tabela MARCAS). Cada trecho vai de uma marca à seguinte (grego ou latim); o grego de um capítulo às vezes vem depois
do latim do seguinte (o OCR põe os blocos por página): APROXIMADO. Sem marca (sem comentário): 2 Sm 4, 9, 20 (os lemas de 9 e 20 podem estar dentro dos vizinhos).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(69500, 69600) if 'IN LIBRUM SECUNDUM REGUM' in L[i]) + 2   # linha 1-based da primeira linha após o título
A1 = next(i for i in range(71700, 71900) if 'IN LIBRUM TERTIUM REGUM' in L[i])        # linha 1-based do título do livro seguinte (exclusive)
print('linhas', A0, A1)

# (linha 1-based da marca, capítulo NV, língua)
MARCAS = [(A0, 1, 'la'), (69760, 2, 'grc'), (69778, 2, 'la'), (69858, 3, 'la'), (69915, 3, 'grc'), (69981, 5, 'grc'), (70003, 5, 'la'), (70084, 6, 'grc'), (70102, 6, 'la'),
          (70247, 7, 'la'), (70266, 7, 'grc'), (70508, 8, 'la'), (70586, 8, 'grc'), (70638, 10, 'grc'), (70643, 11, 'grc'), (70648, 12, 'grc'), (70709, 10, 'la'), (70715, 11, 'la'),
          (70720, 12, 'la'), (70815, 13, 'la'), (70835, 14, 'la'), (70861, 15, 'la'), (70887, 13, 'grc'), (70907, 14, 'grc'), (70992, 16, 'grc'), (71030, 16, 'la'),
          (71126, 17, 'la'), (71157, 18, 'la'), (71199, 17, 'grc'), (71236, 18, 'grc'), (71307, 19, 'grc'), (71320, 21, 'grc'), (71331, 21, 'grc'), (71339, 22, 'grc'),
          (71346, 23, 'grc'), (71363, 19, 'la'), (71377, 21, 'la'), (71388, 21, 'la'), (71394, 22, 'la'), (71401, 23, 'la'), (71474, 24, 'la'), (71546, 24, 'grc')]
MARCAS.sort()
SEG = {}
for k, (ln, cap, lg) in enumerate(MARCAS):
    fim = MARCAS[k + 1][0] if k + 1 < len(MARCAS) else A1
    SEG.setdefault(cap, []).append((ln, fim, lg))
ROT = {1: 'a morte de Saul; o amalecita; o lamento (2 Sm 1,10 «χλιδών»: braçadeira)', 2: 'Davi em Hebron (2 Sm 2,1)', 3: 'os filhos de Davi; as concubinas de Saul (2 Sm 3,4.7)',
       5: 'Davi ungido rei; os coxos e cegos; Jebuseus; Aminadab (2 Sm 5)', 6: 'a arca; Oza; «dos príncipes de Judá» (2 Sm 6)', 7: 'Natã e o templo; a promessa a Davi (2 Sm 7)',
       8: 'Moabe medido com o cordel (2 Sm 8,2)', 10: 'Hanon e os embaixadores: as vestes cortadas (2 Sm 10,4)', 11: '«se a guerra vai bem» (2 Sm 11,7)', 12: 'o rico, o pobre e o hóspede: Natã (2 Sm 12,4)',
       13: 'Jonadab «muito sábio» (2 Sm 13,3)', 14: 'a mulher de Técua: «matemos-o pela vida do irmão» (2 Sm 14,7)', 15: 'a arca na fuga de Davi; Itai (2 Sm 15,25)',
       16: 'Siba e Mefiboset (2 Sm 16,4)', 17: 'Cusi, filho de Arqui (2 Sm 17)', 18: 'Absalão e a batalha; «não se porá em nós o coração» (2 Sm 18,3)',
       19: 'Joab «comandante-em-chefe» (2 Sm 19,13)', 21: 'Davi esgotado; o gigante de Gat (2 Sm 21,15.20)', 22: 'o cântico de Davi (2 Sm 22,1)', 23: 'as últimas palavras de Davi (2 Sm 23,2)',
       24: 'o recenseamento: «Vai, conta Israel» (2 Sm 24,1)'}
ANCORAS = [(69634, 1121), (69640, 1122), (69795, 1123), (69801, 1124), (69957, 1125), (69963, 1126), (70287, 1129), (70293, 1130), (70801, 1135), (70807, 1136),
           (71109, 1139), (71606, 1145), (71612, 1146)]


def coluna(ln):
    # a coluna da PG no começo da linha ln, interpolada pelas âncoras (números de coluna lidos do OCR)
    ant = [(l, c) for l, c in ANCORAS if l <= ln]
    dep = [(l, c) for l, c in ANCORAS if l > ln]
    if not ant:
        return ANCORAS[0][1] - 1
    if not dep:
        return ant[-1][1]
    (l0, c0), (l1, c1) = ant[-1], dep[0]
    return c0 + int((c1 - c0) * (ln - l0) / max(1, l1 - l0))


n = 0
for cap in C.CAPS:
    if cap not in SEG:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in II Regum (PG 87/1, ~1119–1148): nenhum comentário a este capítulo (catena seletiva; sem marca de capítulo no OCR).')
        continue
    partes, cols = [], []
    for a, b, lg in sorted(SEG[cap]):
        t = '\n'.join(L[a - 1:b - 1]).strip()
        t = re.sub(r'\n{3,}', '\n\n', t)
        partes.append(f'[OCR, linhas {a}–{b - 1}; marca {"latina (Lavater)" if lg == "la" else "grega («ΚΕΦΑΛ.»)"}]\n\n{t}')
        cols += [coluna(a), coluna(b - 1)]
    corpo = '\n\n'.join(partes)
    ed = f'PG 87/1, c. ~{min(cols)}–{max(cols)} (estimadas pelos números de coluna do OCR; o comentário a II Reg. ocupa c. ~1119–1148)'
    campos = {'Autor': 'Procópio de Gaza (c. 465–528)', 'Obra': 'Commentarii in libros Regum: Εἰς τὴν δευτέραν τῶν Βασιλειῶν (II Samuel)', 'Passagem': f'2 Sm {cap}; {ROT[cap]}',
              'Edição': ed, 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'os trechos do comentário atribuídos a este capítulo (fronteiras lidas dos títulos «ΚΕΦΑΛ.»/«CAP.» do OCR, traduzidos para o capítulo NV pelo lema; aproximado; grego e latim de um capítulo vêm em blocos separados)',
              'Oriental': 'sim', 'Língua': 'grc'}
    nota = ('OCR do archive.org: grego (escólios) e latim (Lavater) em blocos seguidos; o latim sai legível, o grego com acentos e letras trocados. Procópio é catena: grande parte é Teodoreto '
            '(Quaestiones in Regn.), com Aquila, Símaco, Teodócio e Diodoro: citar o autor original quando o trecho for o mesmo. «C. L.» ao fim de um escólio é sigla do editor. '
            'Para o grego limpo, comparar com Teodoreto (teodoreto-quaestiones-in-regnorum.md). A numeração do latim de Lavater (1–22) difere da NV; aqui já convertida.')
    C.gravar(cap, 'procopio-commentarii-in-regna', 'Procópio de Gaza, Commentarii in II Regum (II Samuel)', campos, corpo, nota)
    n += 1
    print(f'2 Sm {cap:2d}: {len(SEG[cap])} trechos, {len(corpo)//1024 or 1} KB, c. {min(cols)}–{max(cols)}')
print(n, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
