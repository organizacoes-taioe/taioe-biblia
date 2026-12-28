"""Eclesiástico, 2.ª leva: caps. 24 e 44–50 no cache grego, por 3-gramas exclusivos do livro (2 na mesma janela de 30 palavras), frases curtas e
menções a Sirac/Panaretos. Sem argumento só lista os candidatos (para leitura); com `gravar`, grava os aprovados (lista APROVADOS).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-gregos-lacunas.py [gravar]"""
import os, sys, re, glob, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
CAPS = [24, 44, 45, 46, 47, 48, 49, 50]
FRASES = {24: ['απο στοματοσ υψιστου εξηλθον', 'προ του αιωνοσ απ αρχησ εκτισε', 'οι εσθιοντεσ με ετι πεινασ', 'εν εκκλησια υψιστου', 'εγω μητηρ τησ αγαπησεωσ', 'ωσ κεδροσ ανυψωθην', 'ο κτισασ με κατεπαυσεν', 'το πνευμα μου υπερ μελι γλυκυ'],
          44: ['αινεσωμεν δη ανδρασ ενδοξουσ', 'ενωχ ευηρεστησε κυριω και μετετεθη', 'ενωχ ευηρεστησεν κυριω και μετετεθη', 'νωε ευρεθη τελειοσ δικαιοσ', 'εν καιρω οργησ εγενετο ανταλλαγμα', 'ουχ ευρεθη ομοιοσ αυτω', 'τα σωματα αυτων εν ειρηνη'],
          45: ['ηγαπημενον υπο θεου και ανθρωπων', 'εν πιστει και πραυτητι αυτου', 'ααρων υψωσεν', 'διαθηκην αιωνοσ', 'διαδημα χρυσουν επανω', 'εζηλωσαν αυτον εν τη ερημω'],
          46: ['μετα το υπνωσαι αυτον προεφητευσε', 'κραταιοσ εν πολεμω ιησουσ', 'εν χειρι αυτου ενεποδισθη ο ηλιοσ', 'ενεποδισεν ο ηλιοσ', 'απο γησ ανυψωσεν την φωνην αυτου'],
          47: ['ωσπερ στεαρ αφωρισμενον', 'εν λεουσιν επαιξεν', 'εδωκασ μωμον εν τη δοξη σου', 'ενεκλινασ τασ λαγονασ', 'εν παντι εργω αυτου εδωκεν εξομολογησιν'],
          48: ['ανεστη ηλιασ προφητησ ωσ πυρ', 'ο λογοσ αυτου ωσ λαμπασ', 'ο καταγραφεισ εν ελεγμοισ', 'εν κοιμησει επροφητευσε', 'επροφητευσεν το σωμα αυτου', 'διπλασια σημεια', 'παρεκαλεσεν τουσ πενθουντασ εν σιων', 'εν ζωη αυτου εποιησε τερατα'],
          49: ['μνημοσυνον ιωσια', 'πλην δαυιδ και εζεκιου', 'εκτισθη οιοσ ενωχ', 'ανελημφθη απο τησ γησ', 'τα οστα αυτου επεσκεπησαν', 'υπερ παν ζωον εν τη κτισει αδαμ'],
          50: ['σιμων ονιου', 'ωσ αστηρ εωθινοσ εν μεσω', 'ωσ ηλιοσ εκλαμπων επι ναον', 'ο λαοσ ο μωροσ ο κατοικων']}


def gramas3():
    pv = C.ler(C.baixar('', 'lxx_E-verse.csv', minimo=1000))
    cods = tuple({m for m in re.findall(r'「(\S+) \d+:\d+', pv) if m != 'Sir'})
    sir = {}
    C._LXX.clear()
    for (c, v), p in C.lxx().items():
        for k in range(len(p) - 2):
            sir.setdefault(tuple(p[k:k + 3]), set()).add(c)
    C._LXX.clear()
    fundo = set()
    for p in C.lxx(cods, 1, 200).values():
        for k in range(len(p) - 2):
            fundo.add(tuple(p[k:k + 3]))
    C._LXX.clear()
    nt = os.path.join(C.RAIZ, 'cache', 'morphgnt')
    for q in glob.glob(os.path.join(nt, '*.txt')):  # o Novo Testamento também fica fora
        w = G.norm(' '.join(l.split()[-4] for l in C.ler(q).split('\n') if len(l.split()) >= 7))
        fundo.update(tuple(w[k:k + 3]) for k in range(len(w) - 2))
    return {g: c for g, c in sir.items() if g not in fundo and len(c) == 1 and next(iter(c)) in CAPS}


def textos():
    arqs = {}
    for d in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*'))):
        for q in glob.glob(os.path.join(d, '*.pdf.txt')):
            arqs.setdefault(os.path.basename(q)[:-8], q)
    for n, q in sorted(arqs.items()):
        if 'ynopsis' not in n:
            yield n, G.limpo(C.ler(q))


