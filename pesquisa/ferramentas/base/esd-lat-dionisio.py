"""Dionísio Cartuxo (1402–1471), Enarratio in Esdrae librum primum (Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…, 1551), por capítulo de Esdras.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-dionisio.py

O OCR de 1552 já em cache (Josué a Paralipômenos) NÃO tem Esdras; este é outro volume: https://archive.org/details/bub_gb_5Y9z9osxBkQC (Google Books; pesquisa/cache/esdras/dionisio_1551_djvu.txt, ~39 mil linhas).
A «Enarratio in Esdrae librum primum» vai das linhas ~31795 (título e Proemium) a ~32805 (antes de «In Nehemiam, qui est Esdrae secundus»). Dionísio organiza em «Articuli» que são os capítulos
(«Expositio cap. N / Articulus N»), mas o OCR dos numerais é ruim; corte por blocos de 20 linhas, programação dinâmica (4-gramas da NV dobrados f→s + palavras-chave), limitada pelos cabeçalhos de página
«IN I. LIB. ESDRAE ENARRAT. ART. n» (lidos à mão: o capítulo da página entre n-1 e n+1; no 5 e no 9 o «Articulus» se perdeu no OCR: ponto de partida achado à mão (Art. 5 por volta da l. 32331)). APROXIMADO (1 capítulo de erro possível nas fronteiras).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
OCR = 'https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(31700, 31900) if re.search(r'ESDRAE\s+L\w*BRVM\s+PR', L[i]))
a0 -= 2
a1 = next(i for i in range(32700, 32900) if re.search(r'NEHEMIAM', L[i])) - 1
print('trecho', a0, a1)
LIM = [(a0, 1, 1), (31989, 2, 3), (32135, 3, 4), (32280, 4, 5), (32330, 5, 5), (32390, 5, 6), (32424, 6, 7), (32563, 7, 9), (32707, 9, 10)]
cadeia, blocos, _ = G.cortar_ocr(C, L, a0, a1, N=10, tam=20, limites=LIM)
por = G.por_capitulo(blocos, cadeia)
print({c: (a, b) for c, (a, b) in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in Esdrae librum primum: nenhum trecho atribuído a Esd {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in Esdrae librum primum, in Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…',
        'Passagem': f'Esd {cap}' + (' (com o Proemium)' if cap == 1 else ''),
        'Edição': 'Colônia (?), 1551 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário (elucidação literal, com o texto bíblico entre colchetes; depois moral) ao capítulo; APROXIMADO (conferir na fonte): o corte por OCR ruim pode errar 1 capítulo nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-esdram', 'Dionísio Cartuxo, Enarratio in Esdrae librum primum', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
             'Os «Articuli» de Dionísio coincidem com os capítulos bíblicos (Art. n = cap. n); o corte é pelo conteúdo, dentro dos cabeçalhos de página.')
    print('Esd', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
curtos = [c for c in C.CAPS if c in por and por[c][1] - por[c][0] < 60]
G.registrar(C, 'esd-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in Esdrae librum primum (1551, archive.org bub_gb_5Y9z9osxBkQC, l. ~31795–32805)', ['dionisio-cartuxo-enarratio-in-esdram'],
            'OCR ruim; corte aproximado (1 cap. de erro possível); curtos (<60 linhas): ' + (', '.join(map(str, curtos)) or 'nenhum'))
