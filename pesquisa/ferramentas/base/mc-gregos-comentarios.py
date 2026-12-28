"""Comentários a Marcos inteiros: Teofilato (PG 123, grego), Eutímio (Matthaei t. 2, latim), Vítor de Antioquia (catena de Possinus, 1673,
latim), Clemente, Quis dives salvetur, e Eusébio, Quaestiones ad Marinum.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-gregos-comentarios.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C
G = importlib.import_module('mc-gregos-comum')
CA = os.path.join(C.RAIZ, 'cache')


def medir(c, seg, prob):
    d = G.dominante(c, seg)
    if d is None:
        prob.append(f'{c} sem medida')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')


# 1. Teofilato: linhas gregas da PG 123, cortadas pelos lemas
L = C.ler(os.path.join(CA, 'joao', 'pg123.txt')).split('\n')[30050:44193]
t = '\n'.join(l.strip() for l in L if len(re.findall(r'[α-ωἀ-ῼά-ώ]', l.lower())) > max(3, 2 * len(re.findall(r'[a-zA-Z]', l))))
ini = G.cadeia_lemas(t)
ini[1] = 0
o = sorted(ini, key=ini.get)
prob = []
for n, c in enumerate(o):
    a = t.rfind('\n', 0, ini[c]) + 1
    b = t.rfind('\n', 0, ini[o[n + 1]]) + 1 if n + 1 < len(o) else len(t)
    seg = t[a:b].strip()
    medir(c, seg, prob)
    C.gravar(c, 'teofilato-enarratio-in-marcum', 'Teofilato de Ocrida, Enarratio in Evangelium Marci',
             G.campos('Teofilato, arcebispo de Ocrida (c. 1050–c. 1126)', 'Ἑρμηνεία εἰς τὸ κατὰ Μᾶρκον Εὐαγγέλιον', f'Mc {c}', 'PG 123',
                      'https://archive.org/details/patrologicursus03migngoog', 'o capítulo, só o grego'), seg,
             'OCR grego não revisto; a tradução latina e as notas foram tiradas por script. Corte pelos lemas, aproximado nas bordas.')
G.registrar('mc-gregos-comentarios.py (teofilato)', 'Teofilato, in Marcum', o, len(o), '; '.join(prob))
print('teo', len(o), prob, {c: ((ini[o[n + 1]] if n + 1 < len(o) else len(t)) - ini[c]) // 1000 for n, c in enumerate(o)})


def latim(linhas):
    out = []
    for l in linhas:
        s = l.strip()
        pal = re.findall(r'[A-Za-zſ]+', s)
        if len(pal) < 3 and not s.endswith(('.', '-')):
            continue
        if len(re.findall(r'[^A-Za-zſ ,.;:\'\-?!()0-9&]', s)) > 2 or sum(len(p) <= 2 for p in pal) > len(pal) * 0.5:
            continue
        if sum(bool(re.search(r'(us|um|is|it|at|ur|unt|nt|em|am|ae|est|et|in|non|ad|que|quod|tur)$', p)) for p in pal) * 4 >= len(pal):
            out.append(s)
    return '\n'.join(out)


# 2. Eutímio (só latim): primeira linha de cada capítulo, pelos títulos correntes e pelos «Cap. n» do corpo (aproximado)
L = C.ler(os.path.join(CA, 'mateus', 'commentariusinqu02euth.txt')).split('\n')
INI = [700, 2785, 3367, 3912, 4832, 5750, 6514, 6890, 7445, 8400, 9330, 9800, 10600, 11117, 11530, 11840]
FIM = 12500
for c in range(1, 17):
    a, b = INI[c - 1], (INI[c] + 100 if c < 16 else FIM)
    C.gravar(c, 'eutimio-in-marcum', 'Eutímio Zigabeno, Commentarius in Marcum (versão latina)',
             G.campos('Eutímio Zigabeno (séc. XII); versão latina de J. Henten (séc. XVI)', 'Commentarius in quatuor Evangelia, t. II', f'Mc {c}', 'ed. C. F. Matthaei, Leipzig, 1792 (grego em PG 129)',
                      'https://archive.org/details/commentariusinqu02euth', 'as páginas latinas do capítulo', 'lat'), latim(L[a:b]),
             'OCR não revisto; o grego saiu ilegível. Bordas do capítulo aproximadas (há sobra do capítulo seguinte). Eutímio remete muitas vezes ao que disse em Mateus.')
G.registrar('mc-gregos-comentarios.py (eutimio)', 'Eutímio, in Marcum (latim)', range(1, 17), 16, 'bordas aproximadas; sem medida')

# 3. Vítor de Antioquia (Possinus): títulos correntes «S. MARCVM CAP. n»
L = C.ler(os.path.join(C.CACHE, 'CatenaMarkPossinus.txt')).split('\n')
ROM = {'I': 1, 'V': 5, 'X': 10}
ini, ant = {1: 2000}, 1
for i, l in enumerate(L):
    m = re.search(r'M.{1,3}[CG][VK].{0,3}M\s+CAP\s*[.,]?\s*([IVXLUl1i]{1,7})[.,\s]', l)
    if not m:
        continue
    r = m.group(1).upper().replace('U', 'II').replace('L', 'I').replace('1', 'I')
    if not re.fullmatch(r'X{0,1}(IX|IV|V?I{0,3})', r) or not r:
        continue
    n = C.romano(r)
    if ant < n <= ant + 2 and n <= 16:
        ini[n] = max(i - 60, 0)   # o título corrente vem na primeira página inteira do capítulo: recua-se meia página
        ant = n
# títulos que o OCR estragou, lidos à mão: caps. 11, 15 e 16; o apêndice («Spicilegium») começa na linha 32300
ini.update({2: 4620, 3: 6375, 11: 21600, 12: 22900, 15: 30550, 16: 31230})
fim = 32300
o = sorted(ini)
for n, c in enumerate(o):
    b = ini[o[n + 1]] + 120 if n + 1 < len(o) else fim
    C.gravar(c, 'vitor-de-antioquia-catena-in-marcum', 'Vítor de Antioquia e outros, Catena in Marcum (latim de Possinus)',
             G.campos('Vítor de Antioquia (séc. V/VI) e os outros autores da catena; versão latina de P. Poussines', 'Catena Graecorum patrum in evangelium secundum Marcum', f'Mc {c}',
                      'Roma, 1673', 'https://archive.org/details/CatenaMarkPossinus', 'as linhas latinas do capítulo', 'lat'), latim(L[ini[c]:b]),
             'A catena cita Vítor, Orígenes, Teofilato, Tito e outros (o nome vem antes de cada trecho). OCR não revisto, grego descartado; bordas aproximadas.')
falta = sorted(set(range(1, 17)) - set(o))
G.registrar('mc-gregos-comentarios.py (vitor)', 'Vítor de Antioquia, catena (latim)', o, len(o), 'bordas aproximadas' + (f'; sem título próprio (vão no anterior): {G.faixa(falta)}' if falta else ''))
print('vitor', {c: ini[c] for c in o}, fim, falta)

# 4. Clemente, Quis dives salvetur (inteiro, cap. 10)
t = '\n'.join(G.do_cache('tobias/clem-alex-Quis-dives-salvetur.pdf.txt')[1:])
C.gravar(10, 'clemente-quis-dives-salvetur', 'Clemente de Alexandria, Quis dives salvetur', G.campos('Clemente de Alexandria (c. 150–c. 215)', 'Quis dives salvetur', 'Mc 10,17-31', 'GCS 17 (Stählin), texto digitado; PG 9, 603 ss.',
         G.kh('Clemens Alexandrinus_PG 08-09', 'Quis dives salvetur.pdf'), 'a obra inteira'), t)
G.registrar('mc-gregos-comentarios.py (quis dives)', 'Clemente, Quis dives salvetur', [10], 1)

# 5. Eusébio, Ad Marinum (final de Marcos e ressurreição)
for k, (arq, tit) in enumerate((('eus-Marinum', 'Quaestiones evangelicae ad Marinum'), ('eus-Marinum-supl', 'Supplementa quaestionum ad Marinum'), ('eus-Marinum-min', 'Supplementa minora ad quaestiones ad Marinum'))):
    t = '\n'.join(G.limpar(C.ler(os.path.join(C.CACHE, arq + '.pdf.txt')))[1:])
    C.gravar(16, 'eusebio-ad-marinum' + ('', '-suplementos', '-suplementos-menores')[k], 'Eusébio de Cesareia, ' + tit,
             G.campos('Eusébio de Cesareia (c. 260–339)', tit, 'Mc 16 (e a ressurreição nos quatro Evangelhos)', 'PG 22, 937 ss.', G.kh('Eusebius Caesariensis_PG 19-24', tit + '.pdf'), 'o texto inteiro'), t,
             'A 1.ª questão a Marino trata do final de Marcos; as demais, da concordância dos relatos.')
G.registrar('mc-gregos-comentarios.py (eusebio)', 'Eusébio, Ad Marinum', [16], 3)
C.finalizar()
