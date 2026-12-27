"""Rabano Mauro, Commentariorum in librum Sapientiae libri tres (PL 109, 671–762; OCR do archive.org, patrologiaecur109mign).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-rabano.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
C = T.C
ID = 'patrologiaecur109mign'
C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', f'pl109_{ID}.txt', minimo=1000000)
ini = [50494, 50954, 51274, 51554, 51814, 52054, 52394, 52914, 53514, 53814, 54054, 54594, 54994, 55354, 55854, 56074, 56474, 56734, 57114]
T.ocr(f'pl109_{ID}.txt', 'rabano-commentaria-in-sapientiam', 'Rabano Mauro (c. 780–856)', 'Commentariorum in librum Sapientiae libri tres',
      {c: l for c, l in enumerate(ini, 1)}, 57378, 'PL 109, 671–762', f'https://archive.org/details/{ID}',
      'Fronteiras pelas citações do texto (Rabano divide em três livros com capítulos próprios); folga de cerca de meia coluna. '
      'OCR ruim: conferir o original pela imagem. O cap. 1 traz o prólogo da obra.', folga=30)
