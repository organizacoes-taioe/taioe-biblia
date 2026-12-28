"""Santo Alberto Magno, Commentarii in Danielem (Opera omnia, ed. Borgnet, t. 18; OCR do archive.org balbertimagnirat0018albe).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-alberto.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
NOME = 'alberto18_djvu.txt'
C.baixar('https://archive.org/download/balbertimagnirat0018albe/balbertimagnirat0018albe_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^\W{0,4}(?:\d+\s+)?(?:IN\s+CAPUT|(?:COMMENTARIUS\s+IN\s+)?CAP\.?)\s+([IVXL]+)\s+DANIEL')
B = next((i for i in range(60000, len(L)) if re.match(r'^\W*INDEX', L[i])), len(L))
por = T.por_ocr(NOME, 49527, B, titulo=TIT, bonus=40, folga=(30, 15), passo=20)
T.gravar('alberto-magno-in-danielem', 'Santo Alberto Magno (c. 1200–1280)', 'Commentarii in Danielem', por,
         'Opera omnia, ed. Borgnet, t. 18, Paris, Vivès, 1893', 'https://archive.org/details/balbertimagnirat0018albe',
         'OCR sem correção. Corte pelos títulos de página «in cap. N Danielis» e pelos trigramas da Vulgata, com folga.', bordas=False)
print('alberto fim', B + 1, len(L))
