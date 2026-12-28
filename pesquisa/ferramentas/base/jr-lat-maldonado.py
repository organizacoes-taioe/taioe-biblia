"""João Maldonado SJ, Commentarii in Ieremiam (em Commentarii in prophetas IV, 1611; OCR do archive.org bub_gb_8j4zAlz1BPIC).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-maldonado.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'maldonado_bub_gb_8j4zAlz1BPIC_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_8j4zAlz1BPIC/bub_gb_8j4zAlz1BPIC_djvu.txt', NOME, minimo=1000000)
# linhas (1-based) dos títulos CAPVT ou, onde o OCR os perdeu, do primeiro título corrido do capítulo
FIXOS = {1: 429, 2: 690, 3: 1225, 4: 1533, 5: 1861, 6: 2194, 7: 2561, 8: 2937, 9: 3194, 10: 3440, 11: 3744, 12: 4026, 13: 4289, 17: 5035,
         18: 5342, 20: 5706, 21: 5939, 22: 6108, 23: 6424, 24: 6828, 25: 6929, 26: 7306, 27: 7488, 28: 7624, 29: 7763, 30: 8037, 31: 8428,
         32: 9165, 33: 9474, 34: 9698, 35: 9897, 36: 10079, 37: 10287, 39: 10703, 41: 11029, 42: 11217, 43: 11424, 44: 11567, 45: 11872,
         46: 11966, 48: 12581, 49: 13407, 50: 14042, 51: 14614}
por = T.por_ocr(NOME, 428, 15483, fixos={c: n - 1 for c, n in FIXOS.items()}, folga=(10, 4))
T.gravar('maldonado-in-ieremiam', 'João Maldonado SJ (1533–1583)', 'Commentarii in Ieremiam (Commentarii in prophetas IV)', por,
         '1611', 'https://archive.org/details/bub_gb_8j4zAlz1BPIC',
         'OCR sem correção. Corte pelos títulos CAPVT; nos caps. 14–16, 19, 38, 40, 47 e 52 pelos trigramas da Vulgata. Comentário breve.', bordas=False)
