"""Grandes comentários por OCR: Maldonado, Lápide, Knabenbauer, Dionísio, Hugo, Alberto e Glosa com Lira (archive.org, em pesquisa/cache/mateus).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-lat-ocr.py [obra ...]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mt-lat-comum')
C = T.C
N = r'([IVXLYTivxlu1][IVXLYTivxlu1 ]{0,10})'
A = 'https://archive.org/details/'


def um(chave, partes, slug, autor, obra, edicao, fonte, nota, bonus=30, passo=30, folga=(40, 30)):
    """partes: [(arquivo, linha inicial, linha final, caps, regex dos títulos correntes)]."""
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


um('maldonado', [('maldonado_1611_djvu.txt', 1530, 81500, C.CAPS, r'^.{0,14}MATTH\S*[ ,.]+\S{0,3} ?[APTF ]{0,3}\S{0,2} +' + N + r'\W{0,8}\d{0,4}\W{0,3}$')],
   'maldonado-in-matthaeum', 'João Maldonado SJ (1533–1583)', 'Commentarii in quatuor Evangelistas: in Matthaeum', 'Commentarii in quatuor euangelistas, 1611',
   A + 'bub_gb_xqgPNKSrcUAC', 'OCR sem correção, inteiro. Corte pelos títulos correntes «In Matth. cap. N» e trigramas, com folga.')
um('lapide', [('lapide_commentariainscr15lapi_djvu.txt', 9101, 106347, C.CAPS, r'^.{0,20}MATT\S+[ ,.;:]+[cCeG]\S{1,4} *' + N + r'\W{0,8}\d{0,4}\W{0,3}$')],
   'lapide-commentaria-in-matthaeum', 'Cornélio a Lápide (1567–1637)', 'Commentaria in Matthaeum', 'Paris, Vivès, t. XV',
   A + 'commentariainscr15lapi', 'OCR sem correção (grego e hebraico ilegíveis), inteiro. Corte pelos títulos correntes e trigramas, com folga. Arquivos longos: ler por lema.')
KT = r'^\W{0,4}(?:\d{1,4}\W{1,5})?MATTH\S{0,3} (\d{1,2}), *\d'
um('knabenbauer', [('knab_1922_0_djvu.txt', 4298, 35500, list(range(1, 14)), KT), ('knab_1922_1_djvu.txt', 230, 33636, list(range(14, 29)), KT)],
   'knabenbauer-commentarius-in-matthaeum', 'Joseph Knabenbauer SJ (1839–1911)', 'Commentarius in Evangelium secundum Matthaeum, 2 tomos',
   'Cursus Scripturae Sacrae, 3.ª ed. (1922)', A + 'MN41446ucmf_0', 'OCR de microfilme, sem correção, inteiro. Tomo II em ' + A + 'MN41446ucmf_1. Edição de 1922 (a 1.ª é de 1892–93). Corte pelos títulos correntes «Matth. N, v».')
um('dionisio', [('dionisio_opera11_djvu.txt', 1590, 36660, C.CAPS, r'^.{0,12}ENARRAT\S+ +\S{2} +C\S{1,3} +' + N + r'[.,]? +MAT')],
   'dionisio-enarratio-in-matthaeum', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in Evangelium secundum Matthaeum', 'Opera omnia, t. 11, Montreuil, 1900',
   A + 'operaomniainunum11deni', 'OCR sem correção. Corte pelos títulos correntes «in cap. N Matthaei» e trigramas, com folga.')
um('hugo', [('hugo_t6_djvu.txt', 681, 40800, C.CAPS, r'^.{0,30}[Mm]att\S+[ ,.\']+C[ap]{1,2}\W+' + N + r'\W{0,8}\d{0,4}\W{0,3}$')],
   'hugo-postilla-super-matthaeum', 'Hugo de São Caro (c. 1200–1263)', 'Postilla super Matthaeum', 'Opera omnia, t. VI, ed. de 1645',
   A + 'bub_gb_e_Tiofu1pDcC', 'OCR sem correção, duas colunas: conferir na imagem. Corte pelos títulos correntes e trigramas.', folga=(60, 50))
AT = r'^.{0,30}(?:CAPUT|CAP\.|MATT\S{1,8},) +' + N + r'\b'
um('alberto', [('alberto20_djvu.txt', 1223, 80965, list(range(1, 21)), AT), ('alberto21_djvu.txt', 280, 38700, list(range(21, 29)), AT)],
   'alberto-magno-in-matthaeum', 'Santo Alberto Magno (c. 1200–1280)', 'Enarrationes in Evangelium Matthaei', 'Opera omnia, ed. Borgnet, t. 20–21 (Paris, Vivès, 1893–94)',
   A + 'operaomniaexedit20albe', 'OCR sem correção. Os caps. 21–28 vêm do t. 21 (' + A + 'operaomniaexedit21albe). Corte pelos títulos CAPUT e correntes, e trigramas.')
um('glosa', [('glossa_1603_05_djvu.txt', 4255, 68680, C.CAPS, r'^.{0,6}C ?A ?P[VU]?T?\.? *' + N + r'\W{0,6}$')],
   'glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)', 'Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Matthaeum', 'Veneza, 1603, t. V',
   A + 'bibliorumsacroru05strauoft', 'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem. Corte por trigramas da Vulgata e títulos CAPVT.',
   bonus=25, passo=40, folga=(60, 60))
