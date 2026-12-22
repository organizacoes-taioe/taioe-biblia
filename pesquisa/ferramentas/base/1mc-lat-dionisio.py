"""Dionísio Cartuxo (1402–1471), Enarratio in primum librum Machabaeorum (Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…, 1551), por capítulo de I Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-lat-dionisio.py

Mesmo volume do jdt-lat-dionisio.py: https://archive.org/details/bub_gb_5Y9z9osxBkQC (pesquisa/cache/esdras/dionisio_1551_djvu.txt). A «In primum librum Machabaeorum enarratio»
(Prologus + Art. 1–16) vai da linha 34066 a 36947 (depois vem «In II. lib. Machabaeorum enarratio»). Os «Articuli» são os capítulos. O OCR é ruim (s longo lido como «f»): os inícios
que o OCR deixou legíveis («Explanatio/Declaratio cap. N … Art. N») foram fixados à mão (caps. 4, 5, 6, 7, 9, 12, 14); entre eles os demais capítulos são divididos por pontuação
(cortar_ocr, blocos de 25 linhas; aproximado). Cap. 1 leva o Prologus.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
OCR = 'https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0, FIM = 34066, 36947   # 1-based (grep -n)
assert 'MACHA' in ' '.join(L[A0 - 1:A0 + 3]).upper(), L[A0 - 1:A0 + 3]
assert 'MACHAB' in ' '.join(L[FIM - 1:FIM + 2]).upper(), L[FIM - 1:FIM + 2]
# segmentos: (linha inicial 1-based, cap. mín, cap. máx); o fim de um é o começo do seguinte
SEG = [(A0, 1, 3), (35000, 4, 4), (35237, 5, 5), (35345, 6, 6), (35533, 7, 8), (35755, 9, 11), (36331, 12, 13), (36633, 14, 16)]
por = {}
for k, (a1, lo, hi) in enumerate(SEG):
    b1 = SEG[k + 1][0] if k + 1 < len(SEG) else FIM
    a, b = a1 - 1, b1 - 1
    if lo == hi:
        por[lo] = (a, b)
        continue
    cad, bl, _ = G.cortar_ocr(C, L, a, b, N=16, tam=25, limites=[(a, lo, hi)])
    sub = G.por_capitulo(bl, cad)
    for c, ab in sub.items():
        por[c] = ab
for n in C.CAPS:
    if n not in por:
        C.ausente(n, GRUPO, f'Dionísio Cartuxo, Enarratio in I Machabaeorum: nenhum trecho atribuído ao cap. {n} (o OCR é ruim e o corte é aproximado; ver a Enarratio inteira no cap. vizinho).')
        print(f'1 Mc {n}: sem trecho')
        continue
    a, b = por[n]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'In primum librum Machabaeorum enarratio, in Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…',
        'Passagem': f'1 Mc {n}' + (' (com o Prologus)' if n == 1 else '') + f' (Art. {n}; Vulgata)',
        'Edição': 'Colônia (?), 1551 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': ('a enarratio ao capítulo (elucidação literal, com o texto bíblico entre colchetes, depois moral e alegórica); começo fixado pelo marcador «Explanatio/Declaratio cap. N» do OCR'
                  if n in (4, 5, 6, 7, 9, 12, 14) else
                  'a enarratio ao capítulo; os marcadores deste capítulo não saíram no OCR: corte por pontuação (aproximado, pode errar por alguns blocos de 25 linhas nas fronteiras); OCR ruim'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'dionisio-cartuxo-enarratio-in-i-machabaeorum', 'Dionísio Cartuxo, Enarratio in primum librum Machabaeorum', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
             'Os «Articuli» de Dionísio coincidem com os capítulos da Vulgata. ' + C.NUMERACAO + ' O Prologus abre com «Juda, te laudabunt fratres tui» (Gn 49,8) aplicado a Judas Macabeu e aos irmãos.')
    print(f'1 Mc {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '1mc-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in I Machabaeorum (1551, archive.org bub_gb_5Y9z9osxBkQC, l. 34066–36947)', ['dionisio-cartuxo-enarratio-in-i-machabaeorum'],
            'OCR ruim; caps. 4, 5, 6, 7, 9, 12, 14 com início fixado pelo marcador; os outros por pontuação (aproximado)')
