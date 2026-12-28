"""Comentário corrido grego de Ezequiel: Teodoreto (PG 81, 807–1256; texto do khazarzar no cache), cortado pelos cabeçalhos ΚΕΦΑΛ.
(ordem hebraica = nossa) e, onde faltam no texto digital, pelos lemas.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-gregos-corridos.py [ver]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
G = importlib.import_module('ez-gregos-comum')

t = '\n'.join(G.do_cache('tobias/teodoreto-Interpretatio-in-Ezechielem.pdf.txt'))
# numerais que o texto digital estragou (ϛ perdido; Λʹ lido Μʹ)
for a, b in ((r'ΚΕΦΑΛΑΙΟΝ Ι (?=\S\.)', 'ΚΕΦΑΛΑΙΟΝ ΙϚ'), (r'ΚΕΦΑΛ\. Κ (?=\S\.)', 'ΚΕΦΑΛ. ΚϚ'), (r'ΚΕΦΑΛΑΙΟΝ Λ (?=\S\.)', 'ΚΕΦΑΛΑΙΟΝ ΛϚ'),
             (r'ΚΕΦΑΛΑΙΟΝ Μ(?=[\u0374ʹ]\.)', 'ΚΕΦΑΛΑΙΟΝ Λ')):
    t, k = re.subn(a, b, t, count=1)
    if not k:
        print('cabeçalho não achado', a)
# 40–42 vêm numa paráfrase só, sob o cabeçalho de 40
MANUAL = {41: 'Αὐτοῦ δὲ τοῦ νεὼ τὴν θύραν ἔφη', 42: 'Λέγει δὲ καὶ ἑτέρας ἐξέδρας ἑωρακέναι'}
segs = G.cortar_cab(t, MANUAL)
if 'ver' in sys.argv:
    for c, s in sorted(segs.items()):
        print(c, len(s), G.dominante(c, s), C.pontuar(s).get(c, 0), s[:90].replace('\n', ' '))
    sys.exit()
prob = []
for c, seg in sorted(segs.items()):
    d = G.dominante(c, seg)
    if d is None:
        prob.append(f'{c} sem medida')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    cs = G.colunas(seg, t, 81)
    nota = 'Corte pelos cabeçalhos ΚΕΦΑΛ. da edição (ordem hebraica, a nossa), por script.'
    if c in (40, 41, 42):
        nota += ' Os capítulos 40–42 vêm numa paráfrase contínua sob o cabeçalho de 40; o corte de 41 e 42 foi feito à mão.'
    if c == 1:
        nota += ' Abre com o prólogo.'
    C.gravar(c, 'teodoreto-in-ezechielem', 'Teodoreto de Cirro, Interpretatio in Ezechielem',
             G.campos('Teodoreto de Cirro (c. 393–c. 458)', 'Interpretatio in Ezechielem', G.passagem(c), f'PG 81, ~col. {cs}' if cs else 'PG 81, 807–1256',
                      G.fonte('Theodoretus of Cyrrhus_PG 80-84', 'Interpretatio in Ezechielem.pdf'), 'o que a obra traz sobre o capítulo, inteiro'), seg, nota)
faltam = [c for c in C.CAPS if c not in segs]
if faltam:
    prob.append(f'sem cabeçalho: {G.faixa(faltam)}')
C.finalizar()
G.registrar('ez-gregos-corridos.py', 'Teodoreto, In Ezechielem (PG 81)', list(segs), len(segs), '; '.join(prob))
print(len(segs), prob)
