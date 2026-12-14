"""Cornélio a Lápide, Commentaria in libros Regum (ed. Lyon, Pelagaud, t. II = Josué a Macabeus), «Commentaria in IIII Regum» (= 2 Reis), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-lapide.py

Usa o OCR do archive.org já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt, 7,5 MB; o `baixar` o acha lá).
O comentário a IV Regum (cap. 1–25 = 2 Rs 1–25, numeração da Vulgata) vai das linhas ~80965 («LIBRUM QUARTUM REGUM», com argumento) a ~91150 (antes de «COMMENTARIA IN LIBRUM PRIMUM PARALIPOMENON»).
Corte pelos 25 «SYNOPSIS CAPITIS» (cada capítulo abre com «CAPUT <ordinal>» e uma sinopse; o OCR estropia os ordinais, mas as 25 sinopses saem inteiras): início do capítulo = o «CAPUT» logo antes da sinopse (ou a própria sinopse).
Aproximado, ±1 página. O OCR é bom, mas estropia «æ», mistura as notas marginais no texto e perde os números de versículo: conferir na imagem antes de citar.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
ini = next(i for i, l in enumerate(L) if re.match(r'^\s*LIBRUM\s+QUARTUM\s+REGUM', l)) - 4
fim = next(i for i in range(ini + 1000, len(L)) if re.search(r'LIBRUM\s+PRIMUM\s*$', L[i])) - 3
syn = [i for i in range(ini, fim) if re.search(r'S[YI]+NOP[S5][IT]S', L[i]) and re.search(r'CAP|GAP', L[i], re.I)]
assert len(syn) == 25, len(syn)
starts = {1: ini}
for n in range(2, 26):
    s = syn[n - 1]
    cl = [i for i in range(s - 4, s) if re.match(r'^\s*[-]?(CAPUT|CAVUT|GAPUT|Caput)\s+[A-Z]{4,}', L[i])]
    starts[n] = (cl[-1] if cl else s - 1)
for n in range(1, 25):
    assert starts[n] < starts[n + 1], (n, starts[n], starts[n + 1])
print('inícios:', starts)
for n in C.CAPS:
    a = starts[n]
    b = starts[n + 1] if n < 25 else fim
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in libros Regum (IV Regum), ed. Lyon (Pelagaud), t. II',
        'Passagem': f'2 Rs {n}' + (' (com o Argumentum do livro)' if n == 1 else ''),
        'Edição': 'Lyon, Pelagaud, t. II (Josué a Macabeus), pp. ~592–680; OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras' + ('; o fim inclui um excurso cronológico (Sedecias, Tarquínio, os sete sábios)' if n == 25 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-iv-regum', 'Cornélio a Lápide, Commentaria in IV Regum', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde os números de versículo; cabeçalhos de página soltos no meio. Corte pelas sinopses «SYNOPSIS CAPITIS»: o trecho abre com o «CAPUT» e a sinopse do capítulo.')
    print(f'2 Rs {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
