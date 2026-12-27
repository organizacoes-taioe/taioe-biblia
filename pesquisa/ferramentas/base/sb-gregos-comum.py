"""Auxiliar dos scripts sb-gregos-* / sb-ori-* (Sabedoria). Importar com importlib (nome com hífen). Não se roda sozinho."""
import os, sys, re, json, glob, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _sabedoria_comum as C

RODAPE = C.RODAPE_KH
_FUNDO = set()


def norm(s):
    return re.findall(r'[α-ω]+', C.sem_acento(s).lower().replace('∆', 'δ').replace('µ', 'μ').replace('ς', 'σ'))


def limpo(t):
    out = []
    for l in t.replace('\f', '\n').split('\n'):
        s = l.replace('\xa0', ' ').strip()
        if not s or any(s.startswith(r) for r in RODAPE):
            continue
        out.append(s.replace('∆', 'Δ').replace('µ', 'μ'))
    return ' '.join(out)


def indice():
    """(4-gramas da Sb que não estão no resto da LXX) -> {caps}."""
    if not _FUNDO:
        C.pontuar('α β γ δ')
        pv = C.ler(C.baixar('', 'lxx_E-verse.csv', minimo=1000))
        cods = tuple({m for m in re.findall(r'「(\S+) \d+:\d+', pv) if m != 'Wis'})
        C._LXX.clear()
        for pal in C.lxx(cods, 1, 200).values():
            for k in range(len(pal) - 3):
                _FUNDO.add(tuple(pal[k:k + 4]))
        C._LXX.clear()
    return {g: c for g, c in C._IDXG.items() if g not in _FUNDO and len(c) <= 2}


# citações curtas e inconfundíveis: valem sozinhas
FRASES = [
    (1, 'κακοτεχνον ψυχην'), (1, 'πνευμα κυριου πεπληρωκεν την οικουμενην'), (1, 'αγιον γαρ πνευμα παιδειασ'), (1, 'θεοσ θανατον ουκ εποιησεν'),
    (2, 'ενεδρευσωμεν τον δικαιον'), (2, 'φθονω δε διαβολου'), (2, 'φθονω διαβολου θανατοσ'), (2, 'εικονα τησ ιδιασ αιδιοτητοσ'), (2, 'δουσ αυτω και τησ ιδιασ αιδιοτητοσ'), (2, 'εικονα τησ ιδιασ ιδιοτητοσ'), (2, 'επ αφθαρσια'),
    (3, 'δικαιων δε ψυχαι εν χειρι'), (3, 'χρυσον εν χωνευτηριω'),
    (4, 'πολια δε εστιν φρονησισ'), (4, 'πολια δε εστι φρονησισ'), (4, 'τελειωθεισ εν ολιγω'), (4, 'ευαρεστοσ θεω γενομενοσ'),
    (6, 'ελαχιστοσ συγγνωστοσ'), (6, 'δυνατοι δε δυνατωσ'), (6, 'πληθοσ σοφων σωτηρια'),
    (7, 'απαυγασμα γαρ εστι φωτοσ'), (7, 'απαυγασμα φωτοσ αιδιου'), (7, 'εσοπτρον ακηλιδωτον'), (7, 'ατμισ γαρ εστιν τησ'), (7, 'ατμισ γαρ εστι τησ'), (7, 'πνευμα νοερον αγιον'), (7, 'κινησεωσ κινητικωτερον'),
    (8, 'διατεινει δε απο περατοσ'), (8, 'σωματι αμιαντω'), (8, 'διοικει τα παντα χρηστωσ'), (8, 'διοικει παντα χρηστωσ'), (8, 'εαν δε και πολυπειριαν'),
    (9, 'φθαρτον γαρ σωμα βαρυνει'), (9, 'λογισμοι γαρ θνητων δειλοι'), (9, 'τισ γαρ ανθρωποσ γνωσεται βουλην'),
    (11, 'μετρω και αριθμω και σταθμω'), (11, 'δι ων τισ αμαρτανει'), (11, 'ελεεισ δε παντασ οτι παντα δυνασαι'), (11, 'φειδη δε παντων οτι σα'), (11, 'αγαπασ γαρ τα οντα παντα'),
    (12, 'αφθαρτον σου πνευμα'),
    (13, 'εκ γαρ μεγεθουσ καλλονησ'), (13, 'εκ γαρ μεγεθουσ και καλλονησ'), (13, 'ματαιοι μεν γαρ παντεσ'),
    (14, 'αρχη γαρ πορνειασ επινοια ειδωλων'), (14, 'ευλογηται γαρ ξυλον'), (14, 'αωρω γαρ πενθει'), (14, 'ακοινωνητον ονομα'),
    (16, 'ου γενεσεισ των καρπων'),
    (18, 'ησυχου γαρ σιγησ'), (18, 'ο παντοδυναμοσ σου λογοσ απ ουρανων'),
]