def candidatos():
    idx, vistos = gramas3(), set()
    for n, t in textos():
        P = [(p, m.start(), m.end()) for m in re.finditer(r'\S+', t) for p in G.norm(m.group(0))]
        w = [p[0] for p in P]
        hits = [(i, next(iter(idx[g]))) for i in range(len(w) - 2) for g in (tuple(w[i:i + 3]),) if g in idx]
        achou = []
        for k, (i, c) in enumerate(hits):
            jun = [j for j, c2 in hits[k:k + 8] if c2 == c and j - i <= 30]
            if len({tuple(w[j:j + 3]) for j in jun}) >= 2:
                achou.append((i, jun[-1] + 2, c, '3g'))
        s = ' ' + ' '.join(w) + ' '
        for c, fs in FRASES.items():
            for fr in fs:
                k = s.find(' ' + fr)
                while k >= 0:
                    i = s.count(' ', 0, k + 1) - 1
                    achou.append((i, i + fr.count(' '), c, 'fr'))
                    k = s.find(' ' + fr, k + 1)
        for m in re.finditer(r'(?:Σ[ιί]ρ|Σε[ιί]ρ|Σ[ηή]ρ)[αά]χ|Παν[αά]ρετ[οό]ς Σοφ|Σοφ[ιί]α[ς]? (?:τοῦ )?Ἰησοῦ', t):
            i = next((x for x, p in enumerate(P) if p[1] >= m.start()), None)
            if i is not None:
                achou.append((i, i, 0, 'nome'))
        fim = {}
        for i, j, c, tipo in sorted(achou):
            if i - fim.get(c, -999) < 60:
                fim[c] = j
                continue
            fim[c] = j
            a, b = P[i][1], P[min(j, len(P) - 1)][2]
            ch = ' '.join(w[max(0, i - 3):j + 8])
            if ch in vistos:
                continue
            vistos.add(ch)
            yield c, tipo, n, a, b, t


# lidos um a um: (cap, arquivo, âncora sem acento, slug, autor, obra, versículo)
APROVADOS = [
    (24, 'nissa-De-instituto-Christiano', 'οι τρωγοντεσ με ετι', 'nisseno', 'São Gregório de Nissa (c. 335–395)', 'De instituto Christiano', '24,21'),
    (24, 'dam-Sacra-parallela-recensiones-secundum-alphabeti', 'το μνημοσυνον μου υπερ μελι γλυκυ', 'damasceno-sacra-parallela', 'São João Damasceno (atribuído): Sacra parallela (florilégio)', 'Sacra parallela', '24,20-22'),
    (46, 'maximo-PG91-9', 'τουτο φησιν ιησουσ ο του σειραχ', 'maximo', 'São Máximo Confessor (c. 580–662; obra do volume: conferir a atribuição)', 'PG 91, parte 9 do PDF', '46,4 (o dia prolongado por Josué)'),
    (49, 'sev-In-illud-Quando-ipsi-subiciet-omnia', 'πλην γαρ δαυιδ και εζεκιου', 'severiano', 'Severiano de Gábala (atribuído)', 'In illud: Quando ipsi subiciet omnia', '49,4'),
]


def posicoes(t):
    return [(p, m.start(), m.end()) for m in re.finditer(r'\S+', t) for p in G.norm(m.group(0))]


if __name__ == '__main__' and sys.argv[1:] != ['gravar']:
    for k, (c, tipo, n, a, b, t) in enumerate(candidatos()):
        print(f'#{k} {c} {tipo} {n} @{a} | {t[max(0, a - 110):b + 130]}')
elif __name__ == '__main__':
    tx = dict(textos())
    por = {}
    for cap, arq, anc, slug, autor, obra, v in APROVADOS:
        t = tx[arq]
        P = posicoes(t)
        s = ' ' + ' '.join(p[0] for p in P) + ' '
        k = s.find(' ' + anc)
        if k < 0:
            print('âncora não achada', arq, anc)
            continue
        i = s.count(' ', 0, k + 1) - 1
        a, b = P[i][1], P[i + anc.count(' ')][2]
        x, y = max(0, a - 600), min(len(t), b + 600)
        x, y = t.find(' ', x) + 1, t.rfind(' ', 0, y)
        por.setdefault((cap, slug, autor), []).append((obra, v, f'**[{obra}; Eclo {v}; arquivo {arq}]**\n\n[…] {t[x:y].strip()} […]'))
    arqs, caps = 0, set()
    for (cap, slug, autor), bl in sorted(por.items()):
        C.gravar(cap, f'{slug}-louvor-passagens', f'{autor}: passagens que citam Eclo {cap}',
                 G.campos(autor, '; '.join(b[0] for b in bl), f'Eclo {", ".join(b[1] for b in bl)}', 'PG (edição moderna em alguns textos: citação curta)',
                          'https://khazarzar.skeptik.net/pgm/PG_Migne/ (o arquivo de origem vem no bloco)', 'só o trecho que cita, com ~600 caracteres de cada lado'),
                 '\n\n'.join(b[2] for b in bl), nota='Achado por frase curta ou 3 palavras seguidas, lido à mão na 2.ª leva.')
        arqs += 1; caps.add(cap)
    C.finalizar()
    print(arqs, sorted(caps))
    G.registrar('eo-gregos-lacunas', 'Caps. 24 e 44–50: achados lidos um a um', caps, arqs, 'citações curtas')
