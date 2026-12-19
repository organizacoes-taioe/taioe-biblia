"""Cornélio a Lápide, Commentaria in Nehemiam (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo de Neemias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt). O comentário a Neemias («LIBER NEHEMIAE / ARGUMENTUM», l. ~103249;
no t. II ele fecha o de Esdras, e o esd-lat-lapide.py corta o cap. 10 de Esdras na «SYNOPSIS» de Neemias 1, de modo que o Argumentum ficou com Esd 10 — aqui entra no cap. 1) vai até «COMMENTARIA IN TOBIAM» (l. ~106988).
Treze capítulos, cada um com «CAPUT … / SYNOPSIS CAPITIS» (o OCR estropia as duas palavras); o do cap. 5 perdeu a sinopse: começa no «CAPUT QUINTUM» (l. 104476). Numeração da Vulgata
(Lápide segue a Vg: Vg 4,1-6 = hebr. 3,33-38 e Vg 9,38 = hebr. 10,1; v. nota).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ne-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
i0 = next(i for i in range(103200, 103300) if re.match(r'^\s*LIBER\s+NEHEM', L[i]))
fim = next(i for i in range(106900, 107100) if re.match(r'^\s*IN\s+TOBIAM', L[i])) - 2
syn = [i for i in range(i0, fim) if re.match(r'^\W*[A-Za-z^]{0,4}[NY]OP[S5]\w{1,3}\s*[CG]APIT', L[i], re.I)]
syn.append(104477)   # sinopse do cap. 5 perdida no OCR
syn = sorted(syn)
assert len(syn) == 13, syn
starts = {}
for n, s in enumerate(syn, 1):
    cl = [i for i in range(s - 6, s + 1) if re.search(r'\b[CG]APUT\b|\bAPUT\b', L[i])]
    starts[n] = cl[-1] if cl else s - 1
starts[1] = i0
starts[14] = fim
for n in range(1, 14):
    assert starts[n] < starts[n + 1], (n, starts)
print('inícios:', starts)
for n in C.CAPS:
    a = starts[n]
    b = starts[n + 1]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in Nehemiam («Liber Nehemiae sive Lib. II Esdrae»), ed. Lyon (Pelagaud), t. II (Historialia, Josué a Macabeus)',
        'Passagem': f'Ne {n}' + (' (com o «Argumentum» do livro)' if n == 1 else '') + ' (Lápide numera pela Vulgata)',
        'Edição': 'Lyon, Pelagaud, t. II, pp. ~805–838 (Neemias); OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-nehemiam', 'Cornélio a Lápide, Commentaria in Nehemiam', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos no meio («COMMENTARIA IN NEHEMIAM. Cap. N»). '
             'Corte pelas «SYNOPSIS CAPITIS»: o trecho abre com o «CAPUT» e a sinopse. Numeração da Vulgata: o «Cap. 4» de Lápide começa em Vg 4,1 (= NV 3,33) e o «Cap. 10», em Vg 10,1 (= NV 10,2; Vg 9,38 = NV 10,1 fica no cap. 9): '
             'gravado pelo capítulo da Vulgata. O cap. 1 traz a discussão sobre a identidade de Neemias com o de Esd 2,63 e 8,9 (v. «Athersatha»).')
    print(f'Ne {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'ne-lat-lapide.py', 'Lápide, Commentaria in Nehemiam (Lyon t. II, OCR archive.org, cache 1samuel, l. 103249–106987)', ['lapide-commentaria-in-nehemiam'],
            'OCR médio; corte pelas SYNOPSIS CAPITIS (±1 pág.; a do cap. 5 perdida: início no «CAPUT QUINTUM»); cap. 1 inclui o Argumentum; numeração Vg')
