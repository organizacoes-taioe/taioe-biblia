"""Eclesiastes, grupo gregos: Procópio de Gaza, Catena in Ecclesiasten (cód. Marc. gr. 22; khazarzar), pelos números «cap.versículo». O PDF vai de 1,1 a 4,6.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-procopio.py

Grava eclesiastes/<ccc>/base/procopio-catena-eccl.md."""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
txt = '\n'.join(C.pdf_linhas('procopio-catena-eccl.pdf'))
URL = C.khazarzar_url('Procopius of Gaza_PG 87a-87c', 'Catena in Ecclesiasten.pdf')
ini, marcas = {1: 0}, []
for m in re.finditer(r'(?<![\d.])([1-4])\.(\d{1,2})(?![\d])', txt):
    c = int(m.group(1))
    marcas.append((c, int(m.group(2))))
    if c == max(ini) + 1:
        ini[c] = m.start()
print('marcas:', marcas)
caps = sorted(ini)
por = {c: txt[ini[c]:ini.get(c + 1, len(txt))].strip() for c in caps}
G.conferir(por)
for c, t in por.items():
    C.gravar(c, 'procopio-catena-eccl', 'Procópio de Gaza, Catena sobre o Eclesiastes',
             G.campos('Procópio de Gaza (c. 465–528), compilador; extratos de Gregório de Nissa, Dionísio de Alexandria, Orígenes, Evágrio, Dídimo, Nilo e Olimpiodoro', 'Catena in Ecclesiasten (cód. Marc. gr. 22)', f'Ecl {c}',
                      'ed. S. Leanza (CCSG 4; a conferir)', URL, 'vv. 1–6 (o texto digital acaba em 4,6)' if c == 4 else 'o capítulo (extratos em cadeia)'), t,
             nota='Edição moderna: citação curta. Cada extrato traz o nome do autor entre chaves («{Διδύμου.}»). Os extratos de Evágrio são só pista (condenado em 553). A marca «{σξηολια αυξτορις νομινε ξαρεντ}» é «escólio sem nome de autor».')
C.finalizar()
G.registrar('ec-gregos-procopio', 'Procópio de Gaza, Catena in Ecclesiasten', por, len(por), 'o PDF acaba em Ecl 4,6')
