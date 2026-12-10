"""Orígenes, escólio grego sobre Rute («In Ruth», Selecta, PG 12, 989), por capítulo de Rute.

    python3 -I -X utf8 pesquisa/ferramentas/base/rt-gregos-origenes.py

Baixa UMA vez de https://khazarzar.skeptik.net/pgm/PG_Migne/Origenes_PG%2011-17/In%20Ruth.pdf (cache: origenes-in-ruth.pdf; ~1 KB de texto): um só escólio
de cadeia, sobre Rt 1,4 («o nome da segunda, Rute»): Rute como tipo das nações; como pôde uma moabita entrar na assembleia (Dt 23,4). Vai só a Rt 1.
Orígenes não escreveu comentário nem homilias a Rute que se conservem (as Homilias sobre Rute que se leem às vezes em catálogos não existem em grego nem em latim);
os outros lugares em que ele cita Rute (Homilias sobre Josué, Raab; sobre Mateus, Mt 1) pertencem aos latinos. Atribuição do escólio incerta (cadeia).
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

U = C.khazarzar_url('Origenes_PG 11-17', 'In Ruth.pdf')
C.baixar(U, 'origenes-in-ruth.pdf', minimo=300)
t = C.pdf_texto('origenes-in-ruth.pdf')
t = re.sub(r'Ερευνητικό έργο.*?ελεύθερη χρήση[^\n]*\n?', '', t, flags=re.S)
t = unicodedata.normalize('NFC', re.sub(r'\s+', ' ', t.replace('In Ruth', '', 1).replace('∆', 'Δ').replace('µ', 'μ')).strip())
t = re.sub(r'\s+\d{1,2}$', '', t)
assert 'Ῥοὺθ τύπον φέρει' in t, t[:200]
campos = {
    'Autor': 'Orígenes (c. 185–c. 253), escólio de cadeia',
    'Obra': 'Selecta in Ruth (In Ruth)',
    'Passagem': 'Rt 1,4 («E o nome da segunda, Rute»): Rute, tipo das nações; a moabita e Dt 23,4',
    'Edição': 'PG 12, 989',
    'Fonte': U,
    'Cobre': 'o escólio inteiro (um parágrafo)',
    'Oriental': 'sim',
    'Língua': 'grc',
}
nota = ('Texto grego da «Ψηφιακή Πατρολογία» (Univ. do Egeu, 2006; uso livre com a fonte indicada). Escólio de cadeia, atribuição a Orígenes incerta. O número «12.989» '
        'do PDF é coluna da PG. Orígenes é o único grego antigo com um fragmento sobre Rute em PG; não há homilias gregas.')
C.gravar(1, 'origenes-selecta-in-ruth', 'Orígenes, Selecta in Ruth', campos, '**[Orígenes, Selecta in Ruth (PG 12, 989)]**\n\n' + t.replace('12.989 ', '[col. 989] '), nota)
for cap in (2, 3, 4):
    C.ausente(cap, 'gregos-origenes', 'Orígenes (grego): o único escólio sobre Rute (PG 12, 989) é sobre Rt 1,4; nada deste capítulo. Homilias sobre Rute: não existem.')
print('1 arquivo')
C.gravar_extras('gregos-origenes')
C.finalizar()
