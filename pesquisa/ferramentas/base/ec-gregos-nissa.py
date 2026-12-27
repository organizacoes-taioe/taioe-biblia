"""Eclesiastes, grupo gregos: São Gregório de Nissa, In Ecclesiasten homiliae (8 homilias, Ecl 1,1–3,13; khazarzar, texto já no cache de tobias).
Corte pelos lemas (ec-gregos-comum.ancoras).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-nissa.py

Grava eclesiastes/<ccc>/base/nissa-hom-eccl.md."""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
txt = unicodedata.normalize('NFC', '\n'.join(G.limpo(C.ler(os.path.join(C.RAIZ, 'cache', 'tobias', 'nissa-In-Ecclesiasten.pdf.txt')))))
URL = C.khazarzar_url('Gregory of Nyssa_PG 44-46', 'In Ecclesiasten.pdf')
por = G.cortar_por_ancoras(txt, G.ancoras(txt))
assert sorted(por) == [1, 2, 3], sorted(por)
G.conferir(por)
passagem = {1: 'Ecl 1 (homilias 1 e 2)', 2: 'Ecl 2 (homilias 2 a 5)', 3: 'Ecl 3,1–13 (homilias 6 a 8)'}
for c, t in por.items():
    C.gravar(c, 'nissa-hom-eccl', 'São Gregório de Nissa, Homilias sobre o Eclesiastes',
             G.campos('São Gregório de Nissa (c. 335–c. 395)', 'In Ecclesiasten homiliae', passagem[c], 'PG 44, 615–754; texto da ed. P. Alexander, GNO V (os números «5.NNN» são as páginas da GNO)', URL,
                      'vv. 1–13 (as homilias param em 3,13)' if c == 3 else 'o capítulo inteiro'), t,
             nota='Edição moderna (GNO): citação curta. Corte pelos lemas, aproximado em poucas frases.')
for c in range(4, 13):
    C.ausente(c, 'gregos-nissa', 'São Gregório de Nissa: as oito homilias sobre o Eclesiastes param em 3,13.')
C.gravar_extras('gregos-nissa'); C.finalizar()
G.registrar('ec-gregos-nissa', 'Gregório de Nissa, In Ecclesiasten homiliae 1–8', por, 3)
