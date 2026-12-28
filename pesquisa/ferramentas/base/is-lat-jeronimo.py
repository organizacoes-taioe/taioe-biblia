"""São Jerônimo, Commentaria in Isaiam, 18 livros (Corpus Corporum 7170, PL 24). Os livros V (histórico) e VI–VII (espiritual) tratam ambos de 13–23.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-jeronimo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
L = C.cc_linhas(7170)
marcas, livros = [], []
for i, l in enumerate(L):
    m = re.match(r'^\s+LIBER ([A-Z ]+)\.', l)
    if m:
        livros.append(i)
    m = re.match(r'^\s+Cap\.\s+([IVXL]+)\s*$', l)
    if m:
        c = C.romano(m.group(1))
        if c == 19 and marcas and marcas[-1][1] == 28:  # erro da edição: é o XXIX
            c = 29
        marcas.append((i, c))
# títulos que faltam: o começo é a linha com a chamada da nota «(Cap. N.--Vers. 1.)»
for i, l in enumerate(L):
    m = re.match(r'^\s+(\d+): \(Cap\. (VI|XIV|XVIII|LXVI)(,| |\.)?--?\s*Vers|^\s+(940): \(Cap\. XVIII, Vers', l)
    if m:
        n = m.group(1) or m.group(4)
        c = C.romano(m.group(2) or 'XVIII')
        j = next(k for k in range(i, -1, -1) if f'[{n}]' in L[k] and not re.match(r'^\s+\d+:', L[k]))
        if not any(cc == c and abs(k - j) < 60 for k, cc in marcas):
            marcas.append((j, c))
marcas.sort()
# o prefácio de cada livro vai com o 1.º capítulo dele; se o 1.º título vem longe (livros IV, X e XVI), o começo do livro
# continua o último capítulo do livro anterior
curtos = [b for b in livros if any(b < k <= b + 100 for k, _ in marcas)]
limites = sorted([x for x, _ in marcas] + curtos + [len(L)])
por = {}
for i, c in marcas:
    j = next(x for x in limites if x > i)
    liv = sum(1 for x in livros if x <= i)
    b = livros[liv - 1]
    ini = b if b in curtos and not any(b <= k < i for k, _ in marcas) else i
    rot = {5: 'livro V, sentido histórico', 6: 'livro VI, sentido espiritual', 7: 'livro VII, sentido espiritual'}.get(liv, f'livro {liv}')
    por.setdefault(c, []).append((f'===== {rot} =====\n\n' + C.cortar(L, ini, j), rot))
print(sorted(set(range(1, 67)) - set(por)))
T.gravar('jeronimo-commentaria-in-isaiam', 'São Jerônimo (c. 347–420)', 'Commentaria in Isaiam, libri XVIII', por, 'PL 24', C.cc_url(7170),
         'Cortado pelos títulos «Cap.» (VI, XIV, XVIII e LXVI pela chamada da nota). Nos caps. 13–23 há o sentido histórico (livro V) e o espiritual (livros VI–VII). O prefácio de cada livro vai com o 1.º capítulo dele. Os lemas trazem também a LXX em latim.')
