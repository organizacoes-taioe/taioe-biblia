"""Procópio de Gaza: NÃO há comentário a Neemias na PG 87/1 (Commentarii in Octateuchum, Regum e Paralipomenon até o «MONITUM» dos Provérbios; a catena a Isaías é PG 87/2). Confere no OCR do archive.org
(patrologiaecurs267unkngoog, o mesmo de Samuel, Reis e Crônicas, cache/2samuel/proc_lat_djvu.txt) que não há «IN NEHEMIAM» e que o nome de Neemias aparece só em notas alheias; só ausentes e pistas.

    python3 -I -X utf8 ne-gregos-procopio.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

t = C.ler(os.path.join(C.RAIZ, 'cache', '2samuel', 'proc_lat_djvu.txt'))
n_tit = len(re.findall(r'(?im)^\s*(?:IN|COMMENTARII IN) (?:LIBRUM )?(?:PRIMUM |SECUNDUM )?(?:NEHEMIAM|NEEMIAM|NEHEMIAE|ESDRAM|ESDRAE)', t))
n_nome = len(re.findall(r'Nehem|Neemi|Nehemiae', t))
print('títulos «IN NEHEMIAM»:', n_tit, '; menções a Nehem…:', n_nome)
GR = 'gregos-procopio'
for cap in C.CAPS:
    C.ausente(cap, GR, f'Procópio de Gaza: sem comentário a Neemias na PG 87/1 (OCR do archive.org: {n_tit} títulos «In Nehemiam», {n_nome} menções soltas ao nome, em notas de outros livros).')
C.pista(2, GR, 'Procópio de Gaza, Commentarii in Isaiam (PG 87/2; khazarzar: Procopius of Gaza_PG 87a-87c/Commentarii in Isaiam.pdf): catena a Is 58,12 («reedificador de muros») e Is 60,10; não varrido (a catena é quase toda de Teodoreto, Eusébio e Cirilo).')
C.gravar_extras(GR)
C.finalizar()
G.registrar('ne-gregos-procopio', 'Procópio de Gaza (PG 87): sem comentário a Neemias', [], [], f'nenhum arquivo: não há comentário a Neemias ({n_tit} títulos, {n_nome} menções soltas); só ausentes e pistas')
