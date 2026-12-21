"""Dionísio Cartuxo (1402–1471), Enarratio in librum Judith (Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…, 1551), por capítulo de Judite.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-lat-dionisio.py

Mesmo volume do tb-lat-dionisio.py: https://archive.org/details/bub_gb_5Y9z9osxBkQC (pesquisa/cache/esdras/dionisio_1551_djvu.txt). A «Enarratio in librum Iudith» (Proemium + Art. 1–16)
vai da linha 28442 (depois do «FINIS» de Tobias) a 30266 («Enarratio in librum Hester»). Os «Articuli» são os capítulos da Vulgata (Art. n = cap. n); inícios fixados à mão pelas linhas
«Declaratio/Elucidatio/Expositio/Explanatio Cap. N» do OCR (os caps. 3, 8 e 14 sem o marcador legível: cap. 3 pela linha «Expositio cap. 3 Tunc miserunt legatos suos», cap. 8 pela
«Exhortatio … venerabilis viduae», cap. 14 pela linha «Expositio Cap. 14. Dixit autem Judith ad omnem populum»; o cap. 2, «Declaratio cap. 2 Anno tertiodecimo»; o cap. 1, pelo Proemium).
Numeração da Vulgata de Jerônimo.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jdt-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
OCR = 'https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
# números de linha de 1 em 1 (grep -n); L é 0-based
INI = {1: 28442, 2: 28588, 3: 28666, 4: 28729, 5: 28807, 6: 28950, 7: 29033, 8: 29122, 9: 29275, 10: 29588, 11: 29700, 12: 29791, 13: 29846, 14: 29951, 15: 30019, 16: 30076}
FIM = 30266
assert 'FINIS' in L[28440], L[28440]
assert 'HESTER' in ' '.join(L[FIM - 1:FIM + 3]).upper(), L[FIM - 1:FIM + 3]
for n in range(1, 16):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 16 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in librum Judith, in Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…',
        'Passagem': f'Jdt {n}' + (' (com o Proemium)' if n == 1 else '') + ' (Art. ' + str(n) + '; Vulgata de Jerônimo)',
        'Edição': 'Colônia (?), 1551 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'a enarratio ao capítulo (elucidação literal, com o texto bíblico entre colchetes, depois moral e alegórica); inícios pelos marcadores «Declaratio/Expositio Cap. N» do OCR (±1 página; caps. 3, 8 e 14 por conteúdo); OCR ruim',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'dionisio-cartuxo-enarratio-in-judith', 'Dionísio Cartuxo, Enarratio in librum Judith', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
             'Os «Articuli» de Dionísio coincidem com os capítulos da Vulgata. ' + C.NUMERACAO + ' O Proemium (cap. 1) abre com «Haec vocabitur virago» (Judite e as mulheres santas) e discute cânon, autor e época; '
             'discute também (cap. 10–11) se o adorno e as palavras de Judite a Holofernes eram lícitos (menciona Lira) e (cap. 16) a ordem final sobre Nabucodonosor/Cambises.')
    print(f'Jdt {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'jdt-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in Judith (1551, archive.org bub_gb_5Y9z9osxBkQC, l. 28442–30266)', ['dionisio-cartuxo-enarratio-in-judith'],
            'OCR ruim; inícios pelos marcadores «Declaratio/Expositio Cap. N» (±1 página); caps. 3, 8, 14 por conteúdo')
