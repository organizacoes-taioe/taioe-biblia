"""Dionísio Cartuxo (1402–1471), Enarratio in librum Iob (Enarrationes piae ac eruditae in libros Iob, Tobiae, Iudith, Esther…, 1551), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-dionisio.py

OCR do archive.org (https://archive.org/details/bub_gb_5Y9z9osxBkQC; pesquisa/cache/esdras/dionisio_1551_djvu.txt, que o `baixar` acha lá).
A «Enarratio» vai de «DIONYSII CARTHVSIANI ENARRATIONVM LIBRI IOB / PROOEMIVM» (l. 3309; o Prooemium entra no cap. 1) a «LIBRVM TOBIAE» (l. 26405),
em ~70 «Articuli» que NÃO coincidem com os capítulos. Corte por blocos de 40 linhas, programação dinâmica pelo vocabulário da Nova Vulgata (H.cortar_vocab): aproximado.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
_sp2 = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
H = importlib.util.module_from_spec(_sp2); _sp2.loader.exec_module(H)
URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
GRUPO = 'lat-b-dionisio'
p = C.baixar('https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt', 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(3200, 3400) if re.search(r'LIBRI\s+IOB', L[i]))
a1 = next(i for i in range(a0 + 1000, len(L)) if re.search(r'L[1I]BRVM\s+TOBIAE', L[i]))
cadeia, blocos = H.cortar_vocab(C, L, a0 - 2, a1, N=42, tam=40)
por = H.por_capitulo(blocos, cadeia)
print('linhas', a0, a1)
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in Iob: nenhum trecho atribuído a Jó {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {'Autor': 'Dionísio Cartuxo (1402–1471)',
              'Obra': 'Enarratio in librum Iob, Enarrationes piae ac eruditae in libros Iob, Tobiae, Iudith, Esther…' + (' (com o Prooemium do livro)' if cap == 1 else ''),
              'Passagem': f'Jó {cap}', 'Edição': 'Colônia, 1551 (digitalização Google Books; folhas a conferir na imagem)', 'Fonte': URL,
              'Cobre': 'o comentário (elucidação literal, depois alegórica e moral) ao capítulo; APROXIMADO (conferir na fonte): o corte por OCR ruim pode errar até 1–2 capítulos',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-iob', 'Dionísio Cartuxo, Enarratio in librum Iob', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. Os ~70 «Articuli» de Dionísio não coincidem com os capítulos bíblicos: corte pelo vocabulário próprio de cada capítulo da Nova Vulgata (f→s dobrado). ' + C.NUMERACAO)
    print('Jó', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'jo-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in Iob (1551, archive.org bub_gb_5Y9z9osxBkQC, l. %d–%d)' % (a0, a1), ['dionisio-cartuxo-enarratio-in-iob'], 'OCR ruim; corte por vocabulário da NV + DP (aproximado, ±1–2 caps.): cap. 1 inclui o Prooemium e os artigos introdutórios (2040 linhas); cap. 42 inclui o fecho do livro (1938); cap. 25 só 40 linhas; Articuli não coincidem com os caps.')
