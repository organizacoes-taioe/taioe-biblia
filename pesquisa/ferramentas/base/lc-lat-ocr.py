"""Comentários a Lucas por OCR (archive.org): Boaventura, Alberto, Glosa com Lira, Hugo, Dionísio, Maldonado, Toledo, Stella, Lápide, Knabenbauer.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-lat-ocr.py [obra ...]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('lc-lat-comum')
C = T.C
N = r'([IVXLYTivxlu1][IVXLYTivxlu1 ]{0,10})'
A = 'https://archive.org/details/'
FIM = r'\W{0,8}\d{0,4}\W{0,3}$'


def um(chave, partes, slug, autor, obra, edicao, fonte, nota, bonus=30, passo=30, folga=(40, 30)):
    if len(sys.argv) > 1 and chave not in sys.argv[1:]:
        return
    por, probs = {}, []
    for nome, a, b, caps, tit in partes:
        r = T.segmentar(T.linhas(nome), a - 1, b, passo, caps, titulo=re.compile(tit) if tit else None, bonus=bonus)
        print(chave, {c: (r[c] + 1) for c in sorted(r)})
        probs += [f'sem corte: cap {c}' for c in caps if c not in r and not (chave == 'dionisio' and c == 9)]
        for c, v in T.trechos(nome, r, b, folga=folga, A=a - 1, cobre='o capítulo (fronteiras aproximadas, com folga)', nota_linha='; fronteiras aproximadas').items():
            por.setdefault(c, []).extend(v)
    T.gravar(slug, autor, obra, por, edicao, fonte, nota, probs)


um('boaventura', [('boaventura7_djvu.txt', 1929, 111000, C.CAPS, r'^.{0,30}LUCAE +C[.,]? *' + N + FIM)], 'boaventura-commentarius-in-lucam', 'São Boaventura (c. 1217–1274)',
   'Commentarius in Evangelium S. Lucae', 'Opera omnia, t. VII, Quaracchi, 1895', A + 'operaomnia07bona', 'OCR sem correção, duas colunas. Corte pelos títulos correntes e trigramas, com folga.')
AT = r'^.{0,30}(?:CAPUT|LUC\S{1,4} *,) +' + N + r'\b'
um('alberto', [('alberto22_djvu.txt', 500, 87082, list(range(1, 10)), AT), ('alberto23_djvu.txt', 200, 89000, list(range(10, 25)), AT)],
   'alberto-magno-in-lucam', 'Santo Alberto Magno (c. 1200–1280)', 'Enarrationes in Evangelium Lucae', 'Opera omnia, ed. Borgnet, t. 22–23 (Paris, Vivès, 1894–95)',
   A + 'operaomniaexedit22albe', 'OCR sem correção. Caps. 10–24 do t. 23 (' + A + 'operaomniaexedit23albe). Corte pelos títulos CAPUT e correntes, e trigramas.')
um('glosa', [('glossa_1603_05_djvu.txt', 95891, 140509, C.CAPS, r'^.{0,6}C ?A ?P[VU]?T?\.? *' + N + r'\W{0,6}$')], 'glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)',
   'Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Lucam', 'Veneza, 1603, t. V', A + 'bibliorumsacroru05strauoft',
   'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem. Corte por trigramas da Vulgata e títulos CAPVT.', bonus=25, passo=40, folga=(60, 60))
um('hugo', [('hugo_t6_djvu.txt', 58360, 122253, C.CAPS, r'^.{0,30}[Ll]u[ce]am\S*[ ,.\']+C[ap]{1,2}\W+' + N + FIM)], 'hugo-postilla-super-lucam', 'Hugo de São Caro (c. 1200–1263)',
   'Postilla super Lucam', 'Opera omnia, t. VI, ed. de 1645', A + 'bub_gb_e_Tiofu1pDcC', 'OCR sem correção, duas colunas: conferir na imagem. Corte pelos títulos correntes e trigramas.', folga=(60, 50))
DT = r'^.{0,12}[EK]NARRAT\S+ +\S{2} +C\S{1,3} +' + N + r'[.,]? +L'
um('dionisio', [('dionisio_opera11_djvu.txt', 40285, 69480, list(range(1, 10)), DT), ('dionisio_opera12_djvu.txt', 1, 29880, list(range(9, 25)), DT)],
   'dionisio-enarratio-in-lucam', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in Evangelium secundum Lucam', 'Opera omnia, t. 11–12, Montreuil, 1900–1901',
   A + 'operaomniainunum11deni', 'OCR sem correção. Lc 10–24 no t. 12 (' + A + 'operaomniainunum12deni). Corte pelos títulos correntes e trigramas, com folga.')
um('lapide', [('lapide_commentariainscr16lapi_djvu.txt', 1200, 43100, C.CAPS, r'^.{0,20}LUC\S+[ ,.;:(]+[cCeG]\S{0,4} *' + N + FIM)],
   'lapide-commentaria-in-lucam', 'Cornélio a Lápide (1567–1637)', 'Commentaria in Lucam', 'Paris, Vivès, t. XVI', A + 'commentariainscr16lapi',
   'OCR sem correção (grego e hebraico ilegíveis), inteiro. Corte pelos títulos correntes e trigramas, com folga.')
um('knabenbauer', [('knab_lc_djvu.txt', 1700, 38900, C.CAPS, r'^.{0,8}L[Uu][Cc]\. +(\d{1,2}), *\d')], 'knabenbauer-commentarius-in-lucam', 'Joseph Knabenbauer SJ (1839–1911)',
   'Commentarius in Evangelium secundum Lucam', 'Cursus Scripturae Sacrae, Paris, Lethielleux, 1896', A + 'knabenbauer-commentarius-in-quatuor-s-evangelia-domini-n-iesu-christi',
   'OCR sem correção, inteiro. Corte pelos títulos correntes «Luc. N, v».')
um('stella', [('stella_1583_djvu.txt', 1000, 159160, C.CAPS, r'^.{0,8}C ?A ?P ?[VU] ?T\.? *' + N + FIM)], 'stella-enarrationes-in-lucam', 'Frei Diego de Estella OFM (1524–1578)',
   'In sacrosanctum Iesu Christi Evangelium secundum Lucam enarrationes', 'ed. de 1583', A + 'bub_gb_XlbpnkNXbNgC', 'OCR sem correção (s longo lido como f). Corte pelos títulos CAPVT e trigramas, com folga.', bonus=60)

# Toledo (caps. 1–12): títulos «CAPVT SECVNDVM…» vistos no OCR
if len(sys.argv) == 1 or 'toledo' in sys.argv[1:]:
    r = {1: 2000, 2: 39941, 3: 51795, 4: 59910, 5: 68122, 6: 76688, 7: 87107, 8: 94852, 9: 104118, 10: 115474, 11: 121958, 12: 132743}
    fim = len(T.linhas('toledo_lc_djvu.txt'))
    T.gravar('toledo-commentarii-in-lucam', 'Francisco de Toledo SJ (1532–1596)', 'Commentarii in prima XII capita Evangelii secundum Lucam',
             T.trechos('toledo_lc_djvu.txt', {c: i - 1 for c, i in r.items()}, fim, folga=(40, 30), A=1999, cobre='o capítulo (fronteiras aproximadas)', nota_linha='; fronteiras aproximadas'),
             'ed. de 1600', A + 'bub_gb_6uKOsGhmXk0C', 'OCR sem correção. Só Lc 1–12 (a obra para aí). Corte pelos títulos «Capvt …»; o fim do cap. 12 leva os índices, se houver.')

# Maldonado: brevíssimo em boa parte de Lucas (remete a Mateus); capítulos cujos títulos se juntam ficam com o mesmo bloco
if len(sys.argv) == 1 or 'maldonado' in sys.argv[1:]:
    M = 'maldonado_1617_djvu.txt'
    L = T.linhas(M)
    G = [((1,), 69045), ((2,), 74287), ((3,), 78643), ((4, 5, 6), 79540), ((7, 8), 82158), ((9,), 82962), ((10,), 83263), ((11,), 84907), ((12,), 85798), ((13,), 87381),
         ((14,), 89115), ((15,), 89659), ((16,), 92574), ((17,), 95635), ((18,), 96758), ((19,), 98745), ((20, 21), 99155), ((22,), 99428), ((23,), 99713), ((24,), 100454)]
    por = {}
    for k, (caps, a) in enumerate(G):
        b = G[k + 1][1] if k + 1 < len(G) else 103650
        a2, b2 = max(69044, a - 41), min(103650, b + 40)
        junto = f'; Lc {caps[0]}–{caps[-1]} juntos' if len(caps) > 1 else ''
        for c in caps:
            por[c] = [(f'[linhas {a2 + 1}–{b2} de {M}; fronteiras aproximadas{junto}]\n' + '\n'.join(L[a2:b2]), 'o capítulo (fronteiras aproximadas, com folga)' + junto)]
    T.gravar('maldonado-in-lucam', 'João Maldonado SJ (1533–1583)', 'Commentarii in quatuor Evangelistas: in Lucam', por, 'Commentarii in quatuor Euangelistas, 1617',
             A + 'bub_gb_nSMSpMvOeZAC', 'OCR sem correção, duas colunas, fraco. Maldonado trata Lucas brevemente (o paralelo está no comentário a Mateus). Corte pelos títulos correntes «In Lucae cap. N»; blocos curtos com folga.')
