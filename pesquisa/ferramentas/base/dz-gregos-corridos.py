"""Os dois grandes comentários gregos aos doze (textos do khazarzar no cache): São Cirilo de Alexandria (PG 71–72) e Teodoreto
(PG 81). Teodoreto: pelos cabeçalhos ΚΕΦΑΛ. de cada livro. Cirilo (sem capítulos): pela sequência das citações da LXX dentro de
cada livro (o capítulo nunca recua). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-gregos-corridos.py teod|cir [ver]"""
import importlib, os, re, sys, unicodedata
U = lambda s: unicodedata.normalize('NFC', s)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
C = G.C
ROT = [('oseias', 'ΩΣΗ'), ('joel', 'ΙΩΗΛ'), ('amos', 'ΑΜΩΣ'), ('abdias', 'ΑΒ.ΙΟΥ'), ('jonas', 'ΙΩΝΑΝ'), ('miqueias', 'ΜΙΧΑΙΑΝ'), ('naum', 'ΝΑΟΥΜ'),
       ('habacuc', 'ΑΜΒΑΚΟΥΜ'), ('sofonias', 'ΣΟΦΟΝΙΑΝ'), ('ageu', 'ΑΓΓΑΙΟΝ'), ('zacarias', 'ΖΑΧΑΡΙΑΝ'), ('malaquias', 'ΜΑΛΑΧΙΑΝ')]
k = sys.argv[1]
ver = 'ver' in sys.argv
if k == 'teod':
    L = G.do_cache('tobias/teodoreto-Interpretatio-in-xii-prophetas-minores.pdf.txt')
    rx = r'ΕΡΜΗΝΕΙΑ[\s\S]{0,15}?ΤΟΝ\s+(?:ΠΡΟΦΗΤΗΝ\s+)?%s'
else:
    L = G.do_cache('esdras/cir-Commentarius-in-xii-prophetas-minores.pdf.txt')
    rx = r'ΠΡΟΦΗΤΗΝ\s*%s'
t = U('\n'.join(L))
ini = {}
de = 0
for p, nome in ROT:
    if k == 'teod':
        m = re.compile(rx % nome).search(t, de)
    else:  # o título do 1º tomo de cada livro
        m = re.compile(rx % nome).search(t, de)
        if not m and p == 'zacarias':
            m = re.compile('ΖΑΧΑΡΙΑΝ').search(t, de)
    if not m:
        raise SystemExit(f'sem título: {p}')
    ini[p] = max(0, t.rfind('\n', 0, m.start()))
    if k == 'teod' and p == 'malaquias':
        ini[p] = max(0, t.rfind('\n', 0, ini[p]))
    de = m.end()
ini['oseias'] = 0
segs = {p: t[ini[p]:ini[ROT[i + 1][0]] if i + 1 < len(ROT) else len(t)].strip() for i, (p, _) in enumerate(ROT)}
if k == 'teod':
    autor, obra, ed, arq = 'Teodoreto de Cirro (c. 393–c. 458)', 'Interpretatio in XII prophetas minores', 'PG 81, 1545–1988', 'teodoreto-in-xii-prophetas'
    font, vol, tit = G.fonte('Theodoretus of Cyrrhus_PG 80-84', 'Interpretatio in xii prophetas minores.pdf'), 81, 'Teodoreto de Cirro, Interpretatio in XII prophetas'
else:
    autor, obra, ed, arq = 'São Cirilo de Alexandria (c. 376–444)', 'Commentarius in XII prophetas minores', 'PG 71–72 (os números «1.n» do texto são da ed. de Pusey)', 'cirilo-in-xii-prophetas'
    font, vol, tit = G.fonte('Cyril of Alexandria_PG 68-77', 'Commentarius in xii prophetas minores.pdf'), 71, 'São Cirilo de Alexandria, In XII prophetas'
feitos, prob = [], []
for p, seg in segs.items():
    M = G.LIVROS[p]
    if max(M.CAPS) == 1:
        partes = {1: seg}
    elif k == 'teod':
        # o 2º «ΚΕΦ. Δ» de Amós é o ς (6) mal lido
        if p == 'amos':
            i = seg.index(U('Οὐαὶ τοῖς ἐξουθενοῦσι'))
            j = seg.rfind('ΚΕΦΑΛΑΙΟΝ', 0, i)
            seg = seg[:j] + 'ΚΕΦΑΛΑΙΟΝ ΣΤʹ' + seg[seg.index('ʹ', j) + 1:]
        partes = G.cortar_cab(seg)
    else:
        linhas = seg.split('\n')
        caps = G.por_dp(M, linhas)
        partes = {}
        for l, c in zip(linhas, caps):
            partes.setdefault(c, []).append(l)
        partes = {c: '\n'.join(v) for c, v in partes.items()}
    if k == 'teod':
        # bordas em que os capítulos da edição não são os nossos
        def mover(de_, para, ancora, antes):
            global partes
            s = partes[de_]
            m = re.search(U(ancora), s)
            if not m:
                prob.append(f'{G.SIGLA[p]}: âncora de {para} não achada')
                return
            i = max(s.rfind('. ', 0, m.start()) + 2, 0)
            partes[de_], x = (s[i:], s[:i]) if antes else (s[:i], s[i:])
            partes[para] = (partes.get(para, '') + '\n' + x) if antes else (x + '\n' + partes.get(para, ''))
        if p == 'joel':
            partes[4] = partes.pop(3)
            mover(2, 3, r'[Ἐἐ]κχεῶ ἀπὸ τοῦ', False)
        if p == 'zacarias':
            mover(1, 2, r'τέσσαρα κέρατα', False)
        if p == 'malaquias' and 4 in partes:
            partes[3] += '\n' + partes.pop(4)
    for c, s in sorted(partes.items()):
        if c > max(M.CAPS):
            prob.append(f'{G.SIGLA[p]}: capítulo {c} a mais')
            continue
        d = G.conferir(p, c, s)
        if d is not True:
            prob.append(f'{G.SIGLA[p]} {c}: {d}')
        if ver:
            print(p, c, len(s), d, s[:70].replace('\n', ' '))
            continue
        nota = ('Corte pelos cabeçalhos ΚΕΦΑΛ. da edição, por script.' if k == 'teod' else
                'A edição não divide em capítulos: corte por script pelas citações da LXX (APROXIMADO: o fim de um capítulo pode estar no começo do seguinte).')
        if c == 1:
            nota += ' Abre com o prólogo do livro.'
        if p == 'joel' and k == 'teod':
            nota += ' A edição numera três capítulos: o 3º é o nosso 4, e o nosso 3 foi separado do 2º à mão.'
        G.gravar(p, c, arq, tit, G.campos(autor, obra, G.passagem(p, c), ed, font, 'o que a obra traz sobre o capítulo, inteiro'), s, nota)
        feitos.append((p, c))
    falta = [c for c in M.CAPS if c not in partes]
    if falta:
        prob.append(f'{G.SIGLA[p]}: sem {falta}')
if not ver:
    G.finalizar()
    G.registrar(f'dz-gregos-corridos.py {k}', tit, feitos, len(feitos), '; '.join(prob))
print(len(feitos), prob)
