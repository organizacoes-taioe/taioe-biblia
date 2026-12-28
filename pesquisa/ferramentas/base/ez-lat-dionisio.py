"""Dionísio Cartuxo, Enarratio in Ezechielem (Opera omnia, t. 9; OCR do archive.org operaomniainunum09deni).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-dionisio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
NOME = 'dionisio_opera9_djvu.txt'
C.baixar('https://archive.org/download/operaomniainunum09deni/operaomniainunum09deni_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^.{0,8}ENARRAT\S+\s+I\S\s+C\S{1,3}\s+([IVXLl1 ]{1,9}?)[.,]?\s+EZ')
A = next(i for i, l in enumerate(L) if i > 44000 and 'EZECHIEL' in l) - 20
B = 80200  # «Enarratio in Ezechielem prophetam» (explicit), linha 80189
por = T.por_ocr(NOME, A, B, titulo=TIT, bonus=40, folga=(40, 15))
# cap. 5 pelas «Explanatio/Expositio capituli» vistas no OCR
L_ = T.linhas(NOME)
fim6 = next((i for i in range(47300, 49000) if 'CAP' in L_[i] and ' VII ' in ' '.join(L_[i].split()) + ' '), 47330)
T.acertar(por, NOME, {5: [(46807, 47095)], 6: [(47095, fim6)]})
T.gravar('dionisio-enarratio-in-ezechielem', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in Ezechielem prophetam', por,
         'Opera omnia, t. 9, Montreuil, 1900', 'https://archive.org/details/operaomniainunum09deni',
         'OCR sem correção. Corte pelos títulos de página «in cap. N Ezechielis» e pelos trigramas da Vulgata, com folga (o começo pode estar na página anterior).', bordas=False)
