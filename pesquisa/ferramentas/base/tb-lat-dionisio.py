"""Dionísio Cartuxo (1402–1471), Enarratio in Tobiam (Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…, 1551), por capítulo de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-lat-dionisio.py

Mesmo volume do ne-lat-dionisio.py: https://archive.org/details/bub_gb_5Y9z9osxBkQC (pesquisa/cache/esdras/dionisio_1551_djvu.txt). A «Enarratio in librum Tobiae» (Proemium + Art. I–XIV)
vai da linha 26403 (L1BRVM TOBIAE) a 28441 («FINIS»; depois vem «In librum Iudith»). Os «Articuli» são os capítulos da Vulgata (Art. n = cap. n); inícios fixados à mão pelas linhas
«Elucidatio/Declaratio/Expositio Cap. N» do OCR (o cap. 1, pelo Proemium; o cap. 5, «Tunc respondit patri suo» e o 13, «Aperiens Tobias senior»). Numeração da Vulgata de Jerônimo.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
OCR = 'https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
# números de linha de 1 em 1 (grep -n); L é 0-based
INI = {1: 26403, 2: 26754, 3: 26912, 4: 27190, 5: 27323, 6: 27443, 7: 27626, 8: 27719, 9: 27806, 10: 27861, 11: 27936, 12: 28014, 13: 28172, 14: 28362}
FIM = 28441
assert 'TOBIAE' in L[26404] and 'FINIS' in L[FIM - 1], (L[26404], L[FIM - 1])
for n in range(1, 14):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 14 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in librum Tobiae, in Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…',
        'Passagem': f'Tb {n}' + (' (com o Proemium)' if n == 1 else '') + ' (Art. ' + str(n) + '; Vulgata de Jerônimo)',
        'Edição': 'Colônia (?), 1551 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'a enarratio ao capítulo (elucidação literal, com o texto bíblico entre colchetes, depois moral e alegórica); inícios pelos marcadores «Elucidatio Cap. N» do OCR (±1 página); OCR ruim',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'dionisio-cartuxo-enarratio-in-tobiam', 'Dionísio Cartuxo, Enarratio in librum Tobiae', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
             'Os «Articuli» de Dionísio coincidem com os capítulos da Vulgata. ' + C.NUMERACAO + ' O Proemium (cap. 1) discute o cânon (Jerônimo, os hagiógrafos) e a data da morte de Tobias; '
             'o cap. 13 traz a alegoria da Jerusalém celeste (Is 54; Ap 21) e o 14, as cronologias e Nínive/Naum.')
    print(f'Tb {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'tb-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in Tobiam (1551, archive.org bub_gb_5Y9z9osxBkQC, l. 26403–28441)', ['dionisio-cartuxo-enarratio-in-tobiam'],
            'OCR ruim; inícios pelos marcadores «Elucidatio Cap. N» (±1 página)')
