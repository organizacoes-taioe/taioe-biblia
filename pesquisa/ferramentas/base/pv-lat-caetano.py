"""Cardeal Caetano (Tomás de Vio, 1469–1534), *In Parabolas Salomonis commentarii* (Opera omnia quotquot in Sacrae Scripturae expositionem reperiuntur, t. III, Lyon, 1639), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-caetano.py

OCR do archive.org (https://archive.org/details/bub_gb_LVKd0w3rcfsC; cache caetano_opera_1639_djvu.txt). O t. III traz Salmos, Provérbios, Eclesiastes e Is 1–3; Provérbios vai
de «IN PARABOLAS COMMENT.» (l. ~99062) à primeira página do Eclesiastes (l. ~124700). OCR PÉSSIMO (letras trocadas, «s» longo). Comentário literal «iuxta Hebraicam veritatem»
com tradução própria (por isso o lema da NV quase não bate). Corte por blocos de 40 linhas, programação dinâmica pelo vocabulário da NV (jo-lat-comum.cortar_vocab): APROXIMADO.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_d = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location('H', os.path.join(_d, 'pv-lat-comum.py')); H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
_sp2 = importlib.util.spec_from_file_location('J', os.path.join(_d, 'jo-lat-comum.py')); J = importlib.util.module_from_spec(_sp2); _sp2.loader.exec_module(J)
URL = 'https://archive.org/details/bub_gb_LVKd0w3rcfsC'
GRUPO = 'lat-caetano'
p = C.baixar('https://archive.org/download/bub_gb_LVKd0w3rcfsC/bub_gb_LVKd0w3rcfsC_djvu.txt', 'caetano_opera_1639_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(98900, 99200) if re.search(r'P\s*A\s*R\s*A\s*B\s*O\s*L\s*A\s*S', L[i])) - 8
A1 = next(i for i in range(124000, 125200) if re.search(r'In\s*Eccle', L[i])) - 2
cadeia, blocos = J.cortar_vocab(C, L, A0, A1, N=31, tam=30, maxcaps=3, minlen=4)
por = J.por_capitulo(blocos, cadeia)
print('linhas', A0, A1, sorted(por))
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Caetano, In Parabolas Salomonis: nenhum trecho atribuído a Pr {cap} (OCR péssimo; o texto do capítulo vai com o vizinho).')
        continue
    a, b = por[cap]
    if cap == 1:
        a = A0
    campos = {'Autor': 'Cardeal Caetano, Tomás de Vio (1469–1534)', 'Obra': 'In Parabolas Salomonis commentarii (comentário literal sobre o hebraico)',
              'Passagem': f'Pr {cap}', 'Edição': 'Opera omnia in Sacrae Scripturae expositionem, t. III, Lyon, 1639 (digitalização Google Books)', 'Fonte': URL,
              'Cobre': 'o comentário literal ao capítulo; APROXIMADO (conferir na fonte): OCR péssimo e corte pelo vocabulário da NV, que a tradução própria de Caetano pouco repete',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'caetano-in-parabolas-salomonis', 'Cardeal Caetano, In Parabolas Salomonis commentarii', campos, H.texto(L, a, b),
             'OCR PÉSSIMO (letras trocadas, «s» longo lido como «f», colunas misturadas): conferir na imagem antes de citar; o corte pode errar capítulos (vizinhos). ' + C.NUMERACAO)
    print('Pr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-caetano.py', 'Caetano, In Parabolas Salomonis (Lyon 1639, archive.org bub_gb_LVKd0w3rcfsC, l. %d–%d)' % (A0, A1), ['caetano-in-parabolas-salomonis'], 'OCR péssimo; corte por vocabulário/DP (aproximado)')
