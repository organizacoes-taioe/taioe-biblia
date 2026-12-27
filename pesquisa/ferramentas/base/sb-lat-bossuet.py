"""Bossuet, Liber Sapientiae com notas (Libri Salomonis, Veneza 1732; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-bossuet.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
ini = [22534, 22863, 23260, 23540, 23820, 24060, 24240, 24600, 24900, 25060, 25340, 25740, 26080, 26300, 26660, 26900, 27260, 27580, 28000]
T.ocr('bossuet_1732_djvu.txt', 'bossuet-liber-sapientiae', 'J.-B. Bossuet', 'Liber Sapientiae cum notis (Libri Salomonis)',
      {c: l for c, l in enumerate(ini, 1)}, 28410, 'Veneza, 1732', 'https://archive.org/details/bub_gb_nboTmYFdmqkC',
      'Fronteiras pelo texto da Vulgata (podem sobrar linhas do vizinho); o cap. 1 traz o prefácio ao livro.', folga=15)
