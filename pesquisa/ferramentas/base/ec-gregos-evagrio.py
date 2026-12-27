"""Eclesiastes, grupo gregos: Evágrio Pôntico, Scholia in Ecclesiasten (ed. Géhin, SC 397; khazarzar), pelos lemas «n.º cap, v». SÓ PISTA.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-evagrio.py

Grava eclesiastes/<ccc>/base/evagrio-scholia-eccl.md."""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
txt = '\n'.join(G.limpo(C.ler(os.path.join(C.RAIZ, 'cache', '2macabeus', 'evag-Scholia-in-Ecclesiasten.pdf.txt'))))
URL = C.khazarzar_url('Evagrius Ponticus_PG 40', 'Scholia in Ecclesiasten.pdf')
m = []
ult = 0
for x in re.finditer(r'(?<![\d.,])(\d{1,2})\s+(\d{1,2}), (\d{1,2})(?:\.[\d\-–]+)?\s', txt):
    n, c = int(x.group(1)), int(x.group(2))
    if ult < n <= ult + 6 and 1 <= c <= 12 and (not m or c >= m[-1][1]):
        m.append((x.start(), c, n)); ult = n
print(len(m), 'escólios; último', m[-1][1:])
por = {}
for i, (pos, c, n) in enumerate(m):
    fim = m[i + 1][0] if i + 1 < len(m) else len(txt)
    por.setdefault(c, []).append(txt[0 if i == 0 else pos:fim].strip())
por = {c: '\n\n'.join(v) for c, v in por.items()}
G.conferir(por)
for c, t in por.items():
    C.gravar(c, 'evagrio-scholia-eccl', 'Evágrio Pôntico, Escólios ao Eclesiastes',
             G.campos('Evágrio Pôntico (c. 345–399; condenado em 553)', 'Scholia in Ecclesiasten (fragmentos de catenas)', f'Ecl {c}', 'ed. P. Géhin, SC 397', URL, 'os escólios deste capítulo'), t,
             nota='Edição moderna: citação curta. Só pista.', uso='só pista (Evágrio Pôntico, condenado em 553; não vai ao site)')
for c in range(1, 13):
    if c not in por:
        C.ausente(c, 'gregos-evagrio', f'Evágrio Pôntico, *Scholia in Ecclesiasten*: nenhum escólio conservado sobre o cap. {c} no texto de Géhin (só pista de todo modo).')
C.gravar_extras('gregos-evagrio'); C.finalizar()
G.registrar('ec-gregos-evagrio', 'Evágrio, Scholia in Ecclesiasten (só pista)', por, len(por))
