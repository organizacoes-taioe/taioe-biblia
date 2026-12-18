"""Procópio de Gaza: NÃO há comentário a Esdras na PG 87/1 (Commentarii in Octateuchum, Regum e Paralipomenon até o «MONITUM» dos Provérbios; a catena a Isaías é PG 87/2). Confere no OCR do archive.org
(patrologiaecurs267unkngoog, o mesmo de Samuel, Reis e Crônicas, cache/2samuel/proc_lat_djvu.txt) que não há «IN ESDRAM» e que o nome de Esdras aparece só em notas alheias; só ausentes e pistas.

    python3 -I -X utf8 esd-gregos-procopio.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

t = C.ler(os.path.join(C.RAIZ, 'cache', '2samuel', 'proc_lat_djvu.txt'))
n_tit = len(re.findall(r'(?im)^\s*(?:IN|COMMENTARII IN) (?:LIBRUM )?(?:PRIMUM |SECUNDUM )?(?:ESDRAM|ESDRAE)', t))
n_nome = len(re.findall(r'Esdr', t))
print('títulos «IN ESDRAM»:', n_tit, '; menções a Esdr…:', n_nome)
GR = 'gregos-procopio'
for cap in C.CAPS:
    C.ausente(cap, GR, f'Procópio de Gaza: sem comentário a Esdras na PG 87/1 (OCR do archive.org: {n_tit} títulos «In Esdram», {n_nome} menções soltas ao nome, em notas de outros livros).')
C.pista(1, GR, 'Procópio de Gaza, Commentarii in Isaiam (PG 87/2; khazarzar: Procopius of Gaza_PG 87a-87c/Commentarii in Isaiam.pdf): catena a Is 44,28–45,13, Ciro, o ungido e o edito de libertação; não varrido (a catena é quase toda de Teodoreto, Eusébio e Cirilo).')
C.pista(5, GR, 'Procópio de Gaza, catena a Isaías e a Ezequiel (Ez 1–?): os Profetas do retorno (Ageu e Zacarias) não têm comentário de Procópio na PG; ver a base de Ageu e Zacarias.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('esd-gregos-procopio', 'Procópio de Gaza (PG 87): sem comentário a Esdras', [], [], f'nenhum arquivo: não há comentário a Esdras ({n_tit} títulos, {n_nome} menções soltas); só ausentes e pistas')
