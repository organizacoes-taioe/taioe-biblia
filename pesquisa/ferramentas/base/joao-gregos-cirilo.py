"""Cirilo de Alexandria, In Ioannem (texto da ed. de Pusey no khazarzar; PG 73–74), cortado por capítulo pelos lemas (os versículos
citados fora das aspas), na ordem. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-gregos-cirilo.py [ver]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
G = importlib.import_module('joao-gregos-comum')

t = '\n'.join(G.do_cache('1reis6-10/gregos/Commentarii_in_Joannem.pdf.txt'))
# apaga (com espaços, para manter as posições) o que está entre aspas
limpo = re.sub(r'(?<!\S)"[^"]*(?:(?<=\s)"[^"]*)*?(?<=\S)"', lambda m: ' ' * len(m.group(0)) if len(m.group(0)) < 1500 else m.group(0), t)
idx = {}
for cv, p in C.lxx().items():
    for k in range(len(p) - 4):
        idx.setdefault(tuple(p[k:k + 5]), set()).add(cv)
P = []
for m in re.finditer(r'[^\s\d."·;,:]+(?:-\s+[^\s\d."·;,:]+)*', limpo):
    for w in C._norm_gr(re.sub(r'-\s+', '', m.group(0))):
        P.append((w, m.start()))
# trechos contínuos iguais a um versículo (>= 6 palavras)
hits, i = [], 0
while i < len(P) - 4:
    cvs = idx.get(tuple(w for w, _ in P[i:i + 5]))
    if not cvs or len(cvs) > 2:
        i += 1
        continue
    n = 1
    while i + n < len(P) - 4 and idx.get(tuple(w for w, _ in P[i + n:i + n + 5]), set()) & cvs:
        n += 1
    cv = min(cvs)
    if n >= 2:
        hits.append((P[i][1], cv[0] * 100 + cv[1], (n + 4) ** 2))
    i += n
# cadeia: subsequência não decrescente de maior peso
tot, ant = [], []
for j, (p, k, w) in enumerate(hits):
    b, a = 0, -1
    for q in range(j):
        if hits[q][1] <= k and tot[q] > b:
            b, a = tot[q], q
    tot.append(b + w)
    ant.append(a)
j = max(range(len(hits)), key=tot.__getitem__)
cad = []
while j >= 0:
    cad.append(hits[j])
    j = ant[j]
cad.reverse()
ini = {}
for p, k, w in cad:
    ini.setdefault(k // 100, (p, k % 100))
if 'ver' in sys.argv:
    print(len(hits), len(cad))
    for c in sorted(ini):
        p, v = ini[c]
        print(c, v, p, t[max(0, p - 150):p + 90].replace('\n', ' '))
    print([(k // 100, k % 100) for p, k, w in cad[::12]])
    sys.exit()
MANUAL = {}
pos = {c: MANUAL.get(c, p) for c, (p, v) in ini.items()}
pos[1] = 0
ordem = sorted(pos)
prob = []
for n, c in enumerate(ordem):
    a = pos[c]
    b = pos[ordem[n + 1]] if n + 1 < len(ordem) else len(t)
    a = t.rfind('\n', 0, a) + 1
    b = t.rfind('\n', 0, b) + 1 if n + 1 < len(ordem) else b
    seg = t[a:b].strip()
    d = G.dominante(c, seg)
    if d is None:
        prob.append(f'{c} sem medida')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    pg = re.findall(r'(?<![\d.])([1-3])\.(\d{1,3})(?![\d.])', seg)
    ed = 'ed. P. E. Pusey (Oxford, 1872), texto digitado; cf. PG 73–74' + (f'; Pusey {pg[0][0]}.{pg[0][1]}–{pg[-1][0]}.{pg[-1][1]}' if pg else '')
    nota = 'Corte pelos lemas, por script (aproximado nas bordas).'
    if c in (10, 11, 12):
        nota += ' Os livros VII–VIII (Jo 10,18–12,48) só restam em fragmentos.'
    C.gravar(c, 'cirilo-alex-in-joannem', 'São Cirilo de Alexandria, Commentarii in Joannem',
             G.campos('São Cirilo de Alexandria (c. 376–444)', 'Commentarii in Joannem (12 livros)', f'Jo {c}', ed,
                      G.kh('Cyril of Alexandria_PG 68-77', 'Commentarii in Joannem.pdf'), 'o que a obra traz sobre o capítulo, inteiro'), seg, nota)
C.finalizar()
falta = sorted(set(range(1, 22)) - set(ordem))
if falta:
    prob.append(f'sem lema: {G.faixa(falta)}')
G.registrar('joao-gregos-cirilo.py', 'Cirilo, In Joannem', ordem, len(ordem), '; '.join(prob))
print(prob, {c: (ini[c][1], len(open(f'pesquisa/joao/{c:03d}/base/cirilo-alex-in-joannem.md').read()) // 1000) for c in ordem})
