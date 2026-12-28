"""Comentários a Marcos por OCR (archive.org): Alberto, Glosa com Lira, Hugo, Dionísio, Maldonado, Lápide, Knabenbauer.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-lat-ocr.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mc-lat-comum')
C = T.C
N = r'([IVXLYTivxlu1][IVXLYTivxlu1 ]{0,10})'
A = 'https://archive.org/details/'
FIM = r'\W{0,8}\d{0,4}\W{0,3}$'


def um(nome, a, b, tit, slug, autor, obra, edicao, fonte, nota, bonus=30, passo=20, folga=(30, 25)):
    r = T.segmentar(T.linhas(nome), a - 1, b, passo, C.CAPS, titulo=re.compile(tit) if tit else None, bonus=bonus)
    print(slug, {c: (r[c] + 1) for c in sorted(r)})
    T.gravar(slug, autor, obra, T.trechos(nome, r, b, folga=folga, A=a - 1, cobre='o capítulo (fronteiras aproximadas, com folga)', nota_linha='; fronteiras aproximadas'),
             edicao, fonte, nota, [f'sem corte: cap {c}' for c in C.CAPS if c not in r])


um('alberto21_djvu.txt', 38721, 88000, r'^.{0,30}(?:CAPUT|MAR\S{1,4} *,) +' + N + r'\b', 'alberto-magno-in-marcum', 'Santo Alberto Magno (c. 1200–1280)',
   'Enarrationes in Evangelium Marci', 'Opera omnia, ed. Borgnet, t. 21 (Paris, Vivès, 1894)', A + 'operaomniaexedit21albe', 'OCR sem correção. Corte pelos títulos CAPUT e correntes, e trigramas.', passo=30)
um('glossa_1603_05_djvu.txt', 68681, 95890, r'^.{0,6}C ?A ?P[VU]?T?\.? *' + N + r'\W{0,6}$', 'glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)',
   'Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Marcum', 'Veneza, 1603, t. V', A + 'bibliorumsacroru05strauoft',
   'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem. Corte por trigramas da Vulgata e títulos CAPVT.', bonus=25, passo=40, folga=(60, 60))
um('hugo_t6_djvu.txt', 40811, 58359, r'^.{0,30}[Mm]arcum\S*[ ,.\']+C[ap]{1,2}\W+' + N + FIM, 'hugo-postilla-super-marcum', 'Hugo de São Caro (c. 1200–1263)',
   'Postilla super Marcum', 'Opera omnia, t. VI, ed. de 1645', A + 'bub_gb_e_Tiofu1pDcC', 'OCR sem correção, duas colunas: conferir na imagem. Corte pelos títulos correntes e trigramas.', folga=(50, 40))
um('dionisio_opera11_djvu.txt', 36669, 40284, r'^.{0,12}[EK]NARRAT\S+ +\S{2} +C\S{1,3} +' + N + r'[.,]? +M', 'dionisio-enarratio-in-marcum', 'Dionísio Cartuxo (1402–1471)',
   'Enarratio in Evangelium secundum Marcum', 'Opera omnia, t. 11, Montreuil, 1900', A + 'operaomniainunum11deni', 'OCR sem correção. Muito breve. Corte pelos títulos correntes e trigramas.', passo=8, folga=(25, 20))
um('maldonado_1611_djvu.txt', 81500, 95400, r'^.{0,14}MARC\S*[ ,.]+\S{0,3} ?[APTF ]{0,3}\S{0,2} +' + N + FIM, 'maldonado-in-marcum', 'João Maldonado SJ (1533–1583)',
   'Commentarii in quatuor Evangelistas: in Marcum', 'Commentarii in quatuor euangelistas, 1611', A + 'bub_gb_xqgPNKSrcUAC',
   'OCR sem correção. Brevíssimo (remete a Mateus). Corte pelos títulos correntes «In Marci cap. N» e trigramas.', passo=10, folga=(20, 15))
um('lapide_commentariainscr15lapi_djvu.txt', 106348, 113300, r'^.{0,20}MARC\S+[ ,.;:]+[cCeG]\S{1,4} *' + N + FIM, 'lapide-commentaria-in-marcum', 'Cornélio a Lápide (1567–1637)',
   'Commentaria in Marcum', 'Paris, Vivès, t. XV', A + 'commentariainscr15lapi', 'OCR sem correção. Brevíssimo (remete a Mateus). Corte pelos títulos correntes e trigramas.', passo=8, folga=(20, 15))
um('knab_mc_djvu.txt', 1600, 28000, r'^.{0,8}M[Aa][Rr][Cc]\. +(\d{1,2}), *\d', 'knabenbauer-commentarius-in-marcum', 'Joseph Knabenbauer SJ (1839–1911)',
   'Commentarius in Evangelium secundum Marcum', 'Cursus Scripturae Sacrae, Paris, Lethielleux, 1894', A + 'commentariusinq01knabgoog', 'OCR sem correção, inteiro. Corte pelos títulos correntes «Marc. N, v».', folga=(40, 30))
