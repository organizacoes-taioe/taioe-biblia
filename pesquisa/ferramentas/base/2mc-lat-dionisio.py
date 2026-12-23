"""Dionísio Cartuxo (1402–1471), Enarratio in secundum librum Machabaeorum (Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…, 1551), por capítulo de II Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-dionisio.py

Mesmo volume do jdt-lat-dionisio.py e do 1mc-lat-dionisio.py: https://archive.org/details/bub_gb_5Y9z9osxBkQC (pesquisa/cache/esdras/dionisio_1551_djvu.txt). A «In II. lib. Machabaeorum enarratio»
(Prooemium + Art. 1–15) vai da linha 36948 ao fim do arquivo (39126). Os «Articuli» são os capítulos. O OCR é ruim (s longo lido como «f»). Inícios fixados à mão pelos marcadores
«Elucidatio/Expositio/Explanatio/Declaratio cap. N … Articulus N» que o OCR deixou legíveis (caps. 1–13); os caps. 14 e 15 ficaram sem marcador
legível e foram fixados pelo cabeçalho de página («Art. XIIII», «Art. XV») e pelo conteúdo (aproximado). Cap. 1 leva o Prooemium.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
OCR = 'https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
FIM = len(L)
INI = {1: 36948, 2: 37287, 3: 37541, 4: 37647, 5: 37845, 6: 37978, 7: 38139, 8: 38403, 9: 38510, 10: 38606, 11: 38695, 12: 38786, 13: 38913, 14: 38971, 15: 39046}
APROX = {14: 'sem marcador legível: início pelo cabeçalho de página «Art. XIIII»', 15: 'sem marcador legível: início aproximado (depois do trecho de Razi, 14,37-46; cabeçalho «Art. XV» na l. 39055)',
         13: 'início pelo «Articulus decimus tertius» (l. 38915)', 1: ''}
assert 'MACHAB' in L[INI[1] - 1].upper(), L[INI[1] - 1]
for n in range(1, 15):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 15 else FIM) - 1 if n < 15 else FIM
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'In secundum librum Machabaeorum enarratio, in Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…',
        'Passagem': f'2 Mc {n}' + (' (com o Prooemium)' if n == 1 else '') + f' (Art. {n}; Vulgata)',
        'Edição': 'Colônia (?), 1551 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': ('a enarratio ao capítulo (elucidação literal, com o texto bíblico entre colchetes, depois moral e alegórica); começo fixado pelo marcador «Elucidatio/Expositio/Declaratio cap. N» do OCR'
                  if n not in (14, 15) else
                  'a enarratio ao capítulo; ' + APROX[n] + ' (aproximado, pode errar por algumas dezenas de linhas na fronteira); OCR ruim'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'dionisio-cartuxo-enarratio-in-ii-machabaeorum', 'Dionísio Cartuxo, Enarratio in secundum librum Machabaeorum', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
             'Os «Articuli» de Dionísio coincidem com os capítulos da Vulgata. ' + C.NUMERACAO + ' O Prooemium diz que II Mc é uma recapitulação (epístola de Judas e do senado aos judeus do Egito; resumo dos cinco livros de Jasão de Cirene).')
    print(f'2 Mc {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '2mc-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in II Machabaeorum (1551, archive.org bub_gb_5Y9z9osxBkQC, l. 36948–39126)', ['dionisio-cartuxo-enarratio-in-ii-machabaeorum'],
            'OCR ruim; caps. 1–13 com início fixado por marcador (Articulus/Expositio/Declaratio cap. N); caps. 14 e 15 sem marcador legível (aproximado); fim do volume no cap. 15')
