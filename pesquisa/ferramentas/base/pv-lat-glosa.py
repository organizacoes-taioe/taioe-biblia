"""Glossa ordinária de Provérbios, com a Postilla de Nicolau de Lira (Biblia sacra cum glossis, Veneza/Antuérpia 1603, t. 3), por capítulo de Pr.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-glosa.py

OCR do archive.org `bibliorumsacroru03strauoft` (cache jo/glossa_1603_03_djvu.txt, o mesmo de Jó e dos Salmos: Jó, Salmos e Provérbios vêm
juntos no t. 3; Provérbios ocupa as l. ~234350–257690, depois vem o Eclesiastes). OCR ruim (tipo do séc. XVI: «s» longo lido como «f», colunas misturadas).
Início de cada capítulo pelo lema da Nova Vulgata (f=s dobrado, 2 trigramas) ou pelo cabeçalho «CAP. N» do OCR (o que vier antes); o cap. 31
e o 19 fixados à mão (l. 248305 «CAP. XIX»; l. 256330, «Verba Lamuelis regis»). A Glossa PL 113 (Corpus Corporum fora do ar) não foi usada. Prólogo de Jerônimo aos livros de Salomão no cap. 1.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/bibliorumsacroru03strauoft'
GRUPO = 'lat-glosa'
p = C.baixar('https://archive.org/download/bibliorumsacroru03strauoft/bibliorumsacroru03strauoft_djvu.txt', 'glossa_1603_03_djvu.txt', minimo=1000000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(234300, 234400) if 'Chroma' in L[i]) - 1
A1 = next(i for i in range(257000, 258500) if re.search(r'Incipit\s+prolo', L[i]))
ini = H.inicios_comb(C, L, 234700, 256400, minimo=2, padrao=r'^\s*CAP[VT]*\.?\s+([IVXL]{1,7})\b', fold=True)
FIX = {19: next(i for i in range(248200, 248400) if re.match(r'^\s*CAP\.\s+XIX', L[i])), 31: next(i for i in range(256200, 256500) if 'Lamuelis' in L[i] and 'ERBA' in L[i].upper())}
for c, i in FIX.items():
    ini.setdefault(c, i)
ini = {c: i for c, i in ini.items() if c <= 31}
cor = H.cortes(ini, A0, A1)
print('linhas', A0, A1, sorted(cor), FIX)
for cap in C.CAPS:
    if cap not in cor:
        C.ausente(cap, GRUPO, f'Glossa ordinária de Provérbios: nenhum trecho atribuído a Pr {cap}.')
        continue
    a, b = cor[cap]
    campos = {'Autor': 'Glossa ordinária (Walafrido Estrabão e outros) com a Postilla de Nicolau de Lira (1270–1349)', 'Obra': 'Glossa ordinaria in Proverbia Salomonis, com a Postilla de Lira' + (' (com o prólogo de São Jerônimo aos livros de Salomão)' if cap == 1 else ''),
              'Passagem': f'Pr {cap}', 'Edição': 'Biblia sacra cum glossa ordinaria et postilla Nicolai Lyrani (Veneza/Antuérpia), 1603, t. 3 (digitalização do archive.org)',
              'Fonte': URL, 'Cobre': 'o capítulo inteiro (glosas marginais e interlineares misturadas com a Postilla de Lira); corte APROXIMADO pelo lema da NV e pelo cabeçalho CAP.',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'glossa-ordinaria-lira-proverbios', 'Glossa ordinária e Postilla de Lira sobre Provérbios', campos, H.texto(L, a, b),
             'OCR RUIM (impressão do séc. XVI: «s» longo lido como «f», abreviaturas, colunas misturadas): conferir na imagem antes de citar; o corte pode errar capítulos. ' + C.NUMERACAO)
    print('Pr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-glosa.py', 'Glossa ordinária e Lira, Provérbios (1603, archive.org bibliorumsacroru03strauoft, t. 3, l. %d–%d)' % (A0, A1), ['glossa-ordinaria-lira-proverbios'], 'OCR ruim; corte por lema/cabeçalho (aproximado); caps. 19 e 31 fixados à mão')
