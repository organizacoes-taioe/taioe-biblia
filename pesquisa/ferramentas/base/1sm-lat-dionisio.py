"""Dionísio Cartuxo (1402–1471), Enarratio in primum librum Regum (= I Samuel; Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum…, 1552), por capítulo de I Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-dionisio.py

Usa o OCR do Google Books/archive.org já baixado para Rute (https://archive.org/details/bub_gb_BmY0Bu32zqUC ; .../download/bub_gb_BmY0Bu32zqUC/bub_gb_BmY0Bu32zqUC_djvu.txt; cópia em pesquisa/cache/1samuel/dionisio_1552_djvu.txt).
A «Enarratio in primum librum Samuelis, quem nos primum Regum vocamus» vai das linhas ~12430 (título + PROOEMIUM, que entra em 1 Sm 1) a ~20317 («Finis»), em 50 «Articuli» que NÃO coincidem com os capítulos bíblicos e cujos títulos o OCR perde.
Corte: blocos de 70 linhas, programação dinâmica (4-gramas da Nova Vulgata dobrados f→s + palavras-chave); o OCR (tipo do séc. XVI, «s» longo = «f», abreviaturas) é RUIM e o corte é só aproximado (pode errar 1–2 capítulos, mais no fim do livro): conferir na imagem.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_BmY0Bu32zqUC'
OCR = 'https://archive.org/download/bub_gb_BmY0Bu32zqUC/bub_gb_BmY0Bu32zqUC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1552_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(12000, 13000) if re.search(r'LIBRVM\s+PR[lI]MVM\s+SAMV', L[i]))
a1 = next(i for i in range(a0, len(L)) if re.search(r'Primum\s+Librum\s+Re[cg]um,\s*Finis', L[i])) + 1
cadeia, blocos, _ = G.cortar_ocr(C, L, a0 - 2, a1, N=31, tam=70)
por = G.por_capitulo(blocos, cadeia)
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in primum librum Regum: nenhum trecho atribuído a 1 Sm {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in primum librum Regum («In primum librum Samuelis, quem nos primum Regum vocamus»), Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum…' + (' (com o Prooemium do livro)' if cap == 1 else ''),
        'Passagem': f'1 Sm {cap}',
        'Edição': 'Colônia/Paris(?), 1552 (digitalização Google Books; folhas ~148–245: a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário (elucidação literal, depois alegórica e moral) ao capítulo; APROXIMADO (conferir na fonte): o corte por OCR ruim pode errar até 1–2 capítulos, sobretudo a partir de 1 Sm 20',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-i-regum', 'Dionísio Cartuxo, Enarratio in primum librum Regum', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. Os 50 «Articuli» de Dionísio não coincidem com os capítulos bíblicos: o corte é por 4-gramas da Nova Vulgata (dobrados f→s) e palavras-chave. Cita Jerônimo, Agostinho, Gregório, Beda, Josefo, Nicolau de Lira.')
    print('1 Sm', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
