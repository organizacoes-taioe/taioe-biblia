"""Padres gregos sobre perícopes de Mateus, já no cache do khazarzar: Cirilo de Alexandria (fragmentos), João Damasceno (fragmentos),
Gregório de Nissa (bem-aventuranças e Pai-Nosso) e Cirilo de Jerusalém (5.ª Mistagógica, o Pai-Nosso).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-gregos-padres.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
G = importlib.import_module('mt-gregos-comum')


def texto(n):
    return '\n'.join(G.do_cache('tobias/' + n + '.pdf.txt'))


def gravar(por, arq, tit, autor, obra, ed, font, cobre, nota, rot, medir=True):
    prob = []
    for c, partes in sorted(por.items()):
        corpo = '\n\n'.join(partes)
        d = G.dominante(c, corpo) if medir else True
        if d is None:
            prob.append(f'{c} sem medida')
        elif d is not True:
            prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
        C.gravar(c, arq, tit, G.campos(autor, obra, f'Mt {c}', ed, font, cobre), corpo, nota)
    G.registrar(f'mt-gregos-padres.py {rot}', tit, list(por), len(por), '; '.join(prob))
    print(rot, sorted(por), prob)


# Cirilo de Alexandria
t = texto('cir-Commentarii-in-Matthaeum')
ms = list(re.finditer(r'(?:(?<=\s)\d{1,3}\s+)?\bMt (\d{1,2}), (\d+)', t))
por = {}
for i, m in enumerate(ms):
    por.setdefault(int(m.group(1)), []).append(t[m.start():ms[i + 1].start() if i + 1 < len(ms) else len(t)].strip())
gravar(por, 'cirilo-alex-in-matthaeum', 'São Cirilo de Alexandria, Commentarii in Matthaeum (fragmentos)', 'São Cirilo de Alexandria (c. 376–444)',
       'Commentarii in Matthaeum (fragmentos de catenas)', 'ed. J. Reuss, TU 61 (1957), texto digitado; cf. PG 72, 365 ss.',
       G.kh('Cyril of Alexandria_PG 68-77', 'Commentarii in Matthaeum.pdf'), 'os fragmentos do capítulo, inteiros', 'Edição moderna: citação curta.', 'cirilo', medir=False)

# Damasceno
t = texto('dam-Fragmenta-in-Matthaeum')
ms = [m for m in re.finditer(r'«', t) if G.versiculo(t[m.end():m.end() + 300])]
por, ant = {}, None
cortes = []
for m in ms:
    cv = min(G.versiculo(t[m.end():m.end() + 300]))
    cortes.append((m.start(), cv[0]))
for i, (p, c) in enumerate(cortes):
    por.setdefault(c, []).append(t[p:cortes[i + 1][0] if i + 1 < len(cortes) else len(t)].strip())
gravar(por, 'damasceno-fragmenta-in-matthaeum', 'São João Damasceno, Fragmenta in Matthaeum (catena de Nicetas)', 'São João Damasceno (c. 675–749)',
       'Fragmenta in Matthaeum', 'PG 96, 1408 ss.', G.kh('John of Damascus_PG 94-96', 'Fragmenta in Matthaeum.pdf'), 'os fragmentos do capítulo',
       'Capítulo pelo versículo citado no começo de cada fragmento (por script).', 'damasceno', medir=False)

# Nissa
for n, c, arq, obra, ed in (('nissa-Orationes-viii-de-beatitudinibus', 5, 'gregorio-nissa-de-beatitudinibus', 'De beatitudinibus, orationes VIII (Mt 5,3-10)', 'PG 44, 1193–1302'),
                            ('nissa-De-oratione-dominica-orationes-v', 6, 'gregorio-nissa-de-oratione-dominica', 'De oratione dominica, orationes V (Mt 6,9-13)', 'PG 44, 1119–1194')):
    gravar({c: [texto(n)]}, arq, 'São Gregório de Nissa, ' + obra, 'São Gregório de Nissa (c. 335–c. 395)', obra, ed,
           G.kh('Gregory of Nyssa_PG 44-46', n.replace('nissa-', '').replace('-', ' ') + '.pdf'), 'a obra inteira', None, n.split('-')[-1], medir=False)

# Cirilo de Jerusalém
t = texto('cirj-Mystagogiae')
a = re.search(r'(?<![\d.])5\.11\s', t)
b = re.search(r'(?<![\d.])5\.19\s', t)
gravar({6: [t[a.start():b.start()].strip()]}, 'cirilo-jerusalem-mystagogia-5', 'São Cirilo de Jerusalém, Catequese mistagógica 5 (o Pai-Nosso)',
       'São Cirilo de Jerusalém (c. 315–386; a autoria das mistagógicas é discutida)', 'Catechesis mystagogica V (= Cat. 23), 11–18', 'PG 33, 1117–1124',
       G.kh('Cyrillus Hierosolymitanus_PG 33', 'Mystagogiae.pdf'), 'os parágrafos sobre o Pai-Nosso', None, 'cirilo-jer', medir=False)
# Orígenes, De oratione 18–30 (o Pai-Nosso)
t = '\n'.join(G.do_cache('esdras/orig-De-oratione.pdf.txt'))
a = re.search(r'(?<![\d.])18\.1\s', t)
b = re.search(r'(?<![\d.])31\.1\s', t)
gravar({6: [t[a.start():b.start()].strip()]}, 'origenes-de-oratione', 'Orígenes, De oratione 18–30 (o Pai-Nosso)', 'Orígenes (c. 185–c. 253)',
       'De oratione, caps. 18–30', 'GCS 3 (Koetschau, 1899), texto digitado; PG 11', G.kh('Origenes_PG 11-17', 'De oratione.pdf'),
       'a explicação do Pai-Nosso inteira', None, 'origenes-oratione', medir=False)
C.finalizar()
