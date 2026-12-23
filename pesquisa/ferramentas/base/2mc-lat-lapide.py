"""Cornélio a Lápide, Commentaria in librum secundum Machabaeorum (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo de II Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt). O livro II começa em
«COMMENTARIA IN LIBRUM SECUNDUM MACHABAEORUM / ARGUMENTUM» (l. ~132575) e vai até «DE LIBRO TERTIO MACHABAEORUM» (l. 140919; o III Mac é apócrifo, fora do nosso cânon e desta pesquisa).
Os 15 «CAPUT … / SYNOPSIS CAPITIS» (o OCR estropia C por G/O; os cabeçalhos dos caps. 4 e 7 saíram truncados) foram fixados à mão (números de linha de 1 em 1, como no grep -n).
O Argumentum vai ao cap. 1. Lápide comenta pela Vulgata.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
INI = {1: 132575, 2: 133523, 3: 134159, 4: 134526, 5: 135169, 6: 135540, 7: 135979, 8: 137275, 9: 137693, 10: 138072, 11: 138419, 12: 138860, 13: 139532, 14: 139837, 15: 140320}
FIM = 140919
assert 'SECUNDUM' in ' '.join(L[INI[1] - 1:INI[1] + 6]), L[INI[1] - 1:INI[1] + 6]
assert 'TERTIO' in L[FIM - 1], L[FIM - 1]
for n in range(1, 15):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 15 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in librum secundum Machabaeorum, ed. Lyon (Pelagaud), t. II (Historialia, Josué a Macabeus)',
        'Passagem': f'2 Mc {n}' + (' (com o «Argumentum» ao livro II)' if n == 1 else '') + ' (Lápide comenta pela Vulgata)',
        'Edição': 'Lyon, Pelagaud, t. II, pp. ~1045 em diante (II Macabeus; página do cap. 2 = 1046, conferir); OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras'
                 + ('; o começo do capítulo (cabeçalho «CAPUT» e «SYNOPSIS») saiu truncado no OCR, início fixado pela posição' if n in (4, 7) else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-ii-machabaeorum', 'Cornélio a Lápide, Commentaria in librum secundum Machabaeorum', campos, corpo,
             'OCR do archive.org: estropia «æ» e «C» (CAPUT lido GAPUT/OAPUT), mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos («COMMENTARIA LIB. II MACHABAEORUM. Cap. N»). '
             'Corte pelos «CAPUT / SYNOPSIS CAPITIS». ' + C.NUMERACAO + ' O cap. 1 traz o «Argumentum» do livro II (as cartas circulares, a autoria remetida ao Prooemium do livro I).')
    print(f'2 Mc {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '2mc-lat-lapide.py', 'Lápide, Commentaria in II Machabaeorum (Lyon t. II, OCR archive.org, cache 1samuel, l. 132575–140919)', ['lapide-commentaria-in-ii-machabaeorum'],
            'OCR médio; corte pelos CAPUT/SYNOPSIS (±1 pág.; cabeçalhos dos caps. 4 e 7 truncados no OCR); cap. 1 inclui o Argumentum; numeração Vg')
