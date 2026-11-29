"""Paterius, Liber testimoniorum (Expositio Veteris ac Novi Testamenti), «In librum Josue» (PL 79, 784-786), por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-paterio.py

Baixa UMA vez o texto 8106 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN), o mesmo de Números. Josué
não tem livro próprio: é o final do «Liber quintus» (De testimoniis in Deuteronomium), sob o título «IN LIBRUM JOSUE», e só tem
dois excertos de Gregório Magno (Moralia in Iob): cap. I = Js 15,19 (o «irriguum superius et inferius») e cap. II = Js 16,10
(o cananeu tributário de Efraim). Cada um traz a nota de Migne com o livro dos Moralia.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN'
GRUPO = 'paterio'
L = C.cc_linhas(8106)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM JOSUE', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER SEXTUS\. De testimoniis in librum Judicum', l))
heads = [i for i in range(a0, a1) if re.match(r'^\s+(CAPUT PRIMUM|CAP\. [IVXLC]+|CAPUT [IVXLC]+)\.', L[i])]
fins = heads[1:] + [a1]
MAPA = {1: 15, 2: 16}
ROM = ['', 'I', 'II']
por = {c: [] for c in C.CAPS}
for k, (a, b) in enumerate(zip(heads, fins), start=1):
    por[MAPA[k]].append((k, C.cortar(L, a, b)))
assert len(heads) == 2, heads
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Paterius, Liber testimoniorum, In librum Josue: só dois excertos (Js 15,19 e 16,10); nada sobre Js {cap}.')
        continue
    corpo = '\n\n'.join(f'**[Paterius, In librum Josue, cap. {ROM[k]}]**\n\n{t}' for k, t in por[cap])
    campos = {
        'Autor': 'Paterius, notário de São Gregório Magno (séc. VI–VII)',
        'Obra': 'Liber testimoniorum (Expositio Veteris ac Novi Testamenti), «In librum Josue»',
        'Passagem': f'Js {cap}; ' + ', '.join(f'In librum Josue, cap. {ROM[k]}' for k, t in por[cap]),
        'Edição': C.edicao_pl(79, corpo),
        'Fonte': URL,
        'Cobre': 'o único excerto de Gregório Magno (Moralia in Iob) que Paterius reúne sobre este versículo',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Excerto de Gregório Magno (cap. I: Diálogos III; cap. II: Moralia in Iob IV, 44; a nota de Migne no fim da coluna e o texto dão o livro), '
            'sem comentário de Paterius. Josué não tem livro próprio em Paterius: os dois excertos fecham o livro V. '
            'Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'paterio-liber-testimoniorum-in-iosue', 'Paterius, Liber testimoniorum, In librum Josue (excertos de Gregório Magno)', campos, corpo, nota)
print('arquivos:', [c for c in C.CAPS if por[c]])
C.gravar_extras(GRUPO)
C.finalizar()
