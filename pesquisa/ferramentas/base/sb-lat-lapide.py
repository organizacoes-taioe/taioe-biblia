"""Cornélio a Lápide, Commentaria in librum Sapientiae (Vivès, t. VIII, 1868; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-lapide.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
ini = [43579, 49534, 54662, 58933, 63231, 66081, 69753, 77274, 81391, 83303, 85852, 88173, 90579, 93166, 96324, 98709, 101797, 103981, 106558]
# cap. 1 começa no Argumentum (prólogo do livro, linha 43579)
T.ocr('lapide_vives_t8_djvu.txt', 'lapide-commentaria-in-sapientiam', 'Cornélio a Lápide (1567–1637)', 'Commentaria in librum Sapientiae',
      {c: l for c, l in enumerate(ini, 1)}, 108470, 'Paris, Vivès, 1868, t. VIII', 'https://archive.org/details/commentariainscr08lapi',
      'Cortado pelos títulos CAPUT; o cap. 1 traz o Argumentum do livro. Arquivos longos.')
