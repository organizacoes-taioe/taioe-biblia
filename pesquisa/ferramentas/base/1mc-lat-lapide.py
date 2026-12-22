"""Cornélio a Lápide, Commentaria in librum primum Machabaeorum (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo de I Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt). Os Macabeus vêm no fim do volume, depois de Ester:
«COMMENTARIA IN LIBROS MACHABAEORUM / ARGUMENTUM» (l. ~122391) + «PROLEGOMENA IN LIBROS MACHABAEORUM» (l. 122521) vão ao cap. 1; os 16 «CAPUT … / SYNOPSIS CAPITIS»
do livro I (o OCR estropia C por G/O); o livro II começa em «COMMENTARIA IN LIBRUM SECUNDUM MACHABAEORUM» (l. ~132576). Inícios fixados à mão (números de linha de 1 em 1, como no grep -n).
Lápide comenta pela Vulgata.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
INI = {1: 122390, 2: 124027, 3: 124874, 4: 125502, 5: 126216, 6: 126658, 7: 127252, 8: 127669, 9: 128173, 10: 129204, 11: 129951, 12: 130656, 13: 130988, 14: 131482, 15: 131913, 16: 132387}
FIM = 132576
assert 'ARGUMENTUM' in ' '.join(L[INI[1] - 1:INI[1] + 12]), L[INI[1] - 1:INI[1] + 12]
assert 'SECUNDUM' in ' '.join(L[FIM - 1:FIM + 6]), L[FIM - 1:FIM + 6]
for n in range(1, 16):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 16 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in librum primum Machabaeorum, ed. Lyon (Pelagaud), t. II (Historialia, Josué a Macabeus)',
        'Passagem': f'1 Mc {n}' + (' (com o «Argumentum» e os «Prolegomena» aos livros dos Macabeus)' if n == 1 else '') + ' (Lápide comenta pela Vulgata)',
        'Edição': 'Lyon, Pelagaud, t. II, pp. ~957–1040 (I Macabeus); OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-i-machabaeorum', 'Cornélio a Lápide, Commentaria in librum primum Machabaeorum', campos, corpo,
             'OCR do archive.org: estropia «æ» e «C» (CAPUT lido GAPUT/OAPUT), mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos («COMMENTARIA IN LIB. I MACHABAEORUM. Cap. N»). '
             'Corte pelos «CAPUT / SYNOPSIS CAPITIS». ' + C.NUMERACAO + ' O cap. 1 traz o «Argumentum» e os «Prolegomena» (autores, cânon, hebraico perdido, os Macabeus como família, Josefo).')
    print(f'1 Mc {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '1mc-lat-lapide.py', 'Lápide, Commentaria in I Machabaeorum (Lyon t. II, OCR archive.org, cache 1samuel, l. 122390–132576)', ['lapide-commentaria-in-i-machabaeorum'],
            'OCR médio; corte pelos CAPUT/SYNOPSIS (±1 pág.); cap. 1 inclui Argumentum e Prolegomena; numeração Vg')
