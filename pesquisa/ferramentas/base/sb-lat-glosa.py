"""Glosa ordinária, interlinear e Lira sobre a Sabedoria (Bibliorum sacrorum, Veneza 1603, t. III; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-glosa.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
ini = [277631, 278415, 279101, 279724, 280342, 281080, 281641, 282691, 283459, 283859, 284413, 285331, 286173, 286751, 287864, 288407, 289223, 289852, 290621]
T.ocr('glossa_1603_03_djvu.txt', 'glosa-ordinaria-lira', 'Glosa ordinária e Nicolau de Lira', 'Biblia cum Glossa ordinaria et Postilla (Sapientia)',
      {c: l for c, l in enumerate(ini, 1)}, 291380, 'Veneza, 1603, t. III', 'https://archive.org/details/bibliorumsacroru03strauoft',
      'Três colunas misturadas (texto, glosas e Lira); a Glosa desta edição atribui muito a Rabano. Folga de cerca de meia coluna.', folga=40)
