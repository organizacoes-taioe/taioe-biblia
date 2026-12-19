"""Cornélio a Lápide, Commentaria in Tobiam (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt). «COMMENTARIA IN TOBIAM / ARGUMENTUM» (l. 106988) vai até «COMMENTARIA IN JUDITH» (l. 112491).
Catorze «CAPUT … / SYNOPSIS CAPITIS» (OCR estropia G por C etc.): inícios fixados à mão (conferidos nas linhas «CAPUT» e «SYNOPSIS CAPITIS»; o cap. 5, pelo cabeçalho de página «COMMENTARIA IN TOBIAM. Cap. V.»).
Lápide comenta pela Vulgata de Jerônimo (numeração própria).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
INI = {1: 106986, 2: 107765, 3: 108329, 4: 109093, 5: 109655, 6: 110052, 7: 110587, 8: 110764, 9: 111038, 10: 111172, 11: 111311, 12: 111514, 13: 111919, 14: 112091}
FIM = 112491
assert 'TOBIAM' in ' '.join(L[106988:106992]) and 'JUDITH' in ' '.join(L[FIM:FIM + 8]), (L[106988:106992], L[FIM:FIM + 8])
for n in range(1, 14):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n]
    b = INI[n + 1] if n < 14 else FIM
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in Tobiam, ed. Lyon (Pelagaud), t. II (Historialia, Josué a Macabeus)',
        'Passagem': f'Tb {n}' + (' (com o «Argumentum» do livro)' if n == 1 else '') + ' (Lápide numera pela Vulgata de Jerônimo)',
        'Edição': 'Lyon, Pelagaud, t. II, pp. ~835–870 (Tobias); OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-tobiam', 'Cornélio a Lápide, Commentaria in Tobiam', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos («COMMENTARIA IN TOBIAM. Cap. N»). '
             'Corte pelos «CAPUT / SYNOPSIS CAPITIS». ' + C.NUMERACAO + ' O cap. 1 traz o «Argumentum» (autor, idade de Tobias, o nome, o texto hebraico/aramaico/grego do livro).')
    print(f'Tb {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'tb-lat-lapide.py', 'Lápide, Commentaria in Tobiam (Lyon t. II, OCR archive.org, cache 1samuel, l. 106988–112491)', ['lapide-commentaria-in-tobiam'],
            'OCR médio; corte pelos CAPUT/SYNOPSIS (±1 pág.); cap. 1 inclui o Argumentum; numeração Vg')
