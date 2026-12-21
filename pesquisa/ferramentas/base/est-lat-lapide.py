"""Cornélio a Lápide, Commentaria in Esther (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo de Ester.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt), logo depois de Judite. «COMMENTARIA IN ESTHER» (l. 117379) vai
até os «COMMENTARIA IN LIBROS MACHABAEORUM» (l. 122392). Dezesseis «CAPUT / SYNOPSIS CAPITIS» (capítulos da Vulgata de Jerônimo; OCR estropia C por G etc.): inícios fixados à mão
(números de linha de 1 em 1, como no grep -n). Vg 1–10 vão para os capítulos nossos de mesmo número (o Vg 10 inteiro, com os vv. 4-13, vai no cap. 10);
Vg 11–16 (acréscimos) vão para os capítulos nossos de `VG_DEST` (est-lat-comum.py), em arquivos «-vgNN», inteiros (os caps. Vg 11, 13 e 15 caem em dois capítulos nossos).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
INI = {1: 117379, 2: 118288, 3: 118935, 4: 119371, 5: 119534, 6: 119758, 7: 120015, 8: 120278, 9: 120548, 10: 120929, 11: 121318, 12: 121463, 13: 121566, 14: 121678, 15: 121953, 16: 122193}
FIM = 122391
assert 'ESTHER' in ' '.join(L[INI[1] - 1:INI[1] + 3]), L[INI[1] - 1:INI[1] + 3]
assert 'MACHAB' in ' '.join(L[FIM:FIM + 6]).upper(), L[FIM:FIM + 6]
for n in range(1, 16):
    assert INI[n] < INI[n + 1]
NOTA = ('OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos («COMMENTARIA IN ESTHER. Cap. N»). '
        'Corte pelos «CAPUT / SYNOPSIS CAPITIS» (±1 página). Lápide numera pela Vulgata de Jerônimo (16 capítulos). ' + C.NUMERACAO)
EDIC = 'Lyon, Pelagaud, t. II, pp. ~921–960 (Ester); OCR do archive.org (conferir a página na imagem)'
for n in range(1, 17):
    a = INI[n] - 1
    b = (INI[n + 1] if n < 16 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    if n <= 10:
        campos = {
            'Autor': 'Cornélio a Lápide (1567–1637)',
            'Obra': 'Commentaria in Esther, ed. Lyon (Pelagaud), t. II (Historialia, Josué a Macabeus)',
            'Passagem': f'Est {n}' + (' (com o «Argumentum» do livro)' if n == 1 else '') + (' (Vg 10 inteiro: 10,1-3 hebraico e 10,4-13, o acréscimo F)' if n == 10 else '') + ' (Lápide numera pela Vulgata de Jerônimo)',
            'Edição': EDIC, 'Fonte': URL,
            'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras',
            'Oriental': 'não', 'Língua': 'la',
        }
        C.gravar(n, 'lapide-commentaria-in-esther', 'Cornélio a Lápide, Commentaria in Esther', campos, corpo,
                 NOTA + (' O cap. 1 traz o «Argumentum» (autor, época, o rei Assuero identificado, cânon, acréscimos).' if n == 1 else ''))
    else:
        G.gravar_vg(C, n, corpo, 'lapide-commentaria-in-esther', 'Cornélio a Lápide, Commentaria in Esther', 'Cornélio a Lápide (1567–1637)',
                    'Commentaria in Esther, ed. Lyon (Pelagaud), t. II', EDIC, URL, NOTA)
    print(f'Vg {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'est-lat-lapide.py', 'Lápide, Commentaria in Esther (Lyon t. II, OCR archive.org, cache 1samuel, l. 117379–122391)',
            ['lapide-commentaria-in-esther'] + [f'lapide-commentaria-in-esther-vg{n}' for n in range(11, 17)],
            'OCR médio; corte pelos CAPUT/SYNOPSIS (±1 pág.); Vg 11–16 em arquivos -vgNN nos caps. 1 e 10 (vg11), 1 (vg12), 3 e 4 (vg13), 4 (vg14), 4 e 5 (vg15), 8 (vg16); cap. 1 inclui o Argumentum')
