"""Dionísio Cartuxo (1402–1471), Enarratio in tertium librum Regum (= 1 Reis; Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum…, 1552), por capítulo de 1 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-dionisio.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_BmY0Bu32zqUC ; pesquisa/cache/1samuel/dionisio_1552_djvu.txt; o `baixar` o acha lá).
A «Enarratio in primum Malachim, id est Regum tertium librum» vai das linhas ~27080 (título + PROOEMIUM, que entra em 1 Rs 1) a ~34120 (antes de «In secundum Malachim»), em ~30 «Articuli» que NÃO coincidem com os capítulos bíblicos.
Corte: blocos de 70 linhas, programação dinâmica (4-gramas da Nova Vulgata dobrados f→s + palavras-chave); o OCR (tipo do séc. XVI, «s» longo = «f», abreviaturas) é RUIM e o corte é só aproximado (pode errar 1–2 capítulos): conferir na imagem.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1rs-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_BmY0Bu32zqUC'
OCR = 'https://archive.org/download/bub_gb_BmY0Bu32zqUC/bub_gb_BmY0Bu32zqUC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1552_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(26900, 27300) if re.search(r'IN\s+PRIMVM\s+MALACHIM', L[i]))
a1 = next(i for i in range(a0 + 100, len(L)) if re.search(r'IN\s+SECVNDVM\s+MALACHIM', L[i])) - 3
cadeia, blocos, _ = G.cortar_ocr(C, L, a0 - 2, a1, N=22, tam=70)
por = G.por_capitulo(blocos, cadeia)
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in tertium librum Regum: nenhum trecho atribuído a 1 Rs {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in primum Malachim, id est Regum tertium librum, Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum…' + (' (com o Prooemium do livro)' if cap == 1 else ''),
        'Passagem': f'1 Rs {cap}',
        'Edição': 'Colônia/Paris(?), 1552 (digitalização Google Books; folhas a conferir: a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário (elucidação literal, depois alegórica e moral) ao capítulo; APROXIMADO (conferir na fonte): o corte por OCR ruim pode errar até 1–2 capítulos, sobretudo a partir da metade do livro',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-iii-regum', 'Dionísio Cartuxo, Enarratio in tertium librum Regum', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. Os ~30 «Articuli» de Dionísio não coincidem com os capítulos bíblicos: o corte é por 4-gramas da Nova Vulgata (dobrados f→s) e palavras-chave. Cita Jerônimo, Agostinho, Gregório, Beda, Josefo, Nicolau de Lira.')
    print('1 Rs', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
