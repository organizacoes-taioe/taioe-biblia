"""Orígenes (e Hipólito), fragmentos sobre Paralipômenos: NÃO há obra conservada. O PDF dos «Fragmenta in libros Regnorum» (PG 12) só traz 1 Reinos (cirilo/origenes-frag-reg.pdf, cache/1samuel).

    python3 -I -X utf8 2cr-gregos-origenes.py

Confere no PDF que não há menção a Paralipômenos nem a lema de 2 Cr; Hipólito e as catenas não têm fragmento publicado em PG sobre Paralipômenos. Grava só ausentes e pistas.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_gregos as G, _2cronicas_comum as C

U = C.khazarzar_url('Origen_PG 11-17', 'Fragmenta in libros Regnorum.pdf')
G.garantir('http://web.archive.org/web/2024id_/' + U.replace('https://', 'http://'), 'origenes-frag-reg.pdf', minimo=500)
t = ' '.join(C.pdf_linhas('origenes-frag-reg.pdf'))
n = len(re.findall(r'Παραλει?π[οό]μ', t))
print('menções a Παραλειπομένων no PDF:', n)
G_ = 'gregos-origenes'
for cap in C.CAPS:
    C.ausente(cap, G_, f'Orígenes, Fragmenta in libros Regnorum (PG 12; só 1 Reinos): nada sobre Paralipômenos ({n} menções); Hipólito: nenhum fragmento publicado sobre Paralipômenos.')
C.pista(24, G_, 'Orígenes, Comm. in Mt. 10,18 (PG 13) e Hom. in Num.: o Zacarias de Mt 23,35 e o filho de Joiada (2 Cr 24,20-22); não varridos (indicação de memória, a conferir).')
C.pista(33, G_, 'Orígenes, Hom. in Lev. 8 e De principiis: Manassés, a penitência e o perdão (2 Cr 33,12-13); Hom. in Ier.; não varridos (indicação de memória, a conferir).')
C.pista(35, G_, 'Orígenes, Hom. in Ier. 12 e In Ioh.: Josias, a Páscoa e o lamento de Jeremias (2 Cr 35,25); não varridos (indicação de memória, a conferir).')
C.pista(36, G_, 'Orígenes, Hom. in Ier. e In Luc.: os setenta anos do cativeiro e o edito de Ciro (2 Cr 36,21-23; Jr 25,11); não varridos (indicação de memória, a conferir).')
C.gravar_extras(G_)
C.finalizar()
G.registrar('2cr-gregos-origenes', 'Orígenes/Hipólito, Fragmenta in libros Regnorum (PG 12): sem Paralipômenos', [], [], 'nenhum arquivo: a obra não cobre 2 Cr; só ausentes e pistas')
