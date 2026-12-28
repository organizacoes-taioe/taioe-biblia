"""Ricardo de São Vítor, In visionem Ezechielis (Corpus Corporum 11553, PL 196): o prólogo sobre a visão dos animais e rodas (Ez 1) e os vinte caps. sobre o templo (Ez 40–48).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-richard.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
L = C.cc_linhas(11553)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT (PRIMUM|[IVX]+)\b', l)]
assert len(ini) == 20, len(ini)
CAPS = [(40,)] * 12 + [(42,), (42,), (40,), (40, 41), (41, 42), (41, 42), (43,), (45, 48)]  # pelo argumento de cada capítulo
a = next(i for i, l in enumerate(L) if 'PROLOGUS.' in l)
por = {1: [(C.cortar(L, a, ini[0]), 'o prólogo: a visão dos animais e das rodas, à letra')]}
for n, i in enumerate(ini):
    t = C.cortar(L, i, ini[n + 1] if n + 1 < len(ini) else len(L))
    for c in CAPS[n]:
        por.setdefault(c, []).append((t, f'cap. {n + 1} de Ricardo'))
T.gravar('ricardo-in-visionem-ezechielis', 'Ricardo de São Vítor († 1173)', 'In visionem Ezechielis', por, 'PL 196', C.cc_url(11553),
         'Prólogo no 1; os vinte capítulos distribuídos pelo argumento (templo, altar, divisão da terra); um que junta dois vai nos dois.', bordas=False)
