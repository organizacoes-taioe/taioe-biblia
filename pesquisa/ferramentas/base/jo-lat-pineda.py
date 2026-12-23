"""Juan de Pineda, S.J. (1558–1637), Commentariorum in Iob libri tredecim (Madri 1597–1601; ed. de 1619), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-pineda.py

Dois tomos no archive.org (OCR Google Books, cache jo/pineda_*.txt): Tomus prior (6 livros, Jó 1–17; bub_gb_0gRiGtnuTOAC; l. 18799–111033 (o CAPVT PRIMVM; os prefácios e as tábuas antes dele ficam de fora)) e
Tomus posterior (7 livros, Jó 18–42; bub_gb_aoKGUDp52ocC; l. 10–152380). Comentário imenso, cada capítulo em «Commentarium» com
colóquios e «certamina»; os «livros» NÃO coincidem com os capítulos. Corte por vocabulário da NV + programação dinâmica (blocos de 150 linhas): aproximado.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
GRUPO = 'lat-b-pineda'
partes = [('bub_gb_0gRiGtnuTOAC', 'pineda_0gRi.txt', 18795, 111033, 1, 17, 'Tomus prior'),
          ('bub_gb_aoKGUDp52ocC', 'pineda_bub_gb_aoKGUDp52ocC.txt', 10, 152380, 18, 42, 'Tomus posterior')]
res = {}
for ident, nome, a0, a1, lo, hi, tit in partes:
    p = C.baixar(f'https://archive.org/download/{ident}/{ident}_djvu.txt', nome, minimo=1000000)
    L = C.ler(p).split('\n')
    cadeia, blocos = H.cortar_vocab(C, L, a0, a1, N=hi, tam=150, lo=lo)
    por = H.por_capitulo(blocos, cadeia)
    for cap, (a, b) in por.items():
        res[cap] = (ident, L, a, b, tit)
for cap in C.CAPS:
    if cap not in res:
        C.ausente(cap, GRUPO, f'Pineda, Commentarii in Iob: nenhum trecho atribuído a Jó {cap} (OCR ruim; conferir).')
        continue
    ident, L, a, b, tit = res[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {'Autor': 'Juan de Pineda, S.J. (1558–1637)', 'Obra': f'Commentariorum in Iob libri tredecim ({tit})',
              'Passagem': f'Jó {cap}', 'Edição': 'Lyon/Madri, ed. de 1619 (digitalização Google Books; folhas a conferir na imagem)',
              'Fonte': f'https://archive.org/details/{ident}',
              'Cobre': 'o comentário (colóquios e «certamina») ao capítulo; APROXIMADO (conferir na fonte): OCR de duas colunas, corte por vocabulário da NV, ±1–2 capítulos',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'pineda-commentarii-in-iob', 'Juan de Pineda, Commentariorum in Iob', campos, corpo,
             'OCR muito ruim (duas colunas, s longo lido como f, abreviaturas); conferir na imagem antes de citar. Os 13 «livros» de Pineda não coincidem com os capítulos; o corte é por vocabulário próprio de cada capítulo da NV. O comentário é imenso (milhares de linhas por capítulo); o prefácio geral ao Tomus prior (l. 340–18799) não foi cortado. ' + C.NUMERACAO)
    print('Jó', cap, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'jo-lat-pineda.py', 'Pineda, Commentarii in Iob (1619, archive.org bub_gb_0gRiGtnuTOAC e bub_gb_aoKGUDp52ocC)', ['pineda-commentarii-in-iob'], 'OCR muito ruim, corte por vocabulário/DP (aproximado)')
