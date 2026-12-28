"""Passagens: Didaqué (caps. 1, 7, 8) e citações de Mateus em Clemente, Ireneu, Justino, Atanásio, Basílio, os Gregórios,
Epifânio e Damasceno (textos gregos já no cache), por 4-gramas do grego de Mateus, descontados os paralelos de Lc e Mc.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-gregos-citacoes.py"""
import glob, importlib, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
import _marcos_comum as MC
import _lucas_comum as LC
G = importlib.import_module('mt-gregos-comum')
CA = os.path.join(C.RAIZ, 'cache')

# Didaqué
D = C.ler(os.path.join(CA, 'eclesiastico', 'didache-wikisource.txt'))
cap = {int(n): x.strip() for n, x in re.findall(r'===(\d+)===\s*(.*?)(?====\d+===|\[\[Κατηγορία|\{\{|\Z)', D, re.S)}
for mt, ds, v in ((5, (1,), 'Mt 5,38-48; 7,12'), (6, (8,), 'Mt 6,5.9-13.16'), (28, (7,), 'Mt 28,19')):
    C.gravar(mt, 'didaque-passagens', 'Didaqué (passagens)',
             G.campos('Didaqué (autor desconhecido, séc. I–II)', 'Doutrina dos Doze Apóstolos', f'Mt {mt} ({v})', 'texto grego da Wikisource', 'https://el.wikisource.org/wiki/Διδαχή_των_Δώδεκα_Αποστόλων', 'capítulos ' + ', '.join(map(str, ds)) + ' inteiros'),
             '\n\n'.join(f'**Did. {d}**\n\n{cap[d]}' for d in ds))

AUT = {'clem': ('Clemente de Alexandria / de Roma (conferir pela obra)', 'clemente'), 'iren': ('Santo Ireneu de Lião', 'ireneu'),
       'just': ('São Justino (e pseudo-Justino)', 'justino'), 'ath': ('Santo Atanásio de Alexandria (há obras atribuídas)', 'atanasio'),
       'bas': ('São Basílio Magno', 'basilio'), 'nissa': ('São Gregório de Nissa', 'nisseno'), 'nazianzo': ('São Gregório de Nazianzo', 'nazianzeno'),
       'epif': ('Santo Epifânio de Salamina', 'epifanio'), 'dam': ('São João Damasceno', 'damasceno')}
FORA = re.compile(r'synopsis|beatitudinibus|oratione-dominica|Fragmenta-in-Matthaeum|Sacra-parallela|Quis-dives')
arq = {}
for q in sorted(glob.glob(os.path.join(CA, '*', '*.pdf.txt'))):
    n = os.path.basename(q)[:-8]
    if n.split('-')[0] in AUT and not FORA.search(n):
        arq.setdefault(n, q)
achados, t0, lidos = {}, time.time(), []
for n, q in arq.items():
    if time.time() - t0 > 90:
        break
    lidos.append(n)
    w = ' '.join(G.limpar(C.ler(q))).split(' ')
    i = 0
    while i < len(w):
        j = ' '.join(w[i:i + 60])
        pt = C.pontuar(j)
        if pt and max(pt.values()) >= 4:
            c = max(pt, key=pt.get)
            seg = ' '.join(w[max(0, i - 40):i + 110])
            pm = C.pontuar(seg)
            outro = max(max(MC.pontuar(seg).values(), default=0), max(LC.pontuar(seg).values(), default=0))
            if pm.get(c, 0) >= 5 and pm[c] > outro:
                achados.setdefault((c, n.split('-')[0]), []).append((pm[c], n, seg))
                i += 110
                continue
        i += 30
por = {}
for (c, a), l in achados.items():
    l.sort(key=lambda x: -x[0])
    for p, n, seg in l[:8]:
        por.setdefault((c, a), []).append(f'**[{n.replace("-", " ")}; {p} sequências]**\n\n[…] {seg} […]')
    for p, n, seg in l[8:]:
        C.pista(c, 'gregos-citacoes', f'{AUT[a][0]}, {n.replace("-", " ")}: cita o capítulo (passou do teto).')
for (c, a), l in sorted(por.items()):
    C.gravar(c, f'{AUT[a][1]}-passagens', f'{AUT[a][0]}: passagens com o texto de Mt {c}',
             G.campos(AUT[a][0], 'várias (ver cada trecho)', f'Mt {c}', 'PG / edições do khazarzar (texto digitado)', C.KHAZARZAR, 'trechos de ~150 palavras em torno da citação'),
             '\n\n'.join(l), 'Achadas por script (frases do grego de Mateus): muitas só citam; conferir se comentam.')
for c in (19,):
    C.pista(c, 'gregos-citacoes', 'Clemente de Alexandria, Quis dives salvetur (cache: clem-alex-Quis-dives-salvetur): comenta o jovem rico pelo texto de Mc 10,17-31; fica para Marcos.')
C.pista(5, 'gregos-citacoes', 'Cramer, Catenae in Evang. Matthaei et Marci (archive.org catenaegraecorum01cramuoft): baixada, mas o OCR grego é ilegível; não cortada. Vale para os 28 capítulos.')
C.pista(6, 'gregos-citacoes', 'São Máximo Confessor, Expositio orationis dominicae (PG 90, 871–910): o khazarzar só tem o PG 91; não cortada.')
C.pista(1, 'gregos-citacoes', 'Teodoro de Heracleia, Apolinário de Laodiceia (fragmentos, ed. Reuss, TU 61): só pista (heterodoxos; não vai ao site). Vale para o livro todo.')
C.pista(1, 'gregos-citacoes', 'Pedro de Laodiceia, comentário a Mateus (ed. Heinrici, 1908): não procurado. São Basílio não tem série de homilias sobre Mateus.')
C.pista(1, 'gregos-citacoes', 'Opus imperfectum in Matthaeum (pseudo-Crisóstomo, PG 56, 611–946): só pista (autor ariano; não vai ao site).')
C.pista(1, 'gregos-citacoes', 'Pseudo-Atanásio, Synopsis scripturae sacrae (PG 28): resumo de Mateus; não cortada.')
C.gravar_extras('gregos-citacoes')
C.finalizar()
falta = [n for n in arq if n not in lidos]
caps = {c for c, a in por}
G.registrar('mt-gregos-citacoes.py', 'Passagens: Didaqué e Padres gregos', caps | {5, 6, 28}, len(por) + 3, f'{len(lidos)} de {len(arq)} textos varridos' + (f'; não varridos: {", ".join(falta[:30])}' if falta else ''))
print(len(lidos), len(arq), sorted({a for c, a in por}), len(por), time.time() - t0)
