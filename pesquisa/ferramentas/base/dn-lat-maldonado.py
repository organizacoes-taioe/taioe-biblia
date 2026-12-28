"""João Maldonado SJ, Commentarii in Danielem (em Commentarii in prophetas IV, 1611; OCR do archive.org bub_gb_8j4zAlz1BPIC).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-maldonado.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
NOME = 'maldonado_bub_gb_8j4zAlz1BPIC_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_8j4zAlz1BPIC/bub_gb_8j4zAlz1BPIC_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
# linhas (1-based) dos títulos CAPVT ou do primeiro título corrido de cada capítulo
FIXOS = {1: 38398, 2: 38836, 3: 39747, 4: 40321, 5: 40844, 6: 41320, 7: 41981, 8: 42931, 9: 43574, 10: 44172, 11: 44576, 12: 45925,
         13: 46479, 14: 46846}
B = next((i for i in range(47000, len(L)) if re.match(r'^\W*INDEX', L[i])), len(L))
por = T.por_ocr(NOME, 38200, B, fixos={c: n - 1 for c, n in FIXOS.items()}, folga=(8, 4))
T.gravar('maldonado-in-danielem', 'João Maldonado SJ (1533–1583)', 'Commentarii in Danielem (Commentarii in prophetas IV)', por,
         '1611', 'https://archive.org/details/bub_gb_8j4zAlz1BPIC',
         'OCR sem correção. Corte pelos títulos CAPVT e de página. Comentário breve.', bordas=False)
print('maldonado fim', B + 1, len(L))
