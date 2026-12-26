"""Salônio de Genebra (séc. V), *Expositio mystica in Parabolas Salomonis* (diálogo com Verano; PL 53, 967–994), por capítulo de Provérbios.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-salonio.py

OCR do archive.org (Patrologiae cursus, 1847, vol. 53: https://archive.org/details/bim_early-english-books-1641-1700_1847_53; cache pl53_1847_djvu.txt),
l. ~75997–78076 (depois vem a Expositio in Ecclesiasten). O Corpus Corporum estava fora do ar. Obra curta, em perguntas e respostas, que só toca versículos escolhidos:
cada capítulo vai do primeiro versículo reconhecido (lema da NV, f=s, 2 trigramas, janela de 3 linhas) até o primeiro lema do capítulo seguinte; capítulos sem
nenhum lema reconhecido (2, 4, 7, 13, 15, 28, 29, 30) ficam como ausentes (Salônio não os trata ou o lema não foi achado). O Prólogo/abertura entra no cap. 1.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/bim_early-english-books-1641-1700_1847_53'
GRUPO = 'lat-salonio'
p = C.baixar('https://archive.org/download/bim_early-english-books-1641-1700_1847_53/bim_early-english-books-1641-1700_1847_53_djvu.txt', 'pl53_1847_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(75900, 76100) if 'IN PARABOLAS SALOMONIS' in L[i])
A1 = next(i for i in range(A0 + 1000, A0 + 3500) if 'IN ECCLESIASTEN' in L[i])
m = H.marcas_lema(C, L, A0 + 10, A1, minimo=2, janela=3, fold=True)
ini = H.inicios(m)
cor = H.cortes(ini, A0, A1)
print('linhas', A0, A1, sorted(cor))
for cap in C.CAPS:
    if cap not in cor:
        C.ausente(cap, GRUPO, f'Salônio de Genebra, Expositio mystica in Parabolas Salomonis: nenhum versículo de Pr {cap} reconhecido no diálogo (obra curta e seletiva).')
        continue
    a, b = cor[cap]
    campos = {'Autor': 'Salônio de Genebra (séc. V)', 'Obra': 'In Parabolas Salomonis expositio mystica (diálogo com Verano)' + (', com a abertura' if cap == 1 else ''),
              'Passagem': f'Pr {cap} (versículos escolhidos)', 'Edição': 'PL 53, 967–994', 'Fonte': URL,
              'Cobre': 'só os versículos que o diálogo toca neste capítulo (obra seletiva); corte aproximado pelo lema da NV', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'salonio-expositio-mystica-in-parabolas', 'Salônio de Genebra, Expositio mystica in Parabolas Salomonis', campos, H.texto(L, a, b),
             'OCR do archive.org (PL 53 de 1847): conferir antes de citar. Diálogo em perguntas e respostas (Veranus/Salonius); capítulo atribuído pelo versículo comentado. ' + C.NUMERACAO)
    print('Pr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-salonio.py', 'Salônio de Genebra, Expositio mystica in Parabolas Salomonis (PL 53, OCR archive.org)', ['salonio-expositio-mystica-in-parabolas'], 'OCR médio; obra seletiva: capítulos 2, 4, 7, 13, 15, 28, 29, 30 sem lema reconhecido')
