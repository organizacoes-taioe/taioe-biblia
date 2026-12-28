"""Comentários a João por OCR (archive.org): Boaventura (comentário e Collationes), Toledo, Lápide, Knabenbauer, Maldonado, Dionísio, Hugo, Alberto,
Glosa com Lira e Escoto Erígena. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-lat-ocr.py [obra ...]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('joao-lat-comum')
C = T.C
N = r'([IVXLYTivxlu1][IVXLYTivxlu1 ]{0,10})'
A = 'https://archive.org/details/'
IO = r'[IlL1li!][OQ]A\S{2,6}'  # IOAN(NEM) como o OCR lê


def um(chave, partes, slug, autor, obra, edicao, fonte, nota, bonus=30, passo=30, folga=(40, 30)):
    if len(sys.argv) > 1 and chave not in sys.argv[1:]:
        return
    por, probs = {}, []
    for nome, a, b, caps, tit in partes:
        r = T.segmentar(T.linhas(nome), a - 1, b, passo, caps, titulo=re.compile(tit) if tit else None, bonus=bonus)
        print(chave, {c: (r[c] + 1) for c in sorted(r)})
        probs += [f'sem corte: cap {c}' for c in caps if c not in r]
        for c, v in T.trechos(nome, r, b, folga=folga, A=a - 1, cobre='o capítulo (fronteiras aproximadas, com folga)', nota_linha='; fronteiras aproximadas').items():
            por.setdefault(c, []).extend(v)
    T.gravar(slug, autor, obra, por, edicao, fonte, nota, probs)


BH = r'^.{0,25}[IlL1]N +' + IO + r' +C[.,AP]{0,3} *' + N + r'\W{0,6}\d{0,4}\W{0,3}$'
um('boaventura', [('boaventura6_djvu.txt', 39941, 87698, C.CAPS, BH)], 'boaventura-commentarius-in-ioannem', 'São Boaventura (c. 1217–1274)',
   'Commentarius in Evangelium S. Ioannis', 'Opera omnia, t. VI, Quaracchi, 1893', A + 'operaomnia06bona', 'OCR sem correção, duas colunas. Corte pelos títulos correntes e trigramas, com folga.')
um('collationes', [('boaventura6_djvu.txt', 88498, 107876, C.CAPS, r'^\W{0,4}COLLAT\S* +\S{2,3} +' + IO + r' +CA\S+ +' + N + r'[.,]? +CO')], 'boaventura-collationes-in-ioannem', 'São Boaventura (c. 1217–1274)',
   'Collationes in Evangelium S. Ioannis', 'Opera omnia, t. VI, Quaracchi, 1893', A + 'operaomnia06bona', 'OCR sem correção. Corte pelos títulos «Collationes in Ioannem cap. N».', bonus=60, passo=15, folga=(8, 8))
um('lapide', [('lapide_commentariainscr16lapi_djvu.txt', 43160, 99870, C.CAPS, r'^.{0,20}JOAN\S+[ ,.;:(]+[cCeG]\S{1,4} *' + N + r'\W{0,8}\d{0,4}\W{0,3}$')],
   'lapide-commentaria-in-ioannem', 'Cornélio a Lápide (1567–1637)', 'Commentaria in Ioannem', 'Paris, Vivès, t. XVI', A + 'commentariainscr16lapi',
   'OCR sem correção (grego e hebraico ilegíveis), inteiro. Corte pelos títulos correntes e trigramas, com folga. Arquivos longos: ler por lema.')
um('knabenbauer', [('knab_jo_djvu.txt', 5450, 46950, C.CAPS, r'^.{0,8}IOAN\. +(\d{1,2}), *\d')], 'knabenbauer-commentarius-in-ioannem', 'Joseph Knabenbauer SJ (1839–1911)',
   'Commentarius in Evangelium secundum Ioannem', 'Cursus Scripturae Sacrae, Paris, Lethielleux, 1898', A + 'commentariusinq00knabgoog', 'OCR sem correção, inteiro. Corte pelos títulos correntes «Ioan. N, v».')
# Maldonado: fronteiras pelos títulos correntes «In Ioan. cap. N» (vistos no OCR); em Jo 18–20 ele é brevíssimo e os títulos se embaralham: ficam juntos
if len(sys.argv) == 1 or 'maldonado' in sys.argv[1:]:
    M = 'maldonado_1617_djvu.txt'
    B = [103700, 109923, 110730, 112823, 115261, 118156, 124476, 126699, 129748, 131162, 132767, 135170, 137181, 138623, 140796, 143627, 145353, 146819, 149480, 154480]
    L = T.linhas(M)
    por = {}
    for k, c in enumerate(list(range(1, 19)) + [21]):
        a, b = B[k] - 1, B[k + 1]
        if c == 18:
            for d in (18, 19, 20):
                por[d] = [(f'[linhas {a + 1}–{b} de {M}; Jo 18–20 juntos]\n' + '\n'.join(L[a:b]), 'Jo 18–20 juntos (comentário brevíssimo)')]
        else:
            por[c] = [(f'[linhas {max(B[0], a - 39)}–{b + 30} de {M}; fronteiras aproximadas]\n' + '\n'.join(L[max(B[0] - 1, a - 40):b + 30]), 'o capítulo (fronteiras aproximadas, com folga)')]
    T.gravar('maldonado-in-ioannem', 'João Maldonado SJ (1533–1583)', 'Commentarii in quatuor Evangelistas: in Ioannem', por, 'Commentarii in quatuor Euangelistas, 1617',
             A + 'bub_gb_nSMSpMvOeZAC', 'OCR sem correção, duas colunas, fraco: conferir na imagem. Corte pelos títulos correntes «In Ioan. cap. N».')
um('dionisio', [('dionisio_opera12_djvu.txt', 29900, 72336, C.CAPS, r'^.{0,12}ENARRAT\S+ +\S{2} +C\S{1,3} +' + N + r'[.,]? +JOA')], 'dionisio-enarratio-in-ioannem', 'Dionísio Cartuxo (1402–1471)',
   'Enarratio in Evangelium secundum Ioannem', 'Opera omnia, t. 12, Montreuil, 1901', A + 'operaomniainunum12deni', 'OCR sem correção. Corte pelos títulos correntes «in cap. N Ioannis» e trigramas, com folga.')
um('hugo', [('hugo_t6_djvu.txt', 122254, 170551, C.CAPS, r'^.{0,30}[Ii]oan\S+[ ,.\']+C[ap]{1,2}\W+' + N + r'\W{0,8}\d{0,4}\W{0,3}$')], 'hugo-postilla-super-ioannem', 'Hugo de São Caro (c. 1200–1263)',
   'Postilla super Ioannem', 'Opera omnia, t. VI, ed. de 1645', A + 'bub_gb_e_Tiofu1pDcC', 'OCR sem correção, duas colunas: conferir na imagem. Corte pelos títulos correntes e trigramas.', folga=(60, 50))
um('alberto', [('alberto24_djvu.txt', 1432, 81919, C.CAPS, r'^.{0,30}(?:CAPUT|[CG]\S{1,2}[.,]) +' + N + r'\b')], 'alberto-magno-in-ioannem', 'Santo Alberto Magno (c. 1200–1280)',
   'Enarrationes in Ioannem', 'Opera omnia, ed. Borgnet, t. 24 (Paris, Vivès, 1899)', A + 'operaomniaexedit24albe', 'OCR sem correção. Corte pelos títulos correntes «cap. N-v» e trigramas.')
um('glosa', [('glossa_1603_05_djvu.txt', 140510, 178900, C.CAPS, r'^.{0,6}C ?A ?P[VU]?T?\.? *' + N + r'\W{0,6}$')], 'glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)',
   'Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Ioannem', 'Veneza, 1603, t. V', A + 'bibliorumsacroru05strauoft',
   'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem. Corte por trigramas da Vulgata e títulos CAPVT.', bonus=25, passo=40, folga=(60, 60))

# Toledo: dois volumes; fronteiras pelos títulos correntes «Capvt …» vistos no OCR (linha do 1.º título de cada capítulo)
if len(sys.argv) == 1 or 'toledo' in sys.argv[1:]:
    por = {}
    for nome, r, a, b in (('toledo_djvu.txt', {1: 366, 2: 13331, 3: 16058, 4: 22235, 5: 27395, 6: 33424, 7: 41807, 8: 46535, 9: 51928, 10: 53429, 11: 57648, 12: 61595}, 366, 66300),
                          ('toledo2_djvu.txt', {13: 66, 14: 5310, 15: 9100, 16: 13649, 17: 20381, 18: 24625, 19: 28858, 20: 33312, 21: 36470}, 66, 37600)):
        for c, v in T.trechos(nome, {c: i - 1 for c, i in r.items()}, b, folga=(60, 30), A=a - 1, cobre='o capítulo (fronteiras aproximadas)', nota_linha='; fronteiras aproximadas').items():
            por[c] = v
    T.gravar('toledo-commentarii-in-ioannem', 'Francisco de Toledo SJ (1532–1596)', 'In sacrosanctum Ioannis Evangelium commentarii', por, 'ed. de 1603 (Jo 1–12) e de 1589 (13–21)',
             A + 'bub_gb_n__8M6ddmKEC', 'OCR sem correção. Caps. 13–21 de ' + A + 'bub_gb_tzKZC15gaEsC (OCR pior). Corte pelos títulos correntes «Capvt …», com folga; as anotações são longas e citam outros capítulos.')

# Escoto Erígena: homilia e fragmentos do comentário (PL 122)
if len(sys.argv) == 1 or 'escoto' in sys.argv[1:]:
    L = T.linhas('pl122_djvu.txt')
    com = next(i for i in range(23500, 23650) if 'SECUNDUM JOANNEM' in ' '.join(L[i].split()))
    T.gravar('escoto-erigena-homilia-in-prologum', 'João Escoto Erígena (séc. IX)', 'Homilia in prologum Evangelii secundum Ioannem', {1: [('\n'.join(L[22590:com]), 'Jo 1,1-14')]},
             'PL 122, 283–296 (colunas de memória: conferir)', A + 'patrologiaecursu122mign', 'OCR sem correção, duas colunas.')
    r = T.segmentar(L, com, 26848, 20, [1, 3, 4, 6])
    print('escoto', {c: r[c] + 1 for c in r})
    T.gravar('escoto-erigena-commentarius-in-ioannem', 'João Escoto Erígena (séc. IX)', 'Commentarius in Evangelium secundum Ioannem (fragmentos)', T.trechos('pl122_djvu.txt', r, 26848, cobre='os fragmentos do capítulo'),
             'PL 122', A + 'patrologiaecursu122mign', 'OCR sem correção, duas colunas. Restam só fragmentos (Jo 1; 3–4; 6).')
