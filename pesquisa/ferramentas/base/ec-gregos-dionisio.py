"""Eclesiastes, grupo gregos: São Dionísio de Alexandria, Commentarius in principium Ecclesiastae (PG 10, 1577–1588), do OCR do archive.org (vol. 010).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-dionisio.py

Grava eclesiastes/<ccc>/base/dionisio-alex-comm-eccl.md."""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
URL = 'https://archive.org/details/PatrologiaGraeca (arquivo «Patrologia Graeca Vol. 010_djvu.txt»)'
p = C.baixar('https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20010_djvu.txt', 'pg010_djvu.txt', minimo=1000000, timeout=300)
L = C.ler(p).split('\n')
a = next(i for i, l in enumerate(L) if i > 100000 and l.startswith('ΤῊΝ ΑΡΧΗΝ ἘΚΚΛΗΣΙΑ'))
b = next(i for i, l in enumerate(L) if i > a and 'ἙΡΜΗΝΕΙ' in l)
grega = G.filtro_ocr()
por, c = {}, 1
for l in L[a:b]:
    m = re.match(r'\s*(?:\(\d+\)\s*)?ΚΕΦ\.\s*([ΒΓ])', l)
    if m:
        c = 'ΒΓ'.index(m.group(1)) + 2
    if grega(l) or re.match(r'\s*(?:\(\d+\)\s*)?(ΚΕΦ|Στιχ)', l):
        por.setdefault(c, []).append(l.strip())
por = {c: '\n'.join(v) for c, v in por.items()}
G.conferir(por, 200)
assert sorted(por) == [1, 2, 3]
for c, t in por.items():
    C.gravar(c, 'dionisio-alex-comm-eccl', 'São Dionísio de Alexandria, Comentário ao começo do Eclesiastes',
             G.campos('São Dionísio de Alexandria (†264/265)', 'Commentarius in principium Ecclesiastae (fragmentos)', f'Ecl {c}', 'PG 10, 1577–1588', URL,
                      'os fragmentos sobre este capítulo' + (' (vão até cerca de 3,11)' if c == 3 else '')), t,
             nota='OCR da PG 10 (grego com erros; conferir na imagem). Autoria dos fragmentos a conferir: vários coincidem com extratos da catena de Procópio.')
for c in range(4, 13):
    C.ausente(c, 'gregos-dionisio', 'São Dionísio de Alexandria: os fragmentos sobre o Eclesiastes (PG 10, 1577–1588) só cobrem o começo do livro (caps. 1–3).')
C.gravar_extras('gregos-dionisio'); C.finalizar()
G.registrar('ec-gregos-dionisio', 'Dionísio de Alexandria, fragmentos sobre o Eclesiastes (OCR PG 10)', por, len(por), 'OCR')
