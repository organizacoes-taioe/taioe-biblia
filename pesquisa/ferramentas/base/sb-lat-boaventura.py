"""Commentarius in librum Sapientiae das Opera omnia de São Boaventura (Quaracchi, t. VI, 1893; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-boaventura.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
ini = [18914, 20604, 21664, 22596, 23479, 24590, 25607, 26912, 27946, 28676, 29603, 30634, 31743, 32460, 33652, 34432, 35620, 36275, 37232]
L = T.linhas('bonaventura_t6_djvu.txt')
fim = next(i for i in range(37500, 38400) if 'ExpLicrr' in L[i]) + 1
T.ocr('bonaventura_t6_djvu.txt', 'boaventura-commentarius-in-sapientiam', 'São Boaventura (atribuído)', 'Commentarius in librum Sapientiae',
      {c: l for c, l in enumerate(ini, 1)}, fim, 'Quaracchi, 1893, t. VI (Opera omnia); edição crítica antiga',
      'https://archive.org/details/doctorisseraphic06bona',
      'Autoria discutida (os próprios editores de Quaracchi discutem no prefácio; há manuscritos com outros nomes): citar como «atribuído». '
      'Texto e notas dos editores misturados no pé de cada página.')
