"""Eclesiastes, grupo gregos: São Gregório Taumaturgo, Metaphrasis in Ecclesiasten (PG 10, 987–1018; khazarzar, texto já no cache de 2macabeus).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-taumaturgo.py

Grava eclesiastes/<ccc>/base/taumaturgo-metaphrasis.md."""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
p = os.path.join(C.RAIZ, 'cache', '2macabeus', 'taum-Metaphrasis-in-Ecclesiasten-Salamonis.pdf.txt')
txt = unicodedata.normalize('NFC', '\n'.join(G.limpo(C.ler(p))))
nf = lambda s: unicodedata.normalize('NFC', s)
URL = C.khazarzar_url('Gregorius Thaumaturgus_PG 10', 'Metaphrasis in Ecclesiasten Salamonis.pdf')
m = [x.start() for x in re.finditer(r'ΚΕΦΑΛ', txt)]
assert len(m) == 12, len(m)
ini = [0] + m[1:]
ini[6] = txt.find(nf('Μνήμη δὲ ἀγαθὴ'), m[6])
assert ini[6] > 0  # a ΚΕΦ. Ζʹ começa em 6,12
ini.append(len(txt))
por = {c: txt[ini[c - 1]:ini[c]].strip() for c in range(1, 13)}
G.conferir(por)
for c, t in por.items():
    C.gravar(c, 'taumaturgo-metaphrasis', 'São Gregório Taumaturgo, Paráfrase do Eclesiastes',
             G.campos('São Gregório Taumaturgo (c. 213–c. 270)', 'Metaphrasis in Ecclesiasten Salomonis', f'Ecl {c}', 'PG 10, 987–1018', URL, 'o capítulo inteiro (paráfrase)'), t,
             nota='Paráfrase contínua (algumas edições antigas a atribuem a Gregório Nazianzeno). Corte pelas marcas «ΚΕΦΑΛ.»; 6,12 ficou no cap. 6. Números soltos (989…) são colunas da PG.')
C.finalizar()
G.registrar('ec-gregos-taumaturgo', 'Gregório Taumaturgo, Metaphrasis in Ecclesiasten (PG 10)', por, 12)
