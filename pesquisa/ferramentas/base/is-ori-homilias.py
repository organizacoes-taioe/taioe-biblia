"""Orígenes, nove homilias sobre Isaías na tradução latina de Jerônimo (Corpus Corporum 7172, em cache): cada homilia inteira.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-ori-homilias.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')
linhas = C.cc_linhas(7172)
titulos = [i for i, l in enumerate(linhas) if re.match(r'\s*HOMILIA (PRIMA|SECUNDA|TERTIA|QUARTA|QUINTA|SEXTA|SEPTIMA|OCTAVA|NONA)\.', l)]
assert len(titulos) == 9
homs = [C.cortar(linhas, a, b) for a, b in zip(titulos, titulos[1:] + [len(linhas)])]
CAPS = {1: [6], 2: [7], 3: [4, 11], 4: [6], 5: [6], 6: [6], 7: [8], 8: [10], 9: [6, 7]}
por = {}
for n, h in enumerate(homs, 1):
    for c in CAPS[n]:
        por.setdefault(c, []).append((n, h))
for c, hs in por.items():
    corpo = '\n\n'.join(f'[Homilia {n}]\n\n{h}' for n, h in hs)
    nums = ', '.join(str(n) for n, _ in hs)
    C.gravar(c, 'origenes-homiliae-in-isaiam', 'Orígenes, Homiliae in Isaiam (tradução de São Jerônimo)',
             G.campos('Orígenes (c. 185–c. 253); tradução latina de São Jerônimo', 'Homiliae in visiones Isaiae', f'Is {c} (homilia {nums})',
                      C.edicao_pl(24, corpo), C.cc_url(7172), f'homilia(s) {nums} inteira(s)', 'la'), corpo,
             'O texto cita pela Vulgata antiga/LXX latina. As homilias 3 (4,1 e 11,1-3) e 9 (6,8–7,11) passam de um capítulo. Cf. GCS 33 (Baehrens).')
C.pista(41, 'gregos-origenes', 'Orígenes, hom. 5 in Isaiam (PL 24, 921 ss.): parte de Is 41,2 («Quis suscitavit ab Oriente iustitiam»), mas trata da visão do cap. 6; texto no base do cap. 6.')
C.pista(1, 'gregos-origenes', 'Orígenes, fragmentos gregos sobre Isaías (PG 13, 217–220) e do comentário perdido (Pânfilo, Apologia): não procurados em OCR.')
C.gravar_extras('gregos-origenes')
C.finalizar()
G.registrar('is-ori-homilias.py', 'Orígenes, 9 homilias (latim de Jerônimo)', list(por), len(por))
print(sorted(por))
