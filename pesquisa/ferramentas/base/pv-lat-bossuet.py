"""Bossuet (1627–1704), *Libri Salomonis ... cum notis Jacobi Benigni Bossuet* (Paris, 1693; ed. de 1732): Prefácio e notas a Provérbios, por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-bossuet.py

OCR do archive.org (https://archive.org/details/bub_gb_nboTmYFdmqkC; cache bossuet_1732_djvu.txt). O trecho vai do «Praefatio in Proverbia Salomonis» (l. ~157)
até o título «ECCLESIASTES» (l. ~10614): texto da Vulgata com notas curtas (e as variantes de São Jerônimo e do hebraico). OCR com «ſ» lido como «f»
(«fententiae»). Início de cada capítulo pelo lema da Nova Vulgata (com f=s dobrado; 2 trigramas), aproximado. O Prefácio entra no cap. 1.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/bub_gb_nboTmYFdmqkC'
GRUPO = 'lat-bossuet'
p = C.baixar('https://archive.org/download/bub_gb_nboTmYFdmqkC/bub_gb_nboTmYFdmqkC_djvu.txt', 'bossuet_1732_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(100, 300) if 'IN  PROVERBIA' in L[i]) - 4
A1 = next(i for i in range(9000, len(L)) if L[i].strip() == 'ECCLESIASTES.')
ini = H.inicios_comb(C, L, A0 + 40, A1, minimo=2, padrao=r'^\W{0,6}CAPUT\s+([IVXLivxlNnf]{1,8})\b', fold=True)
cor = H.cortes(ini, A0, A1)
print('linhas', A0, A1, sorted(cor))
for cap in C.CAPS:
    if cap not in cor:
        C.ausente(cap, GRUPO, f'Bossuet, Libri Salomonis (notas): nenhum trecho atribuído a Pr {cap}.')
        continue
    a, b = cor[cap]
    campos = {'Autor': 'Jacques-Bénigne Bossuet (1627–1704)', 'Obra': 'Libri Salomonis ... cum notis (Proverbia)' + (', com a Praefatio in Proverbia Salomonis' if cap == 1 else ''),
              'Passagem': f'Pr {cap}: texto da Vulgata e notas', 'Edição': 'Paris, 1693 (reimpressão de 1732; digitalização Google Books)', 'Fonte': URL,
              'Cobre': 'o capítulo inteiro, com as notas breves de Bossuet; corte aproximado pelo lema da Nova Vulgata',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'bossuet-libri-salomonis-proverbia', 'Bossuet, Libri Salomonis (Proverbia), notas', campos, H.texto(L, a, b),
             'OCR do Google Books com «ſ» lido como «f» («fententiae»): conferir antes de citar. Texto da Vulgata alternado com as notas de Bossuet (a maior parte do trecho é o próprio versículo). ' + C.NUMERACAO)
    print('Pr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-bossuet.py', 'Bossuet, Libri Salomonis, notas a Provérbios (archive.org bub_gb_nboTmYFdmqkC)', ['bossuet-libri-salomonis-proverbia'], 'OCR com s longo; corte por lema (aproximado)')
