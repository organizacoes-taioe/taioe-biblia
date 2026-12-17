"""Orígenes (e Hipólito), fragmentos sobre Paralipômenos: NÃO há obra conservada. O PDF dos «Fragmenta in libros Regnorum» (PG 12) só traz 1 Reinos (cirilo/origenes-frag-reg.pdf, cache/1samuel).

    python3 -I -X utf8 1cr-gregos-origenes.py

Confere no PDF que não há menção a Paralipômenos nem a lema de 1 Cr; Hipólito e as catenas não têm fragmento publicado em PG sobre Paralipômenos. Grava só ausentes e pistas.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_gregos as G, _1cronicas_comum as C

U = C.khazarzar_url('Origen_PG 11-17', 'Fragmenta in libros Regnorum.pdf')
G.garantir('http://web.archive.org/web/2024id_/' + U.replace('https://', 'http://'), 'origenes-frag-reg.pdf', minimo=500)
t = ' '.join(C.pdf_linhas('origenes-frag-reg.pdf'))
n = len(re.findall(r'Παραλει?π[οό]μ', t))
print('menções a Παραλειπομένων no PDF:', n)
G_ = 'gregos-origenes'
for cap in C.CAPS:
    C.ausente(cap, G_, f'Orígenes, Fragmenta in libros Regnorum (PG 12; só 1 Reinos): nada sobre Paralipômenos ({n} menções); Hipólito: nenhum fragmento publicado sobre Paralipômenos.')
C.pista(4, G_, 'Orígenes, Hom. in Num. e De principiis: citam Jabes (1 Cr 4,10)? não varridos; In Ioh. VI traz genealogias e nomes de Paralipômenos.')
C.pista(1, G_, 'Orígenes, Epistula ad Africanum (PG 11) e Hom. in Luc. 28: genealogias de Mateus e Lucas e Paralipômenos (1 Cr 1–3; 3,5 Natã); não varridos (indicação de memória, a conferir).')
C.pista(21, G_, 'Orígenes, Hom. in Num. 25 e In Ioh. XXVIII, 24: o recenseamento de Davi e o poder de Satanás (1 Cr 21,1 «Satanás levantou-se contra Israel»; paralelo 2 Sm 24,1); não varridos (indicação de memória, a conferir).')
C.pista(29, G_, 'Orígenes, De oratione e Hom. in Ier.: «somos peregrinos e forasteiros» (1 Cr 29,15) para a vida presente; não varridos (indicação de memória, a conferir).')
C.gravar_extras(G_)
C.finalizar()
G.registrar('1cr-gregos-origenes', 'Orígenes/Hipólito, Fragmenta in libros Regnorum (PG 12): sem Paralipômenos', [], [], 'nenhum arquivo: a obra não cobre 1 Cr; só ausentes e pistas')
