"""Dionísio Cartuxo (1402–1471), Enarratio in librum Hester (Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…, 1551), por capítulo de Ester.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-dionisio.py

Mesmo volume do jdt-lat-dionisio.py: https://archive.org/details/bub_gb_5Y9z9osxBkQC (pesquisa/cache/esdras/dionisio_1551_djvu.txt). A «Enarratio in librum Hester» (Prooemium + Art. 1–16;
os «Articuli» são os capítulos da Vulgata de Jerônimo) vai da linha 30266 a 31796 («Enarratio in Esdrae librum primum»). Inícios fixados à mão pelas linhas «Expositio/Elucidatio/
Explanatio/Declaratio Cap. N» do OCR (de 1 em 1, como no grep -n); o do cap. 6 pela linha «Declaratio cap. 6 Noctem illam rex duxit insomnem» (l. 30956).
Vg 1–10 vão para os capítulos nossos de mesmo número; Vg 11–16 (acréscimos) para os capítulos de `VG_DEST` (est-lat-comum.py), em arquivos «-vgNN».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
OCR = 'https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
INI = {1: 30266, 2: 30531, 3: 30693, 4: 30775, 5: 30847, 6: 30956, 7: 31026, 8: 31099, 9: 31163, 10: 31231, 11: 31303, 12: 31346, 13: 31383, 14: 31468, 15: 31622, 16: 31703}
FIM = 31796
assert 'HESTER' in ' '.join(L[INI[1] - 1:INI[1] + 2]).upper(), L[INI[1] - 1:INI[1] + 2]
assert 'ESDRAE' in ' '.join(L[FIM:FIM + 2]).upper(), L[FIM:FIM + 2]
for n in range(1, 16):
    assert INI[n] < INI[n + 1]
EDIC = 'Colônia (?), 1551 (digitalização Google Books; folhas a conferir na imagem)'
OBRA = 'Enarratio in librum Hester, in Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…'
NOTA = ('OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
        'Os «Articuli» de Dionísio coincidem com os capítulos da Vulgata (16). ' + C.NUMERACAO)
for n in range(1, 17):
    a = INI[n] - 1
    b = (INI[n + 1] if n < 16 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    if n <= 10:
        campos = {
            'Autor': 'Dionísio Cartuxo (1402–1471)', 'Obra': OBRA,
            'Passagem': f'Est {n}' + (' (com o Prooemium)' if n == 1 else '') + (' (Vg 10 inteiro: 10,1-3 hebraico e 10,4-13, o acréscimo F)' if n == 10 else '') + f' (Art. {n}; Vulgata de Jerônimo)',
            'Edição': EDIC, 'Fonte': URL,
            'Cobre': 'a enarratio ao capítulo (elucidação literal, com o texto bíblico entre colchetes, depois moral e alegórica); inícios pelos marcadores «Expositio/Elucidatio Cap. N» do OCR (±1 página); OCR ruim',
            'Oriental': 'não', 'Língua': 'la',
        }
        C.gravar(n, 'dionisio-cartuxo-enarratio-in-hester', 'Dionísio Cartuxo, Enarratio in librum Hester', campos, corpo,
                 NOTA + (' O Prooemium (cap. 1) abre com a imagem do sol e das mulheres santas (Ester) e discute o cânon, o autor e a época.' if n == 1 else ''))
    else:
        G.gravar_vg(C, n, corpo, 'dionisio-cartuxo-enarratio-in-hester', 'Dionísio Cartuxo, Enarratio in librum Hester', 'Dionísio Cartuxo (1402–1471)',
                    OBRA, EDIC, URL, NOTA, cobre=f'a enarratio ao Art. {n} (= cap. {n} da Vulgata), inteira; OCR ruim')
    print(f'Art. {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'est-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in Hester (1551, archive.org bub_gb_5Y9z9osxBkQC, l. 30266–31796)',
            ['dionisio-cartuxo-enarratio-in-hester'] + [f'dionisio-cartuxo-enarratio-in-hester-vg{n}' for n in range(11, 17)],
            'OCR ruim; inícios pelos marcadores «Expositio/Elucidatio Cap. N» (±1 página); cap. 6 pela linha «Declaratio cap. 6»; Vg 11–16 em arquivos -vgNN')
