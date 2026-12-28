"""Bento Pereira (Pererius) SJ, Commentariorum in Danielem prophetam libri XVI (ed. de 1588; OCR do archive.org bub_gb_-pb8X1__CtMC). Caps. 1–12 e Susana (13).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-pererius.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
NOME = 'pererius_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_-pb8X1__CtMC/bub_gb_-pb8X1__CtMC_djvu.txt', NOME, minimo=1000000)
por = T.por_ocr(NOME, 5094, 50190, titulo=None, passo=30, folga=(30, 20), caps=range(1, 13))
# Susana: o lema «Erat vir habitans in Babylone» (linha 47812) abre o cap. 13
T.acertar(por, NOME, {12: [(46133, 47800)], 13: [(47800, 50190)]})
T.gravar('pererius-in-danielem', 'Bento Pereira (Pererius) SJ (1535–1610)', 'Commentariorum in Danielem prophetam libri XVI', por,
         '1588', 'https://archive.org/details/bub_gb_-pb8X1__CtMC',
         'OCR sem correção. Os livros dele não seguem um por capítulo: corte só pelos trigramas da Vulgata (aproximado), com folga. Susana (13) pelo lema.', bordas=False)
C.ausente(14, 'lat', 'Pereira, In Danielem: não se achou comentário a Bel e o dragão no OCR (a obra vai até Susana).')
T.extras()
