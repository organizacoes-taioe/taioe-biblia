"""Dionísio Cartuxo (1402–1471), Enarratio in secundum librum Paralipomenon (Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum, Paralipomenon…, 1552), por capítulo de 2 Crônicas.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-lat-dionisio.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_BmY0Bu32zqUC ; pesquisa/cache/1samuel/dionisio_1552_djvu.txt; o `baixar` o acha lá).
A «Enarratio in II librum Paralipomenon» vai das linhas ~42609 (depois de «Finis libri primi Paralipomenon») a ~46402 (antes da «Enarratio in Orationem Manassae», pista no cap. 33), em «Articuli»
(cabeçalho de página «IN II. LIB. PARALIP. ENARRATIO. ART. n») que Dionísio numera quase como os capítulos (o do cabeçalho costuma ser o do capítulo ou o seguinte); o OCR do numeral é ruim:
corte por blocos de 35 linhas, programação dinâmica (4-gramas da NV dobrados f→s + palavras-chave), limitada pelos cabeçalhos «ART. n» (capítulo entre n-3 e n+2; os numerais ilegíveis foram lidos à mão); aproximado (1–2 capítulos de erro possível).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2cr-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_BmY0Bu32zqUC'
OCR = 'https://archive.org/download/bub_gb_BmY0Bu32zqUC/bub_gb_BmY0Bu32zqUC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1552_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = 42609
a1 = 46402
LIM = [(a0, 1, 9)] + [(h, max(1, n - 3), min(36, n + 2)) for h, n in [(43327, 9), (43466, 12), (43601, 13), (43745, 14), (43905, 15), (44201, 18), (44342, 20), (44475, 20), (44629, 21), (44771, 24), (44907, 25), (45065, 26), (45246, 29), (45804, 32), (45974, 34), (46145, 35), (46277, 36)]]
cadeia, blocos, _ = G.cortar_ocr(C, L, a0, a1, N=36, tam=35, limites=LIM)
por = G.por_capitulo(blocos, cadeia)
print({c: (a, b) for c, (a, b) in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in secundum librum Paralipomenon: nenhum trecho atribuído a 2 Cr {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in secundum librum Paralipomenon, Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum, Paralipomenon…',
        'Passagem': f'2 Cr {cap}',
        'Edição': 'Colônia/Paris(?), 1552 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário (elucidação literal, depois alegórica e moral) ao capítulo; APROXIMADO (conferir na fonte): o corte por OCR ruim pode errar até 1–2 capítulos',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-ii-paralipomenon', 'Dionísio Cartuxo, Enarratio in secundum librum Paralipomenon', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. Os «Articuli» de Dionísio não coincidem sempre com os capítulos bíblicos; o corte é pelo conteúdo.')
    print('2 Cr', cap, a, b, b - a)
C.pista(33, GRUPO, 'Dionísio Cartuxo, Enarratio in Orationem Manassae (a oração apócrifa de Manassés, Vg apêndice; fora da NV), logo depois da Enarratio a 2 Cr 36: OCR dionisio_1552_djvu.txt, linhas ~46404–46588 ' + URL)
C.gravar_extras(GRUPO)
C.finalizar()
