"""Rábano Mauro, Commentaria in Ezechielem (PL 110; OCR do archive.org patrologiaecursu0110mign).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-rabano.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
NOME = 'pl110_djvu.txt'
C.baixar('https://archive.org/download/patrologiaecursu0110mign/patrologiaecursu0110mign_djvu.txt', NOME, minimo=1000000)
# linhas (1-based) dos títulos CAPUT legíveis
FIXOS = {1: 36733, 2: 40310, 3: 41130, 4: 42978, 5: 43828, 6: 44208, 7: 44580, 8: 45375, 9: 46067, 10: 46692, 12: 47403, 13: 47744, 14: 48363,
         15: 48794, 16: 48988, 17: 51029, 18: 51528, 19: 52488, 20: 52673, 22: 54018, 23: 54467, 24: 55131, 26: 56188, 27: 56625, 28: 57672,
         29: 58445, 30: 59146, 31: 59752, 32: 60283, 33: 61137, 34: 61843, 35: 62429, 36: 62689, 37: 63306, 38: 63784, 42: 72036, 43: 72605,
         44: 73596, 45: 75195, 46: 76569, 47: 77311, 48: 78522}
L = T.linhas(NOME)
FIM = next(i for i in range(79000, 81297) if re.search(r'FINIS|EXPLICIT|TRACTATUS DE ANIMA', L[i])) if any(re.search(r'FINIS|EXPLICIT|TRACTATUS DE ANIMA', L[i]) for i in range(79000, 81297)) else 81260
por = T.por_ocr(NOME, 36720, FIM, fixos={c: n - 1 for c, n in FIXOS.items()}, titulo=T.CAP_RE, folga=(8, 8))
print('fim', FIM + 1)
T.gravar('rabano-commentaria-in-ezechielem', 'Rábano Mauro (c. 780–856)', 'Commentaria in Ezechielem, libri XX', por, 'PL 110', 'https://archive.org/details/patrologiaecursu0110mign',
         'OCR sem correção, duas colunas. Cortado pelos títulos CAPUT (11, 21, 25, 39–41 pelos trigramas da Vulgata). Compila sobretudo Jerônimo e Gregório.', bordas=False)
