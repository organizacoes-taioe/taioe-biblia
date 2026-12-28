"""Cornélio a Lápide, Commentaria in Ecclesiasticum (Vivès, t. IX e X, 1866-1868; OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-lapide.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C
tomos = {}
for nome, ident in (('lapide_commentariainscr09lapi_djvu.txt', 'commentariainscr09lapi'), ('lapide_commentariainscr10lapi_0_djvu.txt', 'commentariainscr10lapi_0')):
    C.baixar(f'https://archive.org/download/{ident}/{ident}_djvu.txt', nome, minimo=1000000)
    tomos[ident] = nome
A, B = tomos.values()
# começo de cada capítulo (linha do título CAPUT; 25, 30 e 50 pelo SYNOPSIS CAPITIS, sem título legível)
ini9 = [6885, 13150, 16610, 20965, 25603, 27715, 32516, 38962, 41386, 43594, 48846, 54577, 56843, 60272, 64395, 67985, 70710, 74326, 77967, 81397,
        83686, 86087, 88773, 91967, 100195]
ini10 = [101, 2754, 6967, 10221, 13040, 16984, 21820, 25371, 29549, 33268, 35999, 38661, 42102, 47534, 51831, 55226, 58192, 61895, 68922, 73041,
         75545, 77901, 81295, 84251, 86159, 88990]
tr = {}
for base, arq, ini, fim in ((1, A, ini9, 104254), (26, B, ini10, 91806)):
    for k, l in enumerate(ini):
        tr[base + k] = (arq, l, ini[k + 1] - 1 if k + 1 < len(ini) else fim)
T.ocr(A, 'lapide-commentaria-in-ecclesiasticum', 'Cornélio a Lápide (1567–1637)', 'Commentaria in Ecclesiasticum', tr,
      'Paris, Vivès, t. IX (caps. 1–25) e X (caps. 26–51), 1866–1868',
      'https://archive.org/details/commentariainscr09lapi e https://archive.org/details/commentariainscr10lapi_0',
      'Cortado pelos títulos CAPUT (25, 30 e 50 pelo SYNOPSIS CAPITIS). Arquivos longos; grego e hebraico saem ilegíveis no OCR. O prólogo geral não está nos arquivos.')
