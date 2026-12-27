"""Beda, Allegorica expositio (cc 8455, PL 91): só os livros II–VI (o comentário).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-beda.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(8455)
acha = lambda rx: next(i for i, l in enumerate(L) if re.match(rx, l))
trechos, avisos = T.por_cabecalhos(L, acha(r'\s*LIBER SECUNDUS'), acha(r'\s*LIBER SEPTIMUS'))
T.gravar(8455, 'beda-expositio', 'São Beda', 'Allegorica expositio in Cantica canticorum', trechos, 91,
         notas='Ficaram de fora o livro I (contra Juliano de Eclano) e o VII (excertos de Gregório Magno).', avisos=avisos)
C.pista(1, 'lat-beda', 'Beda, In Cantica, livro I (contra Juliano, sobre a graça) e sumário dos capítulos: cc 8455, ' + C.cc_url(8455))
for c in C.CAPS:
    C.pista(c, 'lat-beda', 'Beda, In Cantica, livro VII: excertos de Gregório Magno sobre passagens do Cântico (não cortados), ' + C.cc_url(8455))
C.gravar_extras('lat-beda')
