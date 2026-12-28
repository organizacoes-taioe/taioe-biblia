"""Procópio de Gaza, epítome sobre Isaías (PG 87b), cortado pelos lemas da LXX.
PDF do khazarzar em cache/isaias/gregos/. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-gregos-procopio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')
C.pdf_texto('gregos/proc-Commentarii-in-Isaiam.pdf')
t = '\n'.join(G.do_cache('isaias/gregos/proc-Commentarii-in-Isaiam.pdf.txt')[1:])
# a edição traz «ΚΕΦΑΛ. Ν ʹ» no começo de cada capítulo (65: falta o Δʹ, cap. 4)
cab = [m.start() for m in re.finditer('ΚΕΦΑΛ', t)]
caps = [c for c in C.CAPS if c != 4]
assert len(cab) == len(caps), len(cab)
ini = dict(zip(caps, cab))
ini[1] = 0
segs = {c: (t[ini[c]:ini[caps[n + 1]] if n + 1 < len(caps) else len(t)].strip(), 1) for n, c in enumerate(caps)}
# o cap. Θʹ (9) do epítome abre em 8,23 (= Vulgata 9,1): o trecho vai também no cap. 8
m = re.search('Ὁ λαὸς ὁ πορευόμενος', segs[9][0])
extra = segs[9][0][:m.start()].strip() if m else None
font = G.fonte('Procopius of Gaza_PG 87a-87c', 'Commentarii in Isaiam.pdf')
COL = re.compile(r'(?<![\d.,])(1[89]\d\d|2[0-7]\d\d)(?![\d.,])')
prob, ult = [], '1817'
b64 = G.borda64(segs)
for c, (seg, v) in sorted(segs.items()):
    p = t.find(seg[:200])
    ant = COL.findall(t[:p]) if p > 0 else []
    cs = ([ant[-1]] if ant else ['1817']) + COL.findall(seg)
    nota = 'Corte nos títulos ΚΕΦΑΛ. da própria edição. Epítome/catena: junta opiniões de vários intérpretes, inclusive de condenados.'
    if c in (3, 5):
        nota += ' A própria PG 87/2 tem lacuna de 3,16 a 4,6 (conferido no OCR).'
    if c == 63 and b64:
        nota += ' ' + G.NOTA_63
    if c == 64 and b64:
        nota += ' ' + G.NOTA_64
    if c == 8 and extra:
        nota += ' Ao fim, o comentário ao v. 8,23 (= Vulgata 9,1), que a edição põe no começo do cap. 9.'
        seg += '\n\n[8,23, do começo do ΚΕΦΑΛ. Θʹ]\n\n' + extra
    if c == 9:
        nota += ' Abre com o comentário ao v. 8,23 (= Vulgata 9,1), que também está no cap. 8.'
    C.gravar(c, 'procopio-in-isaiam', 'Procópio de Gaza, Commentarii in Isaiam',
             G.campos('Procópio de Gaza (c. 465–c. 528)', 'Commentariorum in Isaiam epitome', f'Is {c}',
                      f'PG 87b, ~col. {min(map(int, cs))}–{max(map(int, cs))}', font, 'o capítulo inteiro'), seg, nota)
C.ausente(4, 'gregos-procopio', 'Procópio de Gaza: a própria PG 87/2 (conferida no OCR do archive.org) não tem de 3,16 a 4,6: o texto para em 3,12–15, com pontos de lacuna, e segue no ΚΕΦΑΛ. Εʹ.')
C.gravar_extras('gregos-procopio')
faltam = [c for c in C.CAPS if c not in segs]
if faltam:
    prob.append(f'sem lema: {G.faixa(faltam)}')
C.finalizar()
G.registrar('is-gregos-procopio.py', 'Procópio de Gaza, In Isaiam', list(segs), len(segs), '; '.join(prob))
print(len(segs), prob)
for c, (s, v) in sorted(segs.items()):
    p = C.pontuar(s)
    if not p or max(p, key=p.get) != c:
        print('!!', c, sorted(p.items(), key=lambda x: -x[1])[:3], len(s))
