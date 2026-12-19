"""Tomás de Vio, o Cardeal Caetano (1469–1534), «In librum Nehemiae commentarii» (In omnes authenticos Veteris Testamenti historiales libros commentarii, Roma, 1533), por capítulo de Neemias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-lat-caetano.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; pesquisa/cache/1samuel/caetano_1533_djvu.txt).
O comentário a Neemias vai da linha 43248 («Thomae de Vio Caietani … in librum Nehemiae commentarii», logo depois de «Et sic finitur liber Hezrae») até 45375 («Et sic finitur liber Nehemiae»; depois vem o título de Ester).
Os cabeçalhos «CAPVT .N.» do OCR servem de marca (o OCR repete o numeral no alto das páginas: valem os que antecedem o versículo citado); o cap. 10 é achado por DP entre o IX e o «Sacerdotes, leuitae…» (Ne 10,29 NV), porque
Caetano abre o «CAPVT .X.» em Vg 10,28 (a lista dos signatários e o pacto, Vg 9,38–10,27, ficam no seu cap. IX). Numeração da Vulgata: o «CAPVT .IIII.» começa em Vg 4,1 (= NV 3,33). OCR (gótico do séc. XVI) RUIM.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ne-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
assert 'commentar' in ' '.join(L[43249:43253]).lower()
assert 'liber' in ' '.join(L[45370:45376]).lower()
INI = {1: 43248, 2: 43349, 3: 43560, 4: 43625, 5: 43807, 6: 43957, 7: 44078, 8: 44211, 9: 44344, 11: 44773, 12: 44915, 13: 45121}
DECIMO = 44649   # «CAPVT .X.» de Caetano = Vg 10,28
FIM = 45376
cad, bl, _ = G.cortar_ocr(C, L, INI[9], INI[11], N=13, tam=20, limites=[(INI[9], 9, 10), (DECIMO, 10, 10)])
por = G.por_capitulo(bl, cad)
assert 9 in por and 10 in por, por
INI[10] = por[10][0]
print('cap. 10 (Vg 9,38) começa em', INI[10], 'DP; «CAPVT .X.» de Caetano em', DECIMO)
ordem = sorted(INI.items(), key=lambda x: x[1])
assert [n for n, a in ordem] == sorted(INI)
for k, (n, a) in enumerate(ordem):
    b = ordem[k + 1][1] if k + 1 < len(ordem) else FIM
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Tomás de Vio, Cardeal Caetano (1469–1534)',
        'Obra': 'In librum Nehemiae commentarii («Liber Nehemiae»), In omnes authenticos Veteris Testamenti historiales libros commentarii',
        'Passagem': f'Ne {n}' + (' (começo do comentário: «Verba Nehemiae…»)' if n == 1 else '') + ' (Caetano numera pela Vulgata)',
        'Edição': 'Roma, 1533 (digitalização Google Books)',
        'Fonte': URL,
        'Cobre': 'o comentário literal ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'caetano-commentarii-in-nehemiam', 'Cardeal Caetano, Commentarii in librum Nehemiae', campos, corpo,
             'OCR ruim (tipo gótico/itálico do séc. XVI: ligaduras, abreviaturas, «s» longo = «f», «z» por «et»; cabeçalhos «NEHEMIE»/«CAPVT .N.» de página e notas marginais misturados): conferir na imagem antes de citar. '
             'Corte pelos cabeçalhos «CAPVT .N.» (o cap. 10 por DP). Caetano não comenta a lista dos signatários (NV 10,2-28 = Vg 10,1-27) e abre o seu «CAPVT .X.» em Vg 10,28 (NV 10,29): '
             'o cap. 10 daqui é só esse trecho (o pacto, NV 10,29-40). O começo do cap. 4 (Vg 4,1-6) é NV 3,33-38.')
    print(f'Ne {n}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'ne-lat-caetano.py', 'Caetano 1533, In librum Nehemiae (OCR Google Books, cache 1samuel, l. 43248–45375)', ['caetano-commentarii-in-nehemiam'],
            'OCR gótico ruim; início dos caps. pelos cabeçalhos CAPVT .N. (±1 página); cap. 10 por DP (Caetano divide o X em Vg 10,28)')
