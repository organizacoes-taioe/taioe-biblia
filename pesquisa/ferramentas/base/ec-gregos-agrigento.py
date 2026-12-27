"""Eclesiastes, grupo gregos: São Gregório de Agrigento, Explanatio super Ecclesiasten (PG 98, 741–1181), do OCR do archive.org (item «PatrologiaGraeca»,
vol. 098). O OCR mistura o latim (ilegível) e as notas: ficam só as linhas gregas (palavras acentuadas e conhecidas de outros textos gregos).
Corte pelos lemas (ec-gregos-comum.ancoras), com o começo de cinco capítulos posto à mão.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-agrigento.py

Grava eclesiastes/<ccc>/base/gregorio-agrigento-comm-eccl.md."""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
nf = lambda s: unicodedata.normalize('NFC', s)
URL = 'https://archive.org/details/PatrologiaGraeca (arquivo «Patrologia Graeca Vol. 098_djvu.txt»)'
p = C.baixar('https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20098_djvu.txt', 'pg098_djvu.txt', minimo=1000000, timeout=300)
L = C.ler(p).split('\n')
a = next(i for i, l in enumerate(L) if i > 50000 and l.startswith('ἘΞΉΓΗΣΙΣ ΕΠΣ ΤῸΝ ἘΚΚΛΗΣΙΑΣΤΗΝ'))
b = next(i for i, l in enumerate(L) if i > a and l.startswith('ΒΕ ἘΤΆΑΤΕ'))

grega = G.filtro_ocr()
linhas = [l.strip() for l in L[a:b] if grega(l)]
txt = nf(re.sub(r'-\s*\n', '', '\n'.join(linhas)))
print(len(linhas), 'linhas gregas;', len(txt), 'caracteres')
cad = G.ancoras(txt)
pos = {}
for q, c, v, s in cad:
    pos.setdefault(c, q)


def achar(padrao, de, ate):
    m = re.search(padrao, txt[de:ate])
    assert m, padrao
    q = de + m.start()
    k = txt.rfind('«', max(0, q - 60), q)
    return k if k >= 0 else q


forcar = {3: achar(r'Το[ῖἶ]ς\s+π[ᾶἃ]\w+\s+ὁ\s+\w*ρόνος', pos[3] - 3000, pos[3] + 500),
          6: achar(r'Ἔστ\w*\s+πονηρία', pos[6] - 6000, pos[6] + 500),
          9: achar(r'ὅτι\s+σύμπαν\s+τοῦτο\s+ἔδ', pos[8], len(txt)),
          10: achar(r'Μυ[ῖΐ]αι\s+θ', pos[10] - 8000, pos[10] + 500),
          12: achar(r'Καὶ\s+μνήσθητι\s+τοῦ', pos[11], len(txt))}
por = G.cortar_por_ancoras(txt, cad, forcar=forcar)
assert sorted(por) == list(range(1, 13)), sorted(por)
G.conferir(por, 230)
for c, t in por.items():
    C.gravar(c, 'gregorio-agrigento-comm-eccl', 'São Gregório de Agrigento, Explicação do Eclesiastes',
             G.campos('São Gregório de Agrigento (c. 559–c. 630)', 'Explanatio super Ecclesiasten (Ἐξήγησις εἰς τὸν Ἐκκλησιαστήν), em 10 livros', f'Ecl {c}', 'PG 98, 741–1181 (ed. S. A. Morcelli)', URL, 'o capítulo inteiro'), t,
             nota='OCR da PG 98 (grego legível, com erros: «χ» por «κ», acentos trocados; conferir na imagem antes de citar). Tiraram-se o latim e a maior parte das notas; podem ter caído linhas gregas curtas e ficado linhas de nota com grego. Corte aproximado pelos lemas.')
C.finalizar()
G.registrar('ec-gregos-agrigento', 'Gregório de Agrigento, Explanatio super Ecclesiasten (OCR PG 98)', por, 12, 'OCR: conferir na PG antes de citar')
