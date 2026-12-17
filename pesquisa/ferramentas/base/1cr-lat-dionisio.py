"""Dionísio Cartuxo (1402–1471), Enarratio in primum librum Paralipomenon (Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum, Paralipomenon…, 1552), por capítulo de 1 Crônicas.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-lat-dionisio.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_BmY0Bu32zqUC ; pesquisa/cache/1samuel/dionisio_1552_djvu.txt; o `baixar` o acha lá).
A «Enarratio in primum librum Paralipomenon» vai das linhas ~38582 (título) a ~42608 («Finis libri primi Paralipomenon»), em «Articuli» (ART. I–XXIX no cabeçalho) que Dionísio numera
quase como os capítulos, mas o OCR do numeral é ilegível: corte por blocos de 35 linhas, programação dinâmica (4-gramas da NV dobrados f→s + palavras-chave); aproximado (pode errar 1–2 capítulos).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1cr-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_BmY0Bu32zqUC'
OCR = 'https://archive.org/download/bub_gb_BmY0Bu32zqUC/bub_gb_BmY0Bu32zqUC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1552_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(38500, 38700) if re.search(r'IN\s+PRIMVM\s+LIBRVM\s+PAR', L[i]))
a1 = next(i for i in range(a0 + 100, len(L)) if re.search(r'Finis\s+libri\s+primi\s+Paralip', L[i])) + 2
# cabeçalhos de página «IN I. LIB. PARALIP. ENARRATIO. ART. n» (ART. = capítulo): VIII na l. 40174, X na l. 40345, XI na l. 40496 (o DP sozinho fundia 8–10)
LIM = [(a0, 1, 8), (40150, 8, 9), (40340, 10, 10), (40490, 11, 29)]
cadeia, blocos, _ = G.cortar_ocr(C, L, a0 - 2, a1, N=29, tam=35, limites=LIM)
por = G.por_capitulo(blocos, cadeia)
print({c: (a, b) for c, (a, b) in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in primum librum Paralipomenon: nenhum trecho atribuído a 1 Cr {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in primum librum Paralipomenon, Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum, Paralipomenon…' + (' (começo do livro, com o prólogo)' if cap == 1 else ''),
        'Passagem': f'1 Cr {cap}',
        'Edição': 'Colônia/Paris(?), 1552 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário (elucidação literal, depois alegórica e moral) ao capítulo; APROXIMADO (conferir na fonte): o corte por OCR ruim pode errar até 1–2 capítulos',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-i-paralipomenon', 'Dionísio Cartuxo, Enarratio in primum librum Paralipomenon', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. Os «Articuli» de Dionísio não coincidem sempre com os capítulos bíblicos; o corte é pelo conteúdo.')
    print('1 Cr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
