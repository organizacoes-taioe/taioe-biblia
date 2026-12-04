"""São Jerônimo e o Êxodo (PL 22–26, 28; Corpus Corporum), por capítulo. Grupo `latinos-jeronimo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-jeronimo.py

Jerônimo não comentou o Êxodo. Quatro blocos (um arquivo cada, por capítulo):
1. `jeronimo-ep-64-vestes.md`: Ep. 64 a Fabíola (as vestes do sumo sacerdote, Êx 28 e 39; PL 22, 607–): a carta inteira em Êx 28 e Êx 39 (aproximado).
2. `jeronimo-ep-78-mansoes.md`: Ep. 78 a Fabíola (as 42 estações do Êxodo, Nm 33; PL 22, 698–): cortada por estação: Ramesses e Soccoth → 12; Etham → 13;
   Phiahiroth → 14; Mara e Elim → 15; deserto de Sin, Dephca e Alus (maná) → 16; Raphidim → 17; Sinai → 19 e 20 (aproximado; as estações seguintes são de Números).
3. `jeronimo-passagens-sobre-o-exodo.md`: parágrafos de outras obras, por nota de Migne «(Exod. N, v)» e palavra-chave (_exodo_mod_passagens.py), APROXIMADO.
4. `jeronimo-de-situ-locorum.md` e `jeronimo-de-nominibus-hebraicis.md`: as entradas «DE EXODO» (e «DE PENTATEUCHO»/«DE QUINQUE MOSIS LIBRIS») do *De situ et
   nominibus locorum Hebraicorum* (idno 7154) e a seção «DE EXODO» do *De nominibus Hebraicis* (idno 21373, PL 23, 771–), atribuídas ao capítulo pelo nome que
   aparece na Nova Vulgata do Êxodo (automático; nome em mais de 8 capítulos fica sem capítulo, nas pistas).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C
import _exodo_mod_passagens as P

G = 'latinos-jeronimo'
EP = P.garantir(7132)
i64 = next(i for i, l in enumerate(EP) if re.search(r'EPISTOLA LXIV\.', l))
i65 = next(i for i, l in enumerate(EP) if re.search(r'EPISTOLA LXV\.', l))
i78 = next(i for i, l in enumerate(EP) if re.search(r'EPISTOLA LXXVIII\.', l))
i79 = next(i for i, l in enumerate(EP) if re.search(r'EPISTOLA LXXIX\.', l))


def campos(obra, passagem, ed, fonte, cobre, **kw):
    d = {'Autor': 'São Jerônimo (c. 347–420)', 'Obra': obra, 'Passagem': passagem, 'Edição': ed, 'Fonte': fonte, 'Cobre': cobre,
         'Oriental': 'não', 'Língua': 'la'}
    d.update(kw)
    return d


FONTE = 'https://mlat.uzh.ch/browser/cps_2.HieStr.Episto32 (Corpus Corporum, idno 7132; texto: https://mlat.uzh.ch/php_modules/download.php?idno=7132&type=file-txt)'

# ---- 1. Ep. 64
txt = C.cortar(EP, i64, i65)
for cap in (28, 39):
    C.gravar(cap, 'jeronimo-ep-64-vestes', 'São Jerônimo, Epístola 64 a Fabíola: as vestes do sumo sacerdote',
             campos('Epistola 64 (ad Fabiolam, de veste sacerdotali)', f'Êx {cap}; Ep. 64 inteira', C.edicao_pl(22, txt) + ' (Migne; Corpus Corporum)', FONTE,
                    f'Êx {cap} (aproximado: a carta inteira explica as vestes de Êx 28; também vale para 39,1-31)'), txt,
             nota='Corte APROXIMADO: a carta inteira (a explicação literal e espiritual das vestes do sumo sacerdote, Êx 28), posta nos dois capítulos que descrevem as vestes (28 e 39).')
print('Ep. 64:', len(txt) // 1024, 'KB')

# ---- 2. Ep. 78: por estação
def achar_ep(pat, desde):
    return next(i for i in range(desde, i79) if re.search(pat, EP[i]))


p_etham = achar_ep(r'^Et profecti de Soccoth', i78)
p_phi = achar_ep(r'^Profectique de Etham, reversi', p_etham)
p_mara = achar_ep(r'castra metati sunt in Mara', p_phi)
p_elim = achar_ep(r'^Et profecti de Mara, venerunt in Elim', p_mara)
p_mrub = achar_ep(r'^Profectique de Elim, castra metati sunt ad mare Rubrum', p_elim)
p_raph = achar_ep(r'^Profecti de Alus, castra metati sunt in Raphidim', p_mrub)
p_sin = achar_ep(r'^Et profecti de Raphidim, castra metati sunt in solitudine Sinai', p_raph)
p_fim = achar_ep(r'^Et profecti de solitudine Sinai, castra metati sunt in sepulcris', p_sin)
ESTACOES = [  # (linha inicial, fim, capítulos, rótulo)
    (i78, p_etham, [12], 'Prólogo e 1ª–2ª estações: Ramesses e Soccoth (Êx 12,37; 13,20)'),
    (p_etham, p_phi, [13], '3ª estação: Etham (Êx 13,20)'),
    (p_phi, p_mara, [14], '4ª estação: Phiahiroth, diante de Beelsephon (Êx 14,2)'),
    (p_mara, p_elim, [15], '5ª estação: Mara, as águas amargas (Êx 15,23)'),
    (p_elim, p_mrub, [15], '6ª estação: Elim, os doze poços e as setenta palmeiras (Êx 15,27)'),
    (p_mrub, p_raph, [16], '7ª–10ª estações: mar Vermelho, deserto de Sin (Êx 16,1), Dephca e Alus; o maná (aproximado)'),
    (p_raph, p_sin, [17], '11ª estação: Raphidim, a rocha de Horeb (Êx 17,1-7)'),
    (p_sin, p_fim, [19, 20], '12ª estação: o deserto do Sinai, a Lei (Êx 19–20; aproximado)'),
]
por = {}
for a, b, caps, rot in ESTACOES:
    for c in caps:
        por.setdefault(c, []).append((a, b, rot))
for cap, ps in por.items():
    corpo = '\n\n'.join(f'**[Jerônimo, Ep. 78, {rot}]**\n\n' + C.cortar(EP, a, b) for a, b, rot in ps)
    C.gravar(cap, 'jeronimo-ep-78-mansoes', 'São Jerônimo, Epístola 78 a Fabíola: as 42 estações do Êxodo',
             campos('Epistola 78 (seu liber exegeticus ad Fabiolam, de XLII mansionibus)', f'Êx {cap}; Ep. 78, ' + '; '.join(r.split(':')[0] for _, _, r in ps),
                    C.edicao_pl(22, corpo) + ' (Migne; Corpus Corporum)', FONTE,
                    f'as estações do povo que tocam Êx {cap} (corte por estação: aproximado; as estações 13–42 são de Números e ficam fora)'), corpo,
             nota='Corte APROXIMADO: a carta segue Nm 33 (42 estações) e dá a etimologia e o sentido espiritual de cada uma; aqui só as estações de Êx 12–20. As estações de Nm ficam no mapa de Números.')
    print(f'Ep. 78, Êx {cap}: {sum(b - a for a, b, _ in ps)} linhas')

# ---- 3. passagens de outras obras
OBRAS = {7132: ('Epistolae', 22), 7149: ('Adversus Jovinianum', 23), 7158: ('Dialogus contra Pelagianos', 23), 7157: ('Dialogus contra Luciferianos', 23),
         7191: ('Commentaria in Matthaeum', 26), 7150: ('Apologia adversus libros Rufini', 23), 7151: ('Commentarius in Ecclesiasten', 23),
         7170: ('Commentaria in Isaiam', 24), 7171: ('Commentaria in Jeremiam', 24), 21347: ('Commentaria in Ezechielem', 25),
         7153: ('Contra Vigilantium', 23), 7152: ('Contra Joannem Hierosolymitanum', 23), 21350: ('Commentaria in Osee', 25)}
REGRAS = [
    (3, r'\bin rubo\b|\brubum\b|\brubus\b|ego sum qui sum'),
    (8, r'decem plagis|decem plagas|plagas Aegypti|plagis Aegypti|sciniph'),
    (12, r'agnum (occid|paschae)|phase\b|sanguine agni|postes (domorum|domus)|azymorum'),
    (14, r'mare Rubrum|maris Rubri|mari Rubro|per mare (siccum|transi)|transitum maris|submersi (sunt )?Aegyptii|columna nubis|columna ignis'),
    (15, r'aquam amaram|aqua amara|\bMara\b|canticum.{0,20}Moys|cantemus Domino'),
    (16, r'\bmanna\b|\bmannae\b|coturnic|panem de caelo'),
    (17, r'petram percuss|percussa petra|petra percussa|\bAmalec\b|manus Moysi'),
    (20, r'decem praecept|decalog|tabulis lapideis|tabulas (legis|lapide)'),
    (28, r'vestem sacerdotal|rationale iudicii|superhumerale|tunica talaris|vestis pontificis|vestimentis sacerdotalibus'),
    (32, r'vitulum (aureum|conflatilem|fusilem)|vitulus aureus|caput vituli|adoraverunt vitulum|fecerunt vitulum'),
    (34, r'facie Moysi|velamen.{0,30}(Moys|facie)|cornuta'),
]
res = P.achar(OBRAS, REGRAS, por_obra=4)
# fora as cartas 64 e 78, já cortadas acima
for cap in list(res):
    res[cap] = [t for t in res[cap] if not (t[0] == 7132 and (i64 <= t[1] < i65 or i78 <= t[1] < i79))]
n3 = 0
for cap in C.CAPS:
    tr = res.get(cap)
    if not tr:
        continue
    P.gravar_cap(cap, 'jeronimo-passagens-sobre-o-exodo', 'São Jerônimo, passagens sobre o Êxodo (outras obras)', 'São Jerônimo (c. 347–420)', OBRAS, tr,
                 curto='Jerônimo', nota_extra='Jerônimo não tem comentário contínuo ao Êxodo.')
    n3 += 1
print('passagens:', n3, 'capítulos')

# ---- 4. Onomástico (7154) e De nominibus Hebraicis (21373)
vul = C.vulgata()


def nrm(w):
    w = C.sem_acento(w).lower().replace('j', 'i').replace('v', 'u').replace('æ', 'e').replace('œ', 'e')
    w = w.replace('ph', 'f').replace('th', 't').replace('ch', 'c')
    return re.sub(r'[hy]', '', w)


palavras = {}
for cap, vs in vul.items():
    for v, t in vs.items():
        for w in re.findall(r'[A-Za-zÀ-ÿ]+', t):
            if w[0].isupper() and len(w) > 3:
                palavras.setdefault(nrm(w), set()).add(cap)


def caps_de(hw):
    return sorted(palavras.get(nrm(hw.split()[0]), set()))


L = P.garantir(7154)
CAB = re.compile(r'^\s+DE [A-Z ]+\.?\s*$')
secoes, i = [], 0
while i < len(L):
    if re.match(r'^\s+DE (EXODO|PENTATEUCHO|QUINQUE MOSIS LIBRIS)\.?\s*$', L[i]):
        j = i + 1
        while j < len(L) and not CAB.match(L[j]) and not re.match(r'^\s+INCIPIT', L[j]):
            j += 1
        secoes.append((i + 1, j, L[i].strip()))
        i = j
    else:
        i += 1
ENTRADA = re.compile(r'^(?:\d+\s+)?([A-ZÆ][a-zæœ]+(?: [A-Z][a-zæœ]+)?)(?:,| \(|:|\.)')
entradas = []
for a, b, sec in secoes:
    atual = None
    for k in range(a, b):
        m = ENTRADA.match(L[k])
        if m and not L[k].startswith('_'):
            if atual:
                entradas.append((atual[0], atual[1], k, sec))
            atual = (m.group(1), k)
    if atual:
        entradas.append((atual[0], atual[1], b, sec))
por_cap, sem = {}, []
for hw, a, b, sec in entradas:
    cs = caps_de(hw)
    seg = C.cortar(L, a, b)
    if cs and len(cs) <= 8:
        for c in cs:
            por_cap.setdefault(c, []).append((a, hw, seg, sec))
    else:
        sem.append(hw)
for cap, es in sorted(por_cap.items()):
    corpo = '\n\n'.join(f'**[{hw}] ({sec.lower().replace(".", "")})**\n\n{s}' for a, hw, s, sec in sorted(es))
    C.gravar(cap, 'jeronimo-de-situ-locorum', 'São Jerônimo, De situ et nominibus locorum Hebraicorum (entradas do Êxodo)',
             campos('De situ et nominibus locorum Hebraicorum (Liber locorum): seções «De Exodo» (e Pentateuco)', f'Êx {cap}; entradas cujo nome de lugar aparece em Êx {cap} na Nova Vulgata',
                    C.edicao_pl(23, corpo) + ' (Migne; Corpus Corporum)', 'https://mlat.uzh.ch/php_modules/download.php?idno=7154&type=file-txt (Corpus Corporum, idno 7154)',
                    'identificação e localização dos nomes de lugar (distâncias de Eleutherópolis, Aelia etc.)'), corpo,
             nota='Atribuição AUTOMÁTICA, pelo nome do lugar na NV do Êxodo (a primeira palavra da entrada, normalizada); homônimos repetem a entrada em cada capítulo; a ortografia de Jerônimo difere da NV, de modo que faltam entradas.')
print('Onomástico:', len(secoes), 'seções,', len(entradas), 'entradas,', len(por_cap), 'capítulos,', len(sem), 'sem capítulo')
if sem:
    C.pista(1, G, f'Jerônimo, De situ (PL 23, idno 7154), seções «De Exodo»: {len(sem)} entradas sem capítulo (nome não achado na NV ou em mais de 8 capítulos): ' + '; '.join(sem[:80]))

# De nominibus Hebraicis, DE EXODO
N = P.garantir(21373)
a = next(i for i, l in enumerate(N) if re.match(r'^\s+DE EXODO\.', l))
b = next(i for i in range(a + 1, len(N)) if re.match(r'^\s+DE LEVITICO\.', N[i]))
bloco = '\n'.join(N[a + 1:b])
bloco = re.sub(r'-{5,}\[page (\w+)\]-{5,}', r'[col. \1]', bloco)
bloco = re.sub(r'\n(?!\[col)', ' ', bloco)
ents = re.split(r'(?<=[.;])\s+(?=(?:\[col\. \w+\]\s*)?[A-ZÆ][a-zæœ]+[ ,])', bloco)
pc = {}
for e in ents:
    m = re.match(r'(?:\[col\. \w+\]\s*)*([A-ZÆ][a-zæœ]+)', e.strip())
    if not m:
        continue
    cs = caps_de(m.group(1))
    if cs and len(cs) <= 6:
        for c in cs:
            pc.setdefault(c, []).append(e.strip())
for cap, es in sorted(pc.items()):
    corpo = '\n\n'.join(es)
    C.gravar(cap, 'jeronimo-de-nominibus-hebraicis', 'São Jerônimo, De nominibus Hebraicis (nomes do Êxodo)',
             campos('Liber de nominibus Hebraicis, seção «De Exodo»', f'Êx {cap}; nomes que aparecem em Êx {cap} na NV', 'PL 23, 771– (Migne; Corpus Corporum)',
                    'https://mlat.uzh.ch/browser/cps_2.HieStr.DeNoHe (idno 21373)', 'etimologias de nomes próprios do Êxodo (curtas)'), corpo,
             nota='Atribuição AUTOMÁTICA pelo nome na NV (a seção «De Exodo» vem em sequência contínua, partida por pontuação: pode haver nomes cortados ao meio).')
print('De nominibus:', len(ents), 'entradas;', len(pc), 'capítulos')
C.gravar_extras(G)
C.finalizar()
