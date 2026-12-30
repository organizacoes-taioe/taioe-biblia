"""Passagens: citações do texto próprio de Marcos nos Padres gregos (textos já no cache), por 4-gramas do grego de Marcos,
acima de Mateus, Lucas e João.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-gregos-citacoes.py
"""
import glob, importlib, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C
import _joao_comum as JC
import _lucas_comum as LC
import _mateus_comum as MT
G = importlib.import_module('mc-gregos-comum')
CA = os.path.join(C.RAIZ, 'cache')

AUT = {'orig': ('Orígenes', 'origenes'), 'clem': ('Clemente de Alexandria / de Roma (conferir pela obra)', 'clemente'), 'iren': ('Santo Ireneu de Lião', 'ireneu'),
       'just': ('São Justino (e pseudo-Justino)', 'justino'), 'ath': ('Santo Atanásio de Alexandria (há obras atribuídas)', 'atanasio'),
       'bas': ('São Basílio Magno', 'basilio'), 'nissa': ('São Gregório de Nissa', 'nisseno'), 'nazianzo': ('São Gregório de Nazianzo', 'nazianzeno'),
       'epif': ('Santo Epifânio de Salamina', 'epifanio'), 'dam': ('São João Damasceno', 'damasceno'),
       'cirj': ('São Cirilo de Jerusalém', 'cirilo-jerusalem'), 'maximo': ('São Máximo Confessor (e florilégios atribuídos)', 'maximo-confessor')}
FORA = re.compile(r'Quis-dives|Marinum|synopsis|Fragmenta-in-Matthaeum|Fragmenta-in-Lucam|Sacra-parallela|Commentarii|In-Joannem|In-Matthaeum|PG91-10|Homiliae-in-Lucam|De-Lazaro|meretrice|peccatricem|Hypapante|Zacchaeo|ast-Homiliae')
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
            outro = max(max(M.pontuar(seg).values(), default=0) for M in (MT, LC, JC))
            if pm.get(c, 0) >= 4 and pm[c] > outro:
                achados.setdefault((c, n.split('-')[0]), []).append((pm[c], n, seg))
                i += 110
                continue
        i += 30
por = {}
for (c, a), l in achados.items():
    l.sort(key=lambda x: -x[0])
    teto = 8
    for p, n, seg in l[:teto]:
        por.setdefault((c, a), []).append(f'**[{n.replace("-", " ")}; {p} sequências]**\n\n[…] {seg} […]')
    for p, n, seg in l[teto:]:
        C.pista(c, 'gregos-citacoes', f'{AUT[a][0]}, {n.replace("-", " ")}: cita o capítulo (passou do teto).')
for (c, a), l in sorted(por.items()):
    C.gravar(c, f'{AUT[a][1]}-passagens', f'{AUT[a][0]}: passagens com o texto de Mc {c}',
             G.campos(AUT[a][0], 'várias (ver cada trecho)', f'Mc {c}', 'PG / edições do khazarzar (texto digitado)', C.KHAZARZAR, 'trechos de ~150 palavras em torno da citação'),
             '\n\n'.join(l), 'Achadas por script (frases do grego de Marcos): muitas só citam; conferir se comentam.')
C.pista(1, 'gregos-citacoes', 'Teodoro de Mopsuéstia, Apolinário: só pista (não vão ao site).')
C.pista(1, 'gregos-citacoes', 'Catena de Cramer t. I (Mt e Mc, com Vítor de Antioquia em grego): baixada (cache/mateus/cramer1.txt), OCR grego ilegível; Vítor foi cortado pelo latim de Poussines. Eutímio em grego (PG 129): idem.')
C.pista(1, 'gregos-citacoes', 'Crisóstomo não tem homilias sobre Marcos; na pasta dele no khazarzar não há sermão de perícope própria de Marcos (procurado por Marcum, surdus, Bethsaida, semen). Os das perícopes paralelas estão em Mateus.')
C.gravar_extras('gregos-citacoes')
C.finalizar()
falta = [n for n in arq if n not in lidos]
caps = {c for c, a in por}
G.registrar('mc-gregos-citacoes.py', 'Passagens: Padres gregos', caps, len(por), f'{len(lidos)} de {len(arq)} textos varridos' + (f'; não varridos: {", ".join(falta[:30])}' if falta else ''))
print(len(lidos), len(arq), sorted({a for c, a in por}), len(por), sorted(caps), time.time() - t0)
