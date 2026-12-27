"""Glossa ordinária com a Postilla de Nicolau de Lira sobre o Eclesiastes (Biblia sacra cum glossis, 1603, t. 3), por capítulo;
e a pista de Caetano (OCR ilegível).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-lat-glosa.py

OCR do archive.org `bibliorumsacroru03strauoft` (cache jo/glossa_1603_03_djvu.txt); o Eclesiastes vem depois dos Provérbios, com o
prólogo de Jerônimo na linha ~257690, e acaba antes do prefácio ao Cântico. Começos de capítulo achados à mão (cabeçalhos CAP. e lemas).
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
ID = 'bibliorumsacroru03strauoft'
p = C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', 'glossa_1603_03_djvu.txt', minimo=1000000)
L = C.ler(p).split('\n')
INI = {1: 257688, 2: 258440, 3: 259470, 4: 260495, 5: 261270, 6: 261812, 7: 262346, 8: 263505, 9: 264464, 10: 265240, 11: 266103, 12: 266612}
FIM = next(i for i in range(267000, 267500) if 'IN    LIBRVM' in L[i] or ('LIBRVM' in L[i] and 'CANTICVM' in L[i]))
NOME = 'glossa-ordinaria-lira-ecclesiasten'
cs = sorted(INI)
for k, cap in enumerate(cs):
    a, b = INI[cap], INI[cs[k + 1]] if k + 1 < len(cs) else FIM
    corpo = '\n'.join(l.rstrip() for l in L[a:b] if l.strip())
    campos = {'Autor': 'Glossa ordinária (Walafrido Estrabão e outros) com a Postilla de Nicolau de Lira (1270–1349)',
              'Obra': 'Glossa ordinaria in Ecclesiasten, com a Postilla de Lira' + (' (com o prólogo de São Jerônimo)' if cap == 1 else ''),
              'Passagem': f'Ecl {cap}', 'Edição': 'Biblia sacra cum glossa ordinaria et postilla Nicolai Lyrani, 1603, t. 3',
              'Fonte': f'https://archive.org/details/{ID}', 'Cobre': 'o capítulo inteiro (glosas e Postilla misturadas); corte APROXIMADO',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, NOME, 'Glossa ordinária e Postilla de Lira sobre o Eclesiastes', campos, corpo,
             'OCR RUIM (impressão do séc. XVI: «s» longo lido como «f», abreviaturas, colunas misturadas): conferir na imagem antes de citar; '
             'o corte pode errar por uma página. Numeração da Vulgata (7,1 = nosso 6,12). ' + C.NUMERACAO)
    ls = [l for l in corpo.split('\n') if len(l) > 20]
    print(cap, b - a, '|', ' '.join(ls[:2])[:90], '...', ' '.join(ls[-2:])[-90:])
for cap in C.CAPS:
    C.pista(cap, 'lat-caetano', f'Caetano, In Ecclesiasten commentarii (Opera, 1639): comenta Ecl {cap}; o OCR do cache é ilegível neste trecho e não foi cortado '
            '(cache proverbios/caetano_opera_1639_djvu.txt, l. ~126100–133450; ler nas imagens de https://archive.org/details/bub_gb_LVKd0w3rcfsC, «In Ecclesiast. Cap.» no alto da página).')
C.gravar_extras('lat-caetano')
C.finalizar()
H.registrar(C, 'ec-lat-glosa.py', f'Glossa ordinária e Lira, Eclesiastes (archive.org {ID})', [NOME], 'OCR ruim; corte aproximado; Caetano só como pista (OCR ilegível)')
