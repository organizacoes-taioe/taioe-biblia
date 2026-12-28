"""São Jerônimo, Commentaria in Jeremiam, 6 livros, só até Jr 32 (Corpus Corporum 7171, PL 24).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-jeronimo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
L = C.cc_linhas(7171)
livros = [i for i, l in enumerate(L) if re.match(r'^\s+LIBER [A-Z]+\.', l)]
ini = {1: livros[0]}
# não há títulos: o começo é a linha com a chamada da nota «(Cap. N.--Vers. 1)»
for i, l in enumerate(L):
    m = re.match(r'^\s+(\d+): \(Cap\. ([IVXL]+)', l)
    if not m:
        continue
    n, c = m.group(1), C.romano(m.group(2))
    if n == '448':  # impresso «Cap. II», é o XII
        c = 12
    j = next(k for k in range(i, -1, -1) if f'[{n}]' in L[k] and not re.match(r'^\s+\d+:', L[k]))
    ini.setdefault(c, j)
print('sem', sorted(set(range(1, 33)) - set(ini)))
ks = sorted(ini)
assert [ini[c] for c in ks] == sorted(ini.values())
por = {}
for k, c in enumerate(ks):
    a, b = ini[c], ini[ks[k + 1]] if k + 1 < len(ks) else len(L)
    lv = [x for x in livros if a < x < b]
    liv = sum(1 for x in livros if x <= a)
    por[c] = [(C.cortar(L, a, b), f'o capítulo (livro {liv}' + (f'–{liv + len(lv)}' if lv else '') + ')')]
for c in range(33, 53):
    C.ausente(c, 'lat', 'São Jerônimo, In Hieremiam: o comentário para em Jr 32 (seis livros).')
T.gravar('jeronimo-commentaria-in-jeremiam', 'São Jerônimo (c. 347–420)', 'Commentaria in Jeremiam, libri VI', por, 'PL 24', C.cc_url(7171),
         'Cortado pelas chamadas das notas «(Cap. N.--Vers. 1)»; a fronteira pode cair poucas linhas depois do 1.º lema. O prefácio do livro I vai no 1; os dos outros livros ficam no fim do capítulo anterior. Os lemas trazem também a LXX em latim.')
T.extras()
