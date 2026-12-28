"""Gregos corridos de Lamentações e Baruc: Teodoreto (dentro do In Jeremiam), Olimpiodoro (PG 93, OCR), São Cirilo (fragmento sobre
Baruc) e as sinopses. Uso, da raiz: python3 -I -X utf8 pesquisa/ferramentas/base/lm-gregos-corridos.py lm|br
(br-gregos-corridos.py chama este com «br»)."""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
H = importlib.import_module('lm-gregos-comum')
K = sys.argv[1]
C, G = H.livro(K)
SCRIPT = f'{K}-gregos-corridos.py'

# Teodoreto
T = '\n'.join(G.do_cache('tobias/teodoreto-Interpretatio-in-Jeremiam.pdf.txt'))
a = re.search(r'ΤΟΜΟΣ\s+ΙΑ\S*\s+ΒΑΡΟΥΧ', T).start()
b = re.search(r'ΤΟΜΟΣ\s+ΙΒ\S*\s+ΘΡΗΝΟΙ', T).start()
t = T[b:] if K == 'lm' else T[a:b]
segs = G.cortar_cab(t)
for c, seg in segs.items():
    C.gravar(c, 'teodoreto', 'Teodoreto de Cirro, ' + ('Interpretatio in Threnos' if K == 'lm' else 'Interpretatio in Baruch'),
             H.campos('Teodoreto de Cirro (c. 393–c. 458)', 'Interpretatio in Jeremiam: ' + ('Lamentações' if K == 'lm' else 'Baruc'), K, c,
                      'PG 81, ' + ('~779–806' if K == 'lm' else '~759–780'), G.fonte('Theodoretus of Cyrrhus_PG 80-84', 'Interpretatio in Jeremiam.pdf'), 'o capítulo inteiro'),
             seg, 'Corte pelos cabeçalhos ΚΕΦΑΛ. da edição.')
prob = [f'{c} sem cabeçalho' for c in C.CAPS if c not in segs]
H.registrar(SCRIPT + ' (Teodoreto)', 'Teodoreto', K, list(segs), len(segs), '; '.join(prob))
print('teod', {c: len(s) for c, s in segs.items()})
for c in C.CAPS:
    if c not in segs:
        C.ausente(c, 'gregos', f'Teodoreto de Cirro: o comentário a ' + ('Lamentações' if K == 'lm' else 'Baruc') + f' não tem seção sobre o cap. {c}' + (' (termina em Lm 4,22, com o epílogo da obra).' if K == 'lm' else '.'))

# Olimpiodoro
URL = 'https://archive.org/download/PatrologiaGraeca/Patrologia%20Graeca%20Vol.%20093_djvu.txt'
L = C.ler(os.path.join(C.RAIZ, 'cache', 'jeremias', 'gregos', 'pg93_djvu.txt')).split('\n')
if K == 'lm':
    CAB = {56882: 1, 57729: 2, 58366: 3, 59131: 4, 59664: 5}
    fim = 60006
else:
    CAB = {60006: 1, 60199: 2, 60221: 3, 60701: 4, 61047: 5, 61195: 6}  # 61195: «Fragmenta in Epistolam Ieremiae»
    fim = 61560
ls = sorted(CAB)
feitos, med = [], []
for x, y in zip(ls, ls[1:] + [fim]):
    c = CAB[x]
    seg = H.gregas(L[x - 1:y - 1])
    p = C.pontuar(re.sub(r'-\s*\n', '', seg))
    if not p or p.get(c, 0) < max(p.values()):
        med.append(f'{c} sem medida ou de vizinho ({p})')
    C.gravar(c, 'olimpiodoro', 'Olimpiodoro de Alexandria, ' + ('Fragmenta in Lamentationes' if K == 'lm' else 'Fragmenta in Baruch'),
             H.campos('Olimpiodoro, diácono de Alexandria (séc. VI)', 'Fragmenta (escólios) in ' + ('Lamentationes' if K == 'lm' else 'Baruch'), K, c,
                      'PG 93, ' + ('725–762' if K == 'lm' else '761–780 e Carta de Jeremias') + ' (colunas de memória: conferir)', URL, 'os escólios do capítulo (grego, por OCR)'), seg,
             f'OCR do volume da PG, só a coluna grega, linhas {x}–{y} do _djvu.txt: há erros de leitura e podem ter caído linhas. Transcrever da imagem antes de citar.')
    feitos.append(c)
H.registrar(SCRIPT + ' (Olimpiodoro)', 'Olimpiodoro (PG 93, OCR)', K, feitos, len(feitos), '; '.join(med))
print('olimp', feitos, med, fim)

U = lambda s: unicodedata.normalize('NFC', s)


def texto(rel):
    return U(' '.join(' '.join(G.do_cache(rel)).split()))


# São Cirilo, fragmento sobre Baruc 3,3
if K == 'br':
    seg = '\n'.join(G.do_cache('baruc/cir-Fragmentum-in-librum-Baruch.pdf.txt'))
    C.gravar(3, 'cirilo-alex', 'São Cirilo de Alexandria, Fragmentum in librum Baruch',
             H.campos('São Cirilo de Alexandria (c. 376–444; fragmento de catena)', 'Fragmenta ex catenis in librum Baruch', K, 3, 'PG 70, 1457 (coluna de memória: conferir)',
                      G.fonte('Cyril of Alexandria_PG 68-77', 'Fragmentum in librum Baruch.pdf'), 'o fragmento inteiro (sobre Br 3,3)'), seg)
    H.registrar(SCRIPT + ' (Cirilo)', 'Cirilo, fragmento sobre Baruc', K, [3], 1)

# Sinopse pseudo-Atanásio
t = texto('cantico/ath-synopsis.pdf.txt')
i = t.index('Βαροὺχ δὲ ἐπιγράφει') if 'Βαροὺχ δὲ ἐπιγράφει' in t else re.search(r'Βαρο\S+ δ\S+ ἐπιγρ', t).start()
j = re.compile(r'Θρῆνοι ἐπιγρ|Θρ\S+ ἐπιγρ').search(t, i).start()
m = re.compile(r'Ἐπιστολ\S+ Ἱερεμ').search(t, j)
fim2 = re.compile(r'Βιβλίον').search(t, m.start())
partes = [(1, t[j:m.start()])] if K == 'lm' else [(1, t[i:j]), (6, t[m.start():fim2.start() if fim2 else m.start() + 400])]
for c, seg in partes:
    C.gravar(c, 'ps-atanasio-sinopse', 'Pseudo-Atanásio, Synopsis scripturae sacrae',
             H.campos('Pseudo-Atanásio (séc. V–VI?)', 'Synopsis scripturae sacrae', K, c, 'PG 28 (coluna a conferir, ~365)',
                      G.fonte('Athanasius the Great of Alexandria_ PG 25-28', 'Synopsis scripturae sacrae.pdf'), 'o resumo do livro, em poucas linhas'), seg)
H.registrar(SCRIPT + ' (sinopse)', 'Sinopse pseudo-Atanásio', K, [c for c, _ in partes], len(partes))
C.gravar_extras('gregos')
C.finalizar()
