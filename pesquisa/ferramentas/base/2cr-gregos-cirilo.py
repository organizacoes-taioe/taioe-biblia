"""São Cirilo de Alexandria, Fragmenta in libros Regum (PG 69, 689–696): NÃO há fragmento de Paralipômenos (os 4 livros são Βιβλὸς Αʹ–Δʹ = 1–4 Reinos).

    python3 -I -X utf8 2cr-gregos-cirilo.py

Confere no PDF (mesmo cirilo-reg.pdf dos scripts de Samuel e Reis, cache/2samuel) que não há «Παραλειπ…» nem lema de 2 Cr; grava só as pistas (obras de Cirilo que citam passagens de 2 Cr: Oza, Ornã, Davi).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_gregos as G, _2cronicas_comum as C
import urllib.parse as up

PASTA, ARQ = 'Cyril of Alexandria_PG 68-77', 'Fragmenta in libros Regum.pdf'
WBU = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/' + up.quote(ARQ)
G.garantir(WBU, 'cirilo-reg.pdf', minimo=500)
t = ' '.join(C.pdf_linhas('cirilo-reg.pdf'))
assert 'ΒΙΒΛΟΣ ∆' in t.replace('Δ', '∆') or 'ΒΙΒΛΟΣ Δ' in t
n = len(re.findall(r'Παραλει?π[οό]μ', t))
print('menções a Παραλειπομένων no PDF:', n)
G_ = 'gregos-cirilo'
for cap in C.CAPS:
    C.ausente(cap, G_, f'Cirilo de Alexandria, Fragmenta in libros Regum (PG 69, 689–696; só 1–4 Reinos): sem fragmento de Paralipômenos ({n} menções no PDF, nenhuma comentada).')
C.pista(24, G_, 'Cirilo de Alexandria, In Lucam (hom.) e In Zachariam (PG 72): o Zacarias filho de Joiada morto entre o templo e o altar (2 Cr 24,20-22; Mt 23,35; Lc 11,51); não varridos (indicação de memória, a conferir).')
C.pista(26, G_, 'Cirilo de Alexandria, Glaphyra in Leviticum e In Isaiam (PG 70, sobre Is 6,1): Ozias e a lepra por usurpar o incenso (2 Cr 26,16-21); não varridos (indicação de memória, a conferir).')
C.pista(32, G_, 'Cirilo de Alexandria, Comm. in Isaiam (PG 70, Is 36–39): Ezequias, Senaqueribe e a doença (2 Cr 32; paralelo 2 Rs 18–20); não varrido (indicação de memória, a conferir).')
C.pista(33, G_, 'Cirilo de Alexandria, In Lucam hom. 106 / Hom. pasch.: Manassés convertido (2 Cr 33,12-13; a Oração de Manassés); não varridos (indicação de memória, a conferir).')
C.gravar_extras(G_)
C.finalizar()
G.registrar('2cr-gregos-cirilo', 'Cirilo de Alexandria, Fragmenta in libros Regum (PG 69): sem Paralipômenos', [], [], 'nenhum arquivo: a obra não cobre 2 Cr; só ausentes e pistas')
