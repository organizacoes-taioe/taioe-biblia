"""Comentários latinos do Eclesiastes em volumes OCR do archive.org: Lápide à parte (ec-lat-lapide.py); aqui São Boaventura
(Quaracchi VI), Hugo de São Caro (1754, t. III) e Dionísio Cartuxo (1555). Cortes por linha, conferidos à mão na leitura do OCR.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-lat-vol.py [--ver]
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)


def obra(nome, ident, arq, inicios, fim, autor, titulo, edicao, nota, cobre='o capítulo inteiro', probl=''):
    p = C.baixar(f'https://archive.org/download/{ident}/{ident}_djvu.txt', arq, minimo=100000)
    L = C.ler(p).split('\n')
    if nome.split('-')[0] in ('boaventura', 'dionisio'):  # números de linha contados a partir de 1
        inicios, fim = {c: i - 1 for c, i in inicios.items()}, fim - 1
    cs = sorted(inicios)
    for k, cap in enumerate(cs):
        a, b = inicios[cap], inicios[cs[k + 1]] if k + 1 < len(cs) else fim
        assert a < b, (nome, cap, a, b)
        corpo = '\n'.join(l.rstrip() for l in L[a:b] if l.strip() and 'Digitized' not in l)
        campos = {'Autor': autor, 'Obra': titulo, 'Passagem': f'Ecl {cap}', 'Edição': edicao,
                  'Fonte': f'https://archive.org/details/{ident}', 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}
        C.gravar(cap, nome, f'{autor.split(" (")[0]}, {titulo}', campos, corpo, nota + ' ' + C.NUMERACAO)
        if '--ver' in sys.argv:
            ls = [l for l in corpo.split('\n') if len(l) > 15]
            print(f'  {cap} [{a}] {len(corpo)} | {" ".join(ls[:2])[:120]}\n      ... {" ".join(ls[-2:])[-120:]}')
    H.registrar(C, 'ec-lat-vol.py ' + nome, f'{titulo} (archive.org {ident})', [nome], probl)
    print(nome, cs)


obra('boaventura-commentarius-in-ecclesiasten', 'doctorisseraphic06bona', 'bonaventura_t6_djvu.txt',
     {1: 3930, 2: 6483, 3: 7618, 4: 9045, 5: 9852, 6: 10970, 7: 11684, 8: 13111, 9: 14151, 10: 15346, 11: 16560, 12: 17196}, 18884,
     'São Boaventura (c. 1217–1274)', 'Commentarius in Ecclesiasten', 'Opera omnia, t. VI, Quaracchi, 1893',
     'OCR do archive.org: texto, questões e notas dos editores em colunas; conferir na imagem. Boaventura comenta a Vulgata '
     '(o nosso 6,12 abre o cap. VII dele e ficou no cap. 6). O cap. 1 traz o proêmio. Os caps. 5, 6, 9 e 10 perderam o título no OCR: '
     'o começo foi posto no primeiro parágrafo que trata do v. 1.', probl='OCR; caps. 5, 6, 9, 10 cortados pelo parágrafo do v. 1')

obra('hugo-sao-caro-postilla-in-ecclesiasten', 'bub_gb_7_vY32B4lvYC', 'hugo_t3_1754_djvu.txt',
     {1: 29212, 2: 31125, 3: 32820, 4: 34330, 5: 35262, 6: 36258, 7: 36846, 8: 38636, 9: 39515, 10: 40665, 11: 42083, 12: 42855}, 43940,
     'Hugo de São Caro, O.P. (c. 1200–1263)', 'Postilla in Ecclesiasten', 'Opera omnia in universum Vetus et Novum Testamentum, t. III, Veneza, Pezzana, 1754',
     'OCR do Google Books com «ſ» lido como «f» e colunas (texto, glosa, postila) misturadas: conferir antes de citar. O corte pode errar '
     'por uma coluna nas passagens de capítulo. O cap. 1 traz os prólogos; o nosso 6,12 (7,1 da Vulgata) ficou no cap. 6.',
     probl='OCR médio; limites aproximados (até uma coluna)')

obra('dionisio-enarratio-in-ecclesiasten', 'ARes21116', 'dionisio_1555_sap_djvu.txt',
     {1: 18255, 2: 19018, 3: 19230, 4: 19694, 5: 20088, 6: 20492, 7: 20670, 8: 21788, 9: 22332, 10: 22836, 11: 23193, 12: 23489}, 23872,
     'Dionísio Cartuxo (1402–1471)', 'Enarratio in Ecclesiasten', 'Enarrationes piae ac eruditae in quinque libros Sapientiales, Colônia, 1555',
     'OCR RUIM (impressão do séc. XVI), com páginas quase perdidas: ler nas imagens antes de citar. Os começos dos caps. 2 e 3 são APROXIMADOS '
     '(sem cabeçalho legível); no cap. 7 o começo traz o nosso 6,12 (7,1 da Vulgata).', probl='OCR ruim; caps. 2 e 3 aproximados')
C.finalizar()
