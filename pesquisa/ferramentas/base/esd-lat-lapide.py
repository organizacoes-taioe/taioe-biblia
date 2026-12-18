"""Cornélio a Lápide, Commentaria in Esdram (et Nehemiam) (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo de Esdras.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt; o `baixar` o acha lá). O comentário a Esdras vem logo depois do
de II Par.: «PROCEMIUM in secundum Historialium tomum» (aos livros Esdras a Macabeus; l. ~100001; fica no cap. 1), «Prologus et argumentum» e dez capítulos, cada um com «CAPUT … / SYNOPSIS CAPITIS»
(o OCR estropia as duas palavras: «GAPUT», «bYNOPSIS»). O de Neemias (cap. 1 recomeça) fica fora. Numeração da Vulgata (= NV).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
i0 = next(i for i in range(99900, 100100) if re.match(r'^\s*PROC?EMIUM', L[i]))
syn = [i for i in range(i0, i0 + 4200) if re.match(r'^\W*[A-Za-z]{0,4}[NY]OP[S5]\w{1,3}\s+[CG]APIT', L[i], re.I)]
assert len(syn) >= 11 and syn[0] < i0 + 800, [i - i0 for i in syn]
syn = syn[:11]   # 10 de Esdras + a 1.ª de Neemias
starts = {}
for n, s in enumerate(syn, 1):
    cl = [i for i in range(s - 6, s) if re.search(r'\b[CG]APUT\b|\bAPUT\b', L[i])]
    starts[n] = cl[-1] if cl else s - 1
starts[1] = i0
fim = starts[11]
for n in range(1, 11):
    assert starts[n] < (starts[n + 1] if n < 10 else fim), (n, starts)
print('inícios:', starts, 'fim', fim)
for n in C.CAPS:
    a = starts[n]
    b = starts[n + 1] if n < 10 else fim
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in Esdram et Nehemiam, ed. Lyon (Pelagaud), t. II (Historialia, Esdras a Macabeus)',
        'Passagem': f'Esd {n}' + (' (com o «Proemium» ao tomo dos livros históricos, o «Prologus et argumentum» e o título do livro)' if n == 1 else ''),
        'Edição': 'Lyon, Pelagaud, t. II (Josué a Macabeus), pp. ~774–805 (Esdras); OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-esdram', 'Cornélio a Lápide, Commentaria in Esdram', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos no meio («COMMENTARIA IN ESDRAM ET NEHEMIAM. Cap. N»). '
             'Corte pelas «SYNOPSIS CAPITIS»: o trecho abre com o «CAPUT» e a sinopse. Numeração da Vulgata (= NV). Em 2 Cr 36,22-23 Lápide remete a este livro («lib. sequenti, initio primi capitis»).')
    print(f'Esd {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'esd-lat-lapide.py', 'Lápide, Commentaria in Esdram (Lyon t. II, OCR archive.org, cache 1samuel)', ['lapide-commentaria-in-esdram'],
            'OCR médio; corte pelas SYNOPSIS CAPITIS (±1 pág.); cap. 1 inclui o Proemium ao tomo dos Historialia (Esdras a Macabeus) e o Prologus')
