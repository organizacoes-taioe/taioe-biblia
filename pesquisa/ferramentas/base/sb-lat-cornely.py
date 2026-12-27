"""Rudolf Cornely SJ, Commentarius in librum Sapientiae (Cursus Scripturae Sacrae, Paris 1910; OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-cornely.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
C = T.C
ID = 'commentariusinli0022rudo'
C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', 'cornely_1910_djvu.txt', minimo=1000000)
ini = [2590, 4850, 7400, 8880, 10690, 12730, 14690, 17590, 19500, 21410, 22960, 24560, 26520, 27950, 29490, 30710, 32620, 33850, 35450]
T.ocr('cornely_1910_djvu.txt', 'cornely-commentarius-in-sapientiam', 'Rudolf Cornely SJ (1830–1908)', 'Commentarius in librum Sapientiae (ed. F. Zorell)',
      {c: l for c, l in enumerate(ini, 1)}, 37183, 'Paris, Lethielleux, 1910 (Cursus Scripturae Sacrae)', f'https://archive.org/details/{ID}',
      'Comentário filológico com o grego e a Vulgata lado a lado (colunas misturadas no OCR). Domínio público. Folga de cerca de meia página.', folga=25)
