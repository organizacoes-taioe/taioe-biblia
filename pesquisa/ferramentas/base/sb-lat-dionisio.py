"""Dionísio Cartuxo, Enarratio in librum Sapientiae (1555; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-dionisio.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
ini = [33456, 33945, 34319, 34650, 34950, 35273, 35710, 36091, 36420, 36600, 37131, 37558, 37924, 38174, 38337, 38490, 38755, 38977, 39320]
T.ocr('dionisio_1555_sap_djvu.txt', 'dionisio-cartuxo-enarratio', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in librum Sapientiae',
      {c: l for c, l in enumerate(ini, 1)}, 39505, 'Colônia, 1555', 'https://archive.org/details/ARes21116',
      'Começos dos caps. 4, 5, 7, 9, 10, 16 e 19 estimados pelas citações do texto e cabeçalhos corridos (sem título legível: podem errar em até uma página); folga de cerca de meia página. OCR muito ruim.', folga=40)
