"""Cornélio a Lápide, Commentaria in librum primum Paralipomenon (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt; o `baixar` o acha lá). O livro vai do «COMMENTARIA IN LIBRUM PRIMUM PARALIPOMENON»
(com o Argumentum) ao «IN LIBRUM SEGUNDUM»; cada capítulo abre com «CAPUT» e «SYNOPSIS CAPITIS». A sinopse do cap. 28 não saiu no OCR (achado pelo cabeçalho «CAPUT VIGESIMUM OCTAVUM»).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
fim_k = next(i for i, l in enumerate(L) if re.search(r'LIBRUM\s+SEGUNDUM', l) and any('PARALIP' in x for x in L[i:i + 3]) and i > 91000)
ini = next(i for i in range(fim_k - 6000, fim_k) if re.search(r'IN\s+LIBRUM\s+PRIMUM', L[i]) and any('PARALIP' in x for x in L[i:i + 4])) - 1
fim = fim_k - 2
syn = [i for i in range(ini, fim) if re.search(r'S[YI]+NOP[S5][IT]S', L[i]) and re.search(r'CAP|GAP', L[i], re.I)]
cap28 = next(i for i in range(ini, fim) if re.search(r'[CG]APUT\s+[VY]IGESIMUM\s+[OG]+TAYUM|[CG]APUT\s+[VY]IGESIMUM\s+OCTAVUM', L[i]))
starts = {1: ini}
heads = []
for s in syn[1:]:
    cl = [i for i in range(s - 6, s) if re.match(r'^\W*([CG]APUT|CAVUT|Caput)\s+\S{4,}', L[i])]
    heads.append(cl[-1] if cl else s - 1)
heads.append(cap28)
heads = sorted(set(heads))
assert len(heads) == 28, (len(syn), len(heads))
for n, h in zip(range(2, 30), heads):
    starts[n] = h
for n in range(1, 29):
    assert starts[n] < starts[n + 1], (n, starts[n], starts[n + 1])
print('inícios:', starts)
for n in C.CAPS:
    a = starts[n]
    b = starts[n + 1] if n < 29 else fim
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in librum primum Paralipomenon, ed. Lyon (Pelagaud), t. II',
        'Passagem': f'1 Cr {n}' + (' (com o Argumentum do livro)' if n == 1 else ''),
        'Edição': 'Lyon, Pelagaud, t. II (Josué a Macabeus), pp. ~676–708; OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-i-paralipomenon', 'Cornélio a Lápide, Commentaria in librum I Paralipomenon', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde os números de versículo; cabeçalhos de página soltos no meio. Corte pelas «SYNOPSIS CAPITIS»: o trecho abre com o «CAPUT» e a sinopse do capítulo. '
             'Para as genealogias (1–9) Lápide é breve e remete aos capítulos paralelos de Gênesis e Números; os capítulos 10–21 repetem 1–2 Sm.')
    print(f'1 Cr {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
