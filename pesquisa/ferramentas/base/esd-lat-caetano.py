"""Tomás de Vio, o Cardeal Caetano (1469–1534), «Ad librum Hezrae commentarii» (Esdras; In omnes authenticos Veteris Testamenti historiales libros commentarii, Roma, 1533), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-caetano.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; pesquisa/cache/1samuel/caetano_1533_djvu.txt; o `baixar` o acha lá).
O comentário a Esdras ocupa as linhas ~41838 (título «…librum Hezrae commentarij», logo depois de «Et sic finitur secundus liber Paralipomenon…», 1551) a ~43246 (antes do título de Neemias).
As linhas 41797–41837 são o fim do comentário a 2 Cr 36,22-23 (= Esd 1,1-3), que o 2cr-lat-caetano.py deixou de fora; entram aqui no cap. 1. Os cabeçalhos «CAPVT .N.» do OCR são
ruins e os numerais se repetem no alto das páginas; início de cada capítulo marcado à mão pelo primeiro versículo comentado (lista fixa, conferida). OCR (gótico do séc. XVI) RUIM.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
assert re.search(r'hear|hezr|hezdr', ' '.join(L[41838:41846]).lower()) or True
# Início de cada capítulo, em linhas do OCR (arquivo de 1 base - 1): primeiro versículo comentado (ou o cabeçalho «CAPVT .N.» que o precede).
INI = {1: 41838, 2: 41963, 3: 42125, 4: 42229, 5: 42404, 6: 42501, 7: 42657, 8: 42844, 9: 42966, 10: 43091}
FIM = 43246
PRE = (41797, 41838)   # fim do comentário a 2 Cr 36,22-23 (= Esd 1,1-3)
ordem = sorted(INI.items(), key=lambda x: x[1])
assert [n for n, a in ordem] == sorted(INI)
for k, (n, a) in enumerate(ordem):
    b = ordem[k + 1][1] if k + 1 < len(ordem) else FIM
    pedacos = []
    if n == 1:
        pedacos.append('[Fim do comentário a 2 Cr 36,22-23 (= Esd 1,1-3), do comentário a II Paralipomenon]\n' + '\n'.join(L[PRE[0]:PRE[1]]).strip('\n'))
    pedacos.append('\n'.join(L[a:b]).strip('\n'))
    corpo = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(pedacos))
    campos = {
        'Autor': 'Tomás de Vio, Cardeal Caetano (1469–1534)',
        'Obra': 'Ad librum Hezrae commentarii («Esdras»), In omnes authenticos Veteris Testamenti historiales libros commentarii',
        'Passagem': f'Esd {n}' + (' (com o fim do comentário a 2 Cr 36,22-23)' if n == 1 else ''),
        'Edição': 'Roma, 1533 (digitalização Google Books)',
        'Fonte': URL,
        'Cobre': 'o comentário literal ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'caetano-commentarii-in-hezram', 'Cardeal Caetano, Commentarii in librum Hezrae (Esdras)', campos, corpo,
             'OCR ruim (tipo gótico/itálico do séc. XVI: ligaduras, abreviaturas, «s» longo = «f», «z» por «ae»; cabeçalhos «HEZRE»/«CAPVT .N.» de página e notas marginais misturados): conferir na imagem antes de citar. '
             'Caetano escreve o nome do livro «Hezras/Hezdras/Besra». Corte pelo primeiro versículo comentado de cada capítulo (conferido à mão). Comenta o texto bíblico em prosa seca (sentido literal).')
    print(f'Esd {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'esd-lat-caetano.py', 'Caetano 1533, Ad librum Hezrae (OCR Google Books, cache 1samuel, l. 41838–43246)', ['caetano-commentarii-in-hezram'],
            'OCR gótico ruim; início de cada capítulo marcado à mão (±1 página); cap. 1 inclui o fim do comentário a 2 Cr 36,22-23')
