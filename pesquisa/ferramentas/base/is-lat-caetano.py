"""Caetano, In tria priora Isaiae capita (Opera omnia, t. III, 1639): o OCR é ilegível; só pistas.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-caetano.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
for cap, onde in ((1, 'antes da linha 133694'), (2, 'linhas ~133694–134600'), (3, 'linhas ~134600–137098 (título de página «In Esaiae Cap. III»)')):
    C.pista(cap, 'lat', f'Caetano, In Isaiam (só caps. 1–3): existe em archive.org/details/bub_gb_LVKd0w3rcfsC, no fim do tomo, depois do Eclesiastes; OCR ilegível, não cortado '
            f'(cache proverbios/caetano_opera_1639_djvu.txt, {onde}); ler nas imagens.')
T.extras()
T.registrar('In tria priora Isaiae capita (só pista: OCR ilegível)', 'Caetano', [], [], [])
