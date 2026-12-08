"""Paterius, Liber testimoniorum (Expositio Veteris ac Novi Testamenti), Livro VI «De testimoniis in librum Judicum» (PL 79, 783 ss.), por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-paterio.py

Baixa UMA vez o texto 8106 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN), o mesmo de Números e Josué. Juízes tem livro próprio, o «Liber sextus», com 8
capítulos, que são excertos de Gregório Magno (sobretudo Moralia in Iob), cada um com um título que diz o assunto e a nota de Migne com o livro dos Moralia:
I Gedeão debulha o trigo, o anjo, o cabrito (Jz 6,11-21) → Jz 6; II a luta de Gedeão contra Madiã, as figuras da Encarnação (o velo e os trezentos) → Jz 6 e 7 (aproximado);
III Manué vê o anjo («morreremos») → Jz 13; IV Sansão em Gaza e as portas → Jz 16; V a queixada do jumento → Jz 15; VI Sansão cego na mó → Jz 16; VII o templo derrubado → Jz 16;
VIII a tribo de Benjamim e a vingança de Israel (Gabaá) → Jz 20 (aproximado; vale também para Jz 19 e 21).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN'
GRUPO = 'paterio'
L = C.cc_linhas(8106)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SEXTUS\. De testimoniis in librum Judicum', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER SEPTIMUS\.', l))
heads = [i for i in range(a0, a1) if re.match(r'^\s+(CAPUT PRIMUM|CAP\. [IVXLC]+|CAPUT [IVXLC]+)\.', L[i])]
assert len(heads) == 8, heads
fins = heads[1:] + [a1]
MAPA = {1: [6], 2: [6, 7], 3: [13], 4: [16], 5: [15], 6: [16], 7: [16], 8: [20]}
ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']
APROX = {2, 8}
por = {c: [] for c in C.CAPS}
for k, (a, b) in enumerate(zip(heads, fins), start=1):
    for c in MAPA[k]:
        por[c].append((k, C.cortar(L, a, b)))
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Paterius, Liber testimoniorum, Livro VI (Juízes): só 8 excertos (Jz 6, 7, 13, 15, 16, 20); nada sobre Jz {cap}.')
        continue
    corpo = '\n\n'.join(f'**[Paterius, In librum Judicum, cap. {ROM[k]}]**\n\n{t}' for k, t in por[cap])
    ap = [ROM[k] for k, t in por[cap] if k in APROX]
    campos = {
        'Autor': 'Paterius, notário de São Gregório Magno (séc. VI–VII)',
        'Obra': 'Liber testimoniorum (Expositio Veteris ac Novi Testamenti), Livro VI «De testimoniis in librum Judicum»',
        'Passagem': f'Jz {cap}; ' + ', '.join(f'In librum Judicum, cap. {ROM[k]}' for k, t in por[cap]) + (f' (aproximado nos caps. {", ".join(ap)})' if ap else ''),
        'Edição': C.edicao_pl(79, corpo),
        'Fonte': URL,
        'Cobre': 'os excertos de Gregório Magno (Moralia in Iob e outros) que Paterius reúne sobre este passo de Juízes',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Excertos de Gregório Magno, sem comentário de Paterius; a nota de Migne no fim da coluna dá o livro dos Moralia. '
            'Atribuição ao capítulo pelo título do excerto: aproximada nos caps. II (as duas figuras: velo e trezentos) e VIII (Jz 19–21 numa só). '
            'Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'paterio-liber-testimoniorum-in-iudices', 'Paterius, Liber testimoniorum, In librum Judicum (excertos de Gregório Magno)', campos, corpo, nota)
C.pista(19, GRUPO, 'Paterius, Liber testimoniorum VI, cap. VIII (Gabaá e a tribo de Benjamim; PL 79): cortado em Jz 20; vale também para Jz 19 e 21')
C.pista(21, GRUPO, 'Paterius, Liber testimoniorum VI, cap. VIII (Gabaá e a tribo de Benjamim; PL 79): cortado em Jz 20; vale também para Jz 19 e 21')
print('arquivos:', [c for c in C.CAPS if por[c]])
C.gravar_extras(GRUPO)
C.finalizar()
