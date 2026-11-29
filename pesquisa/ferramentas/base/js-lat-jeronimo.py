"""São Jerônimo: passagens sobre Josué (PL 22, 23, 26; texto do Corpus Corporum) e o *De situ et nominibus locorum Hebraicorum*, por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-jeronimo.py

Jerônimo não escreveu comentário a Josué (o «Liber Josue» da PL 28 é só a Vulgata). Três blocos, em arquivos separados por capítulo:
1. `jeronimo-passagens-sobre-josue.md`: parágrafos de outras obras (Epistolae idno 7132 = PL 22; Adversus Jovinianum 7149 e Dialogus contra
   Pelagianos 7158 = PL 23; Commentaria in Matthaeum 7191 = PL 26), achados por palavra-chave («Josue», «Jesu Nave», «Hiericho», «Rahab»,
   «Gabaon», «Galgal», «Achar/Achan») e pelas notas de Migne («(Josue N, V)»). O corte é o parágrafo (ou a faixa de linhas indicada) e é APROXIMADO.
   Destaques: Ep. 108 (a peregrinação de Paula: Gabaon e Aialon, Hebron, Jericó e Galgala, os sepulcros de Josué e Eleazar), Ep. 53 (Josué
   em resumo), Adv. Iovinianum I, 21–22 (o nome de Josué, a segunda circuncisão, a morte de Josué), Dial. c. Pelagianos II, 37 (Acã e Gabaon).
2. `jeronimo-de-situ-locorum.md`: o *Liber de situ et nominibus locorum Hebraicorum* (o Onomástico de Eusébio vertido e ampliado por Jerônimo; PL 23,
   859–; idno 7154), só as entradas das seções «DE LIBRO JESU» / «DE JESU NAVE» / «DE JESU ET REGNORUM LIBRIS» (cada letra do alfabeto tem a sua).
   As entradas não trazem o versículo: a atribuição ao capítulo é AUTOMÁTICA, pela palavra do nome do lugar que aparece no texto da Nova Vulgata de
   Josué (pode haver homônimos e nomes sem correspondência: estes ficam em `_pistas`).
3. `_ausentes`/`_pistas` (grupo `jeronimo`): o que não deu para cortar (Commentaria in Matthaeum 1,5 Raab; Ep. 125; …).
Cada texto baixa uma vez para pesquisa/cache/josue/cc_<idno>.txt.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

OBRAS = {
    7132: ('Epistolae', 22),
    7149: ('Adversus Jovinianum', 23),
    7158: ('Dialogus contra Pelagianos', 23),
    7191: ('Commentaria in Matthaeum', 26),
    7154: ('De situ et nominibus locorum Hebraicorum', 23),
}
TXT = {k: C.cc_linhas(k) for k in OBRAS}
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')


def chunk(L, i):
    a = i
    while a > 0 and L[a - 1].strip():
        a -= 1
    b = i
    while b + 1 < len(L) and L[b + 1].strip():
        b += 1
    j = b + 1
    while j < len(L) and not L[j].strip():
        j += 1
    if j < len(L) and NOTA_RE.match(L[j]):
        k = j
        while k + 1 < len(L) and L[k + 1].strip():
            k += 1
        b = k
    return a, b


def epistola(L, i):
    for j in range(i, max(0, i - 3000), -1):
        m = re.match(r'^\s*(?:\d+\s+)?EPISTOLA\s+([IVXLC]+)\.?\s*(.*)$', L[j])
        if m:
            return f'Ep. {C.romano(m.group(1))}' + (f' {m.group(2).strip()[:40]}' if m.group(2).strip() else '')
    return 'Ep.'


# (idno, linha-âncora, linha-fim ou None [= o bloco], [capítulos], descrição, rótulo da obra)
PASSAGENS = [
    (7132, 3955, None, [5], '«Moisés e Josué recebem a ordem de andar de pés descalços na terra santa» (Js 5,15)'),
    (7132, 4713, None, [2, 6], 'Raab, a meretriz justificada quando Jericó caiu (Js 2; 6)'),
    (7132, 6883, None, [24], 'Moisés é pranteado; Josué «é sepultado» e não se escreve que o choraram (Js 24,29-30)'),
    (7132, 9657, None, [2], 'Raab pendura o cordão escarlate, mistério do sangue, para que a sua casa se salve (Js 2,18-21)'),
    (7132, 11053, 11080, [22], 'o altar das duas tribos e meia: «para que amanhã não seja negada a seus filhos a posse de servir a Deus» (Js 22,24-27)'),
    (7132, 17327, None, [3, 5, 6, 8, 10, 11], 'Ep. 53 a Paulino: Josué resumido: o Jordão, a segunda circuncisão em Galgala, Jericó, Adonisedec, Hai e Hasor'),
    (7132, 26209, None, [9, 10], 'Ep. 108 (Paula): Aialon e Gabaon, onde Josué mandou ao sol e à lua e condenou os gabaonitas a lenhadores e aguadeiros (Js 10,12-13; 9,21-27)'),
    (7132, 26361, None, [14, 15], 'Ep. 108: Hebron = Cariat-Arbe, onde Adão e os patriarcas estão sepultados «segundo o livro de Josué»; Caleb (Js 14,15; 15,13-15)'),
    (7132, 26427, None, [4, 5, 6], 'Ep. 108: Paula em Jericó e em Galgala: o monte dos prepúcios, a segunda circuncisão e as doze pedras (Js 4–6)'),
    (7132, 26449, None, [19, 24], 'Ep. 108: os sepulcros de Josué e Eleazar no monte Efraim, Tamnatsare e Gabaa (Js 19,50; 24,30.33)'),
    (7132, 39401, None, [7], 'Acã de Jericó e a mortandade por seu pecado (Js 7)'),
    (7149, 1490, 1537, [1, 3, 5, 6, 10], 'Adv. Iovinianum I, 21: o nome de Josué (Ause/Osee/«salvador»), o Jordão, Galgala e a segunda circuncisão, o príncipe do exército, Jericó, os cinco reis'),
    (7149, 1538, 1600, [24], 'Adv. Iovinianum I, 22: Josué morre aos cento e dez anos, sepultado em Tamnatsare, no monte de Efraim (Js 24,29-30; 19,50)'),
    (7149, 4630, None, [10], 'Adv. Iovinianum II: Josué manda parar o sol e a lua (Js 10,12-14)'),
    (7149, 5862, None, [9], 'Adv. Iovinianum II: os gabaonitas reservados como lenhadores e aguadeiros (Js 9,21-27)'),
    (7158, 1938, 1966, [7, 11], 'Dial. contra Pelagianos II, 37: «De Jesu filio Nave»: Acã e o castigo dos filhos (Js 7,12 ss.) e o endurecimento dos reis (Js 11,19-20)'),
    (7191, 396, None, [19], 'In Matth. I,2: «Lê o livro de Josué» (a Belém da Judeia, Js 19,15)'),
    (7191, 10108, None, [14], 'In Matth. IV: Adão sepultado junto a Hebron e Arbee, «no volume de Josué» (Js 14,15; 15,13)'),
]


def rotulo(idno, a):
    nome, vol = OBRAS[idno]
    col = C.ultima_col(TXT[idno], a)
    ep = ''
    if idno == 7132:
        ep = ', ' + epistola(TXT[idno], a)
    return f'Jerônimo, {nome}{ep}, PL {vol}' + (f', col. {col}' if col else '')


por_cap = {c: [] for c in C.CAPS}
for idno, ancora, fim, caps, desc in PASSAGENS:
    L = TXT[idno]
    a, b = chunk(L, ancora)
    if fim is not None:
        a, b = ancora, fim
    seg = C.cortar(L, a, b + 1)
    for c in caps:
        por_cap[c].append((idno, a, rotulo(idno, a), desc, seg))

n_arq = 0
for cap in C.CAPS:
    ps = sorted(por_cap[cap], key=lambda x: (x[0], x[1]))
    if not ps:
        continue
    corpo = '\n\n'.join(f'**[{r}: {d}]**\n\n{s}' for _, _, r, d, s in ps)
    obras = '; '.join(sorted({OBRAS[p[0]][0] for p in ps}))
    campos = {
        'Autor': 'São Jerônimo (c. 347–420)',
        'Obra': f'passagens sobre Josué em: {obras}',
        'Passagem': f'Js {cap}; ' + '; '.join(p[2].replace('Jerônimo, ', '') for p in ps),
        'Edição': ' e '.join(f'PL {v}' for v in sorted({OBRAS[p[0]][1] for p in ps})) + ' (Migne, Patrologia Latina; texto revisto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({p[0] for p in ps}))
                 + ' (texto: https://mlat.uzh.ch/php_modules/download.php?idno=<idno>&type=file-txt)',
        'Cobre': 'só os parágrafos de outras obras em que Jerônimo comenta ou cita este capítulo (corte por palavra-chave)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO, por palavra-chave: cada trecho é o parágrafo (ou a faixa de linhas) em que Jerônimo cita Josué, com as notas de Migne; pode tratar também de outros assuntos. '
            'Jerônimo não tem comentário contínuo a Josué.')
    C.gravar(cap, 'jeronimo-passagens-sobre-josue', 'São Jerônimo, passagens sobre Josué', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {len(ps)} trecho(s) {len(corpo)//1024} KB')

# ------------------------------------------------------------------ De situ et nominibus locorum Hebraicorum
L = TXT[7154]
CAB = re.compile(r'^\s+DE [A-Z ]+\.?\s*$')
JOS = re.compile(r'^\s+DE (LIBRO )?JESU( NAVE)?( ET REGNORUM LIBRIS)?\.?\s*$')
secoes = []
i = 0
while i < len(L):
    if JOS.match(L[i]):
        j = i + 1
        while j < len(L) and not CAB.match(L[j]) and not re.match(r'^\s+INCIPIT', L[j]):
            j += 1
        secoes.append((i + 1, j))
        i = j
    else:
        i += 1
ENTRADA = re.compile(r'^(?:\d+\s+)?([A-ZÆ][a-zæœ]+(?: [A-Z][a-zæœ]+)?)(?:,| \(|:|\.)')
entradas = []  # (headword, a, b)
for a, b in secoes:
    atual = None
    for k in range(a, b):
        m = ENTRADA.match(L[k])
        if m and not L[k].startswith('_'):
            if atual:
                entradas.append((atual[0], atual[1], k))
            atual = (m.group(1), k)
    if atual:
        entradas.append((atual[0], atual[1], b))


def nrm(w):
    w = C.sem_acento(w).lower().replace('j', 'i').replace('v', 'u').replace('æ', 'e').replace('œ', 'e')
    w = re.sub(r'ph', 'f', w)
    return re.sub(r'h', '', w)


vul = C.vulgata()
palavras = {}
for cap, vs in vul.items():
    for v, t in vs.items():
        for w in re.findall(r'[A-Za-zÀ-ÿ]+', t):
            if w[0].isupper():
                palavras.setdefault(nrm(w), set()).add(cap)
STOP = {'in', 'est', 'et', 'non', 'ex', 'de', 'ad', 'hic', 'haec', 'sed', 'eum', 'ea', 'cum', 'quae'}
por_cap_o = {c: [] for c in C.CAPS}
sem = []
for hw, a, b in entradas:
    caps = sorted(palavras.get(nrm(hw.split()[0]), set()) | palavras.get(nrm(hw.replace(' ', '')), set()))
    seg = C.cortar(L, a, b)
    if caps and len(caps) <= 8:
        for c in caps:
            por_cap_o[c].append((a, hw, seg))
    else:
        sem.append((hw, a, bool(caps)))
for cap in C.CAPS:
    es = por_cap_o[cap]
    if not es:
        continue
    corpo = '\n\n'.join(f'**[{hw}]**\n\n{s}' for a, hw, s in sorted(es))
    campos = {
        'Autor': 'São Jerônimo (c. 347–420), vertendo e ampliando o Onomástico de Eusébio',
        'Obra': 'De situ et nominibus locorum Hebraicorum (Liber locorum): entradas «De libro Jesu»',
        'Passagem': f'Js {cap}; entradas cujo nome de lugar aparece em Js {cap} na Nova Vulgata',
        'Edição': C.edicao_pl(23, corpo) + ' (Migne, Patrologia Latina 23; texto revisto do Corpus Corporum)',
        'Fonte': 'https://mlat.uzh.ch/php_modules/download.php?idno=7154&type=file-txt (Corpus Corporum, idno 7154)',
        'Cobre': 'identificação, localização e tradução dos nomes de lugar de Josué que Jerônimo registrou (distâncias de Eleutherópolis, Aelia etc.)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Atribuição AUTOMÁTICA: a entrada vai para o capítulo em que o nome do lugar (a primeira palavra da entrada, normalizada) aparece no texto da Nova Vulgata de Josué; '
            'pode haver homônimos (um mesmo nome em vários capítulos: a entrada se repete em cada um) e a ortografia de Jerônimo difere da Nova Vulgata, de modo que faltam entradas. '
            'As entradas das seções «De libro Jesu» das 21 letras do alfabeto de Migne estão no texto de origem, na ordem alfabética de cada seção.')
    C.gravar(cap, 'jeronimo-de-situ-locorum', 'São Jerônimo, De situ et nominibus locorum Hebraicorum (entradas de Josué)', campos, corpo, nota)
    print(f'  Onomástico, Js {cap:2d}: {len(es)} entradas')
if sem:
    resumo = '; '.join(f'{hw}' for hw, a, com in sem[:60])
    for cap in (1,):
        C.pista(cap, 'jeronimo', f'Jerônimo, De situ (PL 23, 859–; idno 7154), seções «De libro Jesu»: {len(sem)} entradas sem capítulo atribuído automaticamente (nome não achado na NV de Josué, ou presente em mais de 8 capítulos): ' + resumo + ('…' if len(sem) > 60 else ''))
print(f'Onomástico: {len(secoes)} seções, {len(entradas)} entradas, {len(sem)} sem capítulo')

C.pista(2, 'jeronimo', 'Jerônimo, Commentaria in Matthaeum I, 1,5 (PL 26, col. 22B ss.): «Salmon... genuit Booz de Rahab»: sem comentário próprio sobre Raab no trecho cortável; idno 7191')
C.pista(13, 'jeronimo', 'Jerônimo, Ep. 125 a Rústico (PL 22, col. 1105): «Lê o livro de Josué e dos Juízes e vê em que apertos de terra te acharás»: os cananeus não expulsos (Js 13,13; 15,63; 16,10; 17,12)')
C.pista(15, 'jeronimo', 'Jerônimo, Ep. 125 (PL 22, col. 1105): os cananeus que Israel não pôde expulsar (Js 15,63; 16,10; 17,12)')
C.pista(1, 'jeronimo', 'Jerônimo, De nominibus Hebraicis (PL 23, idno 21373): etimologia dos nomes de Josué («Iesus Nave»); não cortado')
for cap in (12, 16, 17, 18, 20, 21, 22, 23):
    C.ausente(cap, 'jeronimo', f'Jerônimo: nenhuma passagem própria sobre Js {cap} nas Cartas, Adv. Iov., Dial. c. Pel. e In Matth. (só o Onomástico, quando houver entradas)')
C.gravar_extras('jeronimo')
print(n_arq, 'arquivos de passagens')
C.finalizar()
