"""Cornélio a Lápide, Commentaria in librum secundum Paralipomenon (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt; o `baixar` o acha lá). O comentário a II Par. vai de
«COMMENTARIA IN LIBRUM SECUNDUM PARALIPOMENON» (logo depois do cap. 29 de I Par.) ao «COMMENTARIA IN ESDRAM ET NEHEMIAM»; cada capítulo abre com «CAPUT» e «SYNOPSIS CAPITIS»
(o OCR estropia as duas palavras; a sinopse do cap. 16 saiu como «bxINOPSIS»). Numeração da Vulgata (= NV, salvo 1,18 e 13,23). Lápide remete a 3–4 Reg. nos capítulos paralelos.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
i0 = next(i for i in range(94000, 96500) if re.search(r'LIBRUM\s+SEGUNDUM', L[i]) and any('PARALIP' in x for x in L[i:i + 3]))
ini = i0 - 3
fim = next(i for i in range(i0 + 4000, i0 + 6000) if re.search(r'ESDRAM\s+ET\s+NEH', L[i])) - 4
syn = [i for i in range(i0, fim) if re.match(r'^\W*[A-Za-z]{0,4}NOP[S5]\w{1,3}\s+\S{4,}', L[i], re.I)]
assert len(syn) == 36, len(syn)
fim = next(i for i in range(syn[-1], fim) if re.match(r'^\W*PRO[CO]EMIUM', L[i]))  # o «Proemium» ao tomo seguinte (Esdras…) fica fora
starts = {1: ini}
for n, s in enumerate(syn, 1):
    if n == 1:
        continue
    cl = [i for i in range(s - 6, s) if re.search(r'\bAPUT\b|\bAVUT\b', L[i])]
    starts[n] = cl[-1] if cl else s - 2
for n in range(1, 36):
    assert starts[n] < starts[n + 1], (n, starts[n], starts[n + 1])
print('inícios:', starts)
for n in C.CAPS:
    a = starts[n]
    b = starts[n + 1] if n < 36 else fim
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in librum secundum Paralipomenon, ed. Lyon (Pelagaud), t. II',
        'Passagem': f'2 Cr {n}' + (' (com o título do livro)' if n == 1 else ''),
        'Edição': 'Lyon, Pelagaud, t. II (Josué a Macabeus), pp. ~717–774; OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-ii-paralipomenon', 'Cornélio a Lápide, Commentaria in librum II Paralipomenon', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos no meio. Corte pelas «SYNOPSIS CAPITIS»: o trecho abre com o «CAPUT» e a sinopse. '
             'Numeração da Vulgata (hebr. 1,18 = Vg 2,1; hebr. 13,23 = Vg 14,1). Nos capítulos paralelos de Reis Lápide só remete («Hoc caput explicavi 3. Reg. N»); os capítulos sem paralelo em Reis (16, 20, 22, 26, 30, 35, 36) são mais longos.')
    print(f'2 Cr {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
