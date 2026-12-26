"""Hugo de São Caro (Hugues de Saint-Cher, c. 1200–1263), *Postilla in Proverbia* (Hugonis cardinalis Opera omnia, t. III, Veneza, Pezzana, 1754), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-hugo.py

OCR do archive.org (https://archive.org/details/bub_gb_7_vY32B4lvYC; cache hugo_t3_1754_djvu.txt): o t. III traz Provérbios, Eclesiastes, Cantares, Sabedoria e Eclesiástico.
Provérbios vai do começo do volume (prólogos, l. ~40) a «Postilla super librum Ecclesiasten» (l. ~29400). Postilla versículo a versículo, com os sentidos literal, alegórico e
moral. OCR médio («ſ» lido como «f», colunas misturadas). Início de cada capítulo pelo lema da NV (f=s, 2 trigramas) ou pelo cabeçalho «Caput N» da página (o que vier antes); aproximado.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/bub_gb_7_vY32B4lvYC'
GRUPO = 'lat-hugo'
p = C.baixar('https://archive.org/download/bub_gb_7_vY32B4lvYC/bub_gb_7_vY32B4lvYC_djvu.txt', 'hugo_t3_1754_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = 38
A1 = next(i for i in range(29300, 29500) if re.search(r'HUGONIS', L[i])) - 8  # «Postilla super librum Ecclesiasten» (OCR estropiado)
ini = H.inicios_comb(C, L, 800, A1, minimo=2, padrao=r'^\s*Caput\s+([IVXLC/ ]{1,9})', fold=True)
ini = {c: i for c, i in ini.items() if c <= 31}
cor = H.cortes(ini, A0, A1)
print('linhas', A0, A1, sorted(cor))
for cap in C.CAPS:
    if cap not in cor:
        C.ausente(cap, GRUPO, f'Hugo de São Caro, Postilla in Proverbia: nenhum trecho atribuído a Pr {cap}.')
        continue
    a, b = cor[cap]
    campos = {'Autor': 'Hugo de São Caro, O.P. (c. 1200–1263)', 'Obra': 'Postilla in Proverbia Salomonis' + (' (com os prólogos)' if cap == 1 else ''),
              'Passagem': f'Pr {cap}, glosa versículo a versículo (sentidos literal, alegórico, moral)', 'Edição': 'Hugonis de Sancto Charo Opera omnia in universum Vetus et Novum Testamentum, t. III, Veneza, Pezzana, 1754 (digitalização Google Books)', 'Fonte': URL,
              'Cobre': 'o capítulo inteiro; corte APROXIMADO pelo lema da NV e pelo cabeçalho «Caput N»', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'hugo-postilla-in-proverbia', 'Hugo de São Caro, Postilla in Proverbia Salomonis', campos, H.texto(L, a, b),
             'OCR do Google Books com «ſ» lido como «f» e colunas misturadas: conferir antes de citar. ' + C.NUMERACAO)
    print('Pr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-hugo.py', 'Hugo de São Caro, Postilla in Proverbia (Veneza 1754, archive.org bub_gb_7_vY32B4lvYC, l. %d–%d)' % (A0, A1), ['hugo-postilla-in-proverbia'], 'OCR médio; corte por lema/cabeçalho (aproximado)')
