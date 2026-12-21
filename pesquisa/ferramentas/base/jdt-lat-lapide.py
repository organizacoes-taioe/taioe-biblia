"""Cornélio a Lápide, Commentaria in Judith (Lyon, Pelagaud, t. II, OCR do archive.org), por capítulo de Judite.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-lat-lapide.py

Usa o OCR já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt), logo depois de Tobias. «COMMENTARIA IN JUDITH»
(Argumentum, l. ~112493) vai até «COMMENTARIA IN ESTHER» (l. ~117379). Dezesseis «CAPUT … / SYNOPSIS CAPITIS» (OCR estropia G por C etc.): inícios fixados à mão (números de linha de 1 em 1,
como no grep -n); o do cap. 9 (cabeçalho perdido no OCR) foi posto na linha logo antes do «SYNOPSIS CAPITIS» (l. 114821); onde um cabeçalho de página «COMMENTARIA IN JUDITH. Cap. N»
precede o «CAPUT», o início é o cabeçalho. Lápide comenta pela Vulgata de Jerônimo.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jdt-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
# linhas de 1 em 1 (grep -n); L é 0-based
INI = {1: 112493, 2: 113194, 3: 113452, 4: 113579, 5: 113792, 6: 113983, 7: 114211, 8: 114351, 9: 114821, 10: 115012, 11: 115333, 12: 115643, 13: 115886, 14: 116369, 15: 116580, 16: 116831}
FIM = 117378
assert 'JUDITH' in ' '.join(L[INI[1] - 1:INI[1] + 3]), L[INI[1] - 1:INI[1] + 3]
assert 'ESTHER' in ' '.join(L[FIM - 1:FIM + 3]), L[FIM - 1:FIM + 3]
for n in range(1, 16):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 16 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in Judith, ed. Lyon (Pelagaud), t. II (Historialia, Josué a Macabeus)',
        'Passagem': f'Jdt {n}' + (' (com o «Argumentum» do livro)' if n == 1 else '') + ' (Lápide numera pela Vulgata de Jerônimo)',
        'Edição': 'Lyon, Pelagaud, t. II, pp. ~877–920 (Judite); OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo (texto da Vulgata, depois a explicação); aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-judith', 'Cornélio a Lápide, Commentaria in Judith', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde números de versículo; cabeçalhos de página soltos («COMMENTARIA IN JUDITH. Cap. N»). '
             'Corte pelos «CAPUT / SYNOPSIS CAPITIS». ' + C.NUMERACAO + ' O cap. 1 traz o «Argumentum» (autor, época, o rei Nabucodonosor identificado, cânon, texto caldeu/grego).')
    print(f'Jdt {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'jdt-lat-lapide.py', 'Lápide, Commentaria in Judith (Lyon t. II, OCR archive.org, cache 1samuel, l. 112493–117378)', ['lapide-commentaria-in-judith'],
            'OCR médio; corte pelos CAPUT/SYNOPSIS (±1 pág.); cap. 9: cabeçalho perdido no OCR, início posto antes do SYNOPSIS; cap. 1 inclui o Argumentum; numeração Vg')
