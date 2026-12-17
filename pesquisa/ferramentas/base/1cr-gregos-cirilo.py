"""São Cirilo de Alexandria, Fragmenta in libros Regum (PG 69, 689–696): NÃO há fragmento de Paralipômenos (os 4 livros são Βιβλὸς Αʹ–Δʹ = 1–4 Reinos).

    python3 -I -X utf8 1cr-gregos-cirilo.py

Confere no PDF (mesmo cirilo-reg.pdf dos scripts de Samuel e Reis, cache/2samuel) que não há «Παραλειπ…» nem lema de 1 Cr; grava só as pistas (obras de Cirilo que citam passagens de 1 Cr: Oza, Ornã, Davi).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_gregos as G, _1cronicas_comum as C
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
C.pista(13, G_, 'Cirilo de Alexandria, De adoratione in spiritu et veritate (PG 68), livros sobre a arca e Oza (1 Cr 13; paralelo 2 Sm 6); In Lucam: não varridos.')
C.pista(21, G_, 'Cirilo de Alexandria, Comm. in Isaiam e In Lucam: o anjo exterminador e a eira de Ornã (1 Cr 21); não varridos (indicação de memória, a conferir).')
C.pista(22, G_, 'Cirilo de Alexandria, Glaphyra in Exodum e De adoratione: Salomão, «varão pacífico», e o templo (1 Cr 22; 28); não varridos (indicação de memória, a conferir).')
C.pista(29, G_, 'Cirilo de Alexandria, Comm. in Ioh. e Thesaurus: a oração de Davi (1 Cr 29,14-15, «somos peregrinos»); não varridos (indicação de memória, a conferir).')
C.gravar_extras(G_)
C.finalizar()
G.registrar('1cr-gregos-cirilo', 'Cirilo de Alexandria, Fragmenta in libros Regum (PG 69): sem Paralipômenos', [], [], 'nenhum arquivo: a obra não cobre 1 Cr; só ausentes e pistas')
