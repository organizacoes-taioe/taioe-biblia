"""Cirilo de Alexandria sobre Lucas: os fragmentos gregos (khazarzar; ed. Mai / PG 72), cortados pelos ΚΕΦΑΛ. (= capítulos),
mais os do outro arquivo (ed. Sickenberger, com «ZU LK c, v»), o da Apresentação e o da Transfiguração.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-gregos-cirilo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
G = importlib.import_module('lc-gregos-comum')
AU = 'São Cirilo de Alexandria (c. 376–444)'
PASTA = 'Cyril of Alexandria_PG 68-77'
KH = os.path.join(C.CACHE, 'kh')


def txt(n):
    return '\n'.join(G.limpar(C.ler(os.path.join(KH, n + '.pdf.txt'))))


def gravar(por, arq, tit, obra, ed, pdf, nota, rot):
    prob = []
    for c, l in sorted(por.items()):
        corpo = '\n\n'.join(l)
        d = G.dominante(c, corpo)
        if d is None:
            prob.append(f'{c} sem medida')
        elif d is not True:
            prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
        C.gravar(c, arq, tit, G.campos(AU, obra, f'Lc {c}', ed, G.kh(PASTA, pdf), 'o que o texto traz sobre o capítulo'), corpo, nota)
    G.registrar(f'lc-gregos-cirilo.py {rot}', tit, list(por), len(por), '; '.join(prob))
    print(rot, sorted(por), prob)


t = '\n'.join(G.do_cache('tobias/cir-Commentarii-in-Lucam_.pdf.txt'))
ms = list(re.finditer(r'ΚΕΦ(?:ΑΛ)?(?:ΑΙΟΝ)?\.?\s+([^.\s]{1,6})\.', t))
assert len(ms) == 24, len(ms)
gravar({n: [t[0 if n == 1 else m.start():ms[n].start() if n < 24 else len(t)].strip()] for n, m in enumerate(ms, 1)},
       'cirilo-alex-in-lucam', 'São Cirilo de Alexandria, Commentarii in Lucam (fragmentos gregos)', 'Ἐξήγησις εἰς τὸ κατὰ Λουκᾶν (fragmentos de catenas)',
       'texto digitado do khazarzar; PG 72, 475 ss.', 'Commentarii in Lucam_.pdf',
       'São os restos gregos; as 156 homilias completas só em siríaco. As catenas misturam trechos de outros autores.', 'PG72')

t = txt('cir-Lucam')
ms = list(re.finditer(r'ZU LK (\d{1,2}), ?(\d+)', t))
por = {}
for i, m in enumerate(ms):
    por.setdefault(int(m.group(1)), []).append(t[m.start():ms[i + 1].start() if i + 1 < len(ms) else len(t)].strip())
gravar(por, 'cirilo-alex-in-lucam-sickenberger', 'São Cirilo de Alexandria, fragmentos sobre Lucas (outra edição)', 'Commentarii in Lucam (fragmentos)',
       'ed. crítica de fragmentos (texto digitado; «ZU LK c, v»)', 'Commentarii in Lucam.pdf', 'Capítulo pela referência do editor. Edição moderna: citação curta.', 'sickenberger')

gravar({2: [txt('cir-occursum')]}, 'cirilo-alex-in-occursum', 'São Cirilo de Alexandria, homilia sobre a Apresentação (Lc 2,22-38)', 'In occursum domini',
       'texto digitado do khazarzar', 'Commentarii in Lucam In occursum domini.pdf', 'A homilia inteira.', 'occursum')
gravar({9: [txt('cir-transfig')]}, 'cirilo-alex-in-transfigurationem', 'São Cirilo de Alexandria, sobre a Transfiguração (Lc 9,27-36)', 'In transfigurationem',
       'texto digitado do khazarzar', 'Commentarii in Lucam In transfigurationem.pdf', 'O texto inteiro.', 'transfig')
C.finalizar()