def regioes(t, idx, minimo=3, janela=30):
    """[(ini, fim, cap)] em caracteres do texto limpo."""
    P = []
    for m in re.finditer(r'\S+', t):
        for p in norm(m.group(0)):
            P.append((p, m.start(), m.end()))
    w = [p[0] for p in P]
    hits = [(i, idx[g]) for i in range(len(w) - 3) for g in (tuple(w[i:i + 4]),) if g in idx]
    out, cur = [], []
    for h in hits + [(10 ** 9, ())]:
        if cur and h[0] - cur[-1][0] > janela:
            cnt = {}
            for i, caps in cur:
                for k in caps:
                    cnt[k] = cnt.get(k, 0) + 1
            for k, v in cnt.items():
                if v >= minimo:
                    ii = [i for i, caps in cur if k in caps]
                    out.append((P[ii[0]][1], P[min(len(P) - 1, ii[-1] + 3)][2], k))
            cur = []
        cur.append(h)
    s = ' ' + ' '.join(w) + ' '
    for cap, fr in FRASES:
        k = s.find(' ' + fr)
        if k < 0:
            continue
        while k >= 0:
            i = s.count(' ', 0, k + 1) - 1
            out.append((P[i][1], P[min(len(P) - 1, i + fr.count(' '))][2], cap))
            k = s.find(' ' + fr, k + 1)
    return sorted(out)


def jan(t, a, b, w=600):
    i, j = max(0, a - w), min(len(t), b + w)
    k = max(t.rfind('. ', max(0, i - 250), a), t.rfind('· ', max(0, i - 250), a))
    ci = True
    if k >= i - 250 and k != -1:
        i, ci = k + 2, False
    m = [x for x in (t.find('. ', b + w - 100, b + w + 350), t.find('· ', b + w - 100, b + w + 350)) if x != -1]
    cf = True
    if m:
        j, cf = min(m) + 1, False
    return [i, j, i > 0 and ci, j < len(t) and cf, a]


def blocos(t, regs, w=600, funde=200):
    """{cap: [(pos, texto)]} com janelas fundidas."""
    por = {}
    for a, b, cap in regs:
        por.setdefault(cap, []).append(jan(t, a, b, w))
    out = {}
    for cap, js in por.items():
        js.sort()
        fund = []
        for x in js:
            if fund and x[0] <= fund[-1][1] + funde:
                if x[1] > fund[-1][1]:
                    fund[-1][1], fund[-1][3] = x[1], x[3]
            else:
                fund.append(list(x))
        for i, j, ci, cf, a in fund:
            orig = (i, j, ci, cf)
            p = C.pontuar(t[i:j])
            if p and p.get(cap, 0) < max(p.values()):  # outro capítulo pesa mais na janela: apertar
                for x, y, c2 in regs:
                    if c2 == cap and i <= x < j:
                        i, j, ci, cf = max(i, x - 90), min(j, y + 90), True, True
                        i = t.find(' ', i) + 1 if i > 0 else 0
                        j = t.rfind(' ', 0, j) if j < len(t) else j
                        if C.pontuar(t[i:j]).get(cap, 0) < max(C.pontuar(t[i:j]).values(), default=0):
                            i = t.rfind(' ', 0, x) + 1
                        break
                if j - i < 80 or (orig[1] - orig[0] >= 80 and not C.pontuar(t[i:j]) and C.pontuar(t[orig[0]:orig[1]]).get(cap)):
                    i, j, ci, cf = orig
            out.setdefault(cap, []).append((a, ('[…] ' if ci else '') + t[i:j].strip() + (' […]' if cf else '')))
    return out


def coluna(t, pos):
    ant = [m.group(0) for m in re.finditer(r'(?<![\d.])(\d{2})\.(\d{2,4})(?![\d.])', t[:pos]) if 6 <= int(m.group(1)) <= 161]
    return ant[-1] if ant else None


def campos(autor, obra, passagem, edicao, fonte, cobre, lingua='grc', oriental='sim'):
    return {'Autor': autor, 'Obra': obra, 'Passagem': passagem, 'Edição': edicao, 'Fonte': fonte, 'Cobre': cobre,
            'Oriental': oriental, 'Língua': lingua}


def registrar(script, obra, caps, arquivos, problemas='', grupo='gregos'):
    p = os.path.join(C.CACHE, 'relatorios', f'achados-{grupo}.json')
    d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': obra, 'caps': sorted(set(caps)), 'arquivos': arquivos, 'problemas': problemas})
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(C.CACHE, 'relatorios', 'progresso-gregos.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; caps {sorted(set(caps))}; {arquivos} arquivos. {problemas}\n')
