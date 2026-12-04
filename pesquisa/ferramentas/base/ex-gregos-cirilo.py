"""São Cirilo de Alexandria sobre o Êxodo: Glaphyra in Exodum (PG 69, 385 ss.; livros I–III, por episódio) e De adoratione (PG 68; só as falas que citam o Êxodo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-gregos-cirilo.py

Glaphyra: baixa «Cyril of Alexandria_PG 68-77/Glaphyra in Pentateuchum.pdf» (cache/exodo/cirilo-glaphyra.pdf; apagado no fim, fica o .txt) e corta
o Êxodo (da linha «ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΗΝ ΕΞΟΔΟΝ ΛΟΓΟΣ ΠΡΩΤΟΣ» à do Levítico) nos 11 episódios pelos títulos «Περὶ …»; episódio → capítulo lido da pontuação pela
LXX (conferida por blocos). De adoratione (PG 68, cache cirilo-deadoratione.pdf.txt, copiado de josue/): dividido nas falas {ΚΥΡ.}/{ΠΑΛΛ.}; cada
fala vai aos capítulos do Êxodo (NV) com ≥ 12 4-gramas em comum com a LXX e ≥ 40% do mais citado (no máximo 3): APROXIMADO. Cirilo não comenta o Êxodo
versículo a versículo no De adoratione: são falas sobre tabernáculo, sacerdócio, Páscoa, decálogo… que o citam de propósito.
"""
import bisect, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C
import _exodo_gregos as G

# ------------------------------------------------------------------ Glaphyra in Exodum
UG = C.khazarzar_url('Cyril of Alexandria_PG 68-77', 'Glaphyra in Pentateuchum.pdf')
if not os.path.exists(C.caminho('cirilo-glaphyra.pdf.txt')):
    C.baixar(UG, 'cirilo-glaphyra.pdf', minimo=1000)
T = unicodedata.normalize('NFC', '\n'.join(C.pdf_linhas('cirilo-glaphyra.pdf')))
ini = T.find('ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΗΝ ΕΞΟΔΟΝ ΛΟΓΟΣ ΠΡΩΤΟΣ')
fim = T.find('ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΟ ΛΕΥΙΤΙΚΟΝ ΒΙΒΛΙΟΝ')
assert 0 < ini < fim
TT = T[ini:fim]
EPIS = [  # (título no texto, rótulo, livro, capítulos NV)
    ('Περὶ γενετῆς Μωσέως', 'o nascimento de Moisés (Êx 1–2)', 'I', [1, 2]),
    ('Περὶ τῆς Μωσέως ὀπτασίας τῆς ἐν τῷ βάτῳ', 'a visão de Moisés na sarça (Êx 3)', 'I', [3]),
    ('Περὶ τῆς θυσίας τοῦ ἀμνοῦ', 'o sacrifício do cordeiro (Páscoa, Êx 12; Faraó e os tijolos, Êx 5; os primogênitos, Êx 13)', 'II', [5, 12, 13]),
    ('Περὶ Μεῤῥᾶς', 'Mara e o madeiro doce (Êx 15,22-26)', 'II', [15]),
    ('Περὶ τοῦ μάννα', 'o maná e as codornizes (Êx 16)', 'II', [16]),
    ('Περὶ τῶν διὰ Μωσέως γεγονότων τριῶν σημείων', 'os três sinais dados por Moisés (a vara, a mão leprosa, a água em sangue: Êx 4,1-9)', 'II', [3, 4]),
    ('Περὶ τῆς παταχθείσης πέτρας', 'a rocha ferida (Êx 17,1-7)', 'III', [17]),
    ('Περὶ τῆς ἐν τῷ ὄρει Σινᾷ καθόδου', 'a descida de Deus no Sinai (Êx 19)', 'III', [19]),
    ('Περὶ τῆς εἰς τὸ ὄρος ἀνόδου', 'a subida de Moisés, Aarão, Nadab, Abiú e dos setenta anciãos (Êx 24)', 'III', [24]),
    ('Περὶ μοσχοποιίας τοῦ Ἰσραήλ', 'o bezerro de ouro (Êx 32)', 'III', [32]),
    ('Περὶ τοῦ καλύμματος τοῦ ἐν τῷ προσώπῳ Μωσέως', 'o véu no rosto de Moisés (Êx 34,29-35; 2Cor 3)', 'III', [34]),
]
pos = []
de = 0
for tit, rot, liv, caps in EPIS:
    m = re.compile(r'\s+'.join(re.escape(w) for w in tit.split())).search(TT, de)
    assert m, tit
    k = m.start()
    pos.append(k)
    de = k + 1
pos.append(len(TT))
marcas = [(m.start(), int(m.group(1))) for m in re.finditer(r'\b69\.(\d{3,4})\b', T[:fim])]
mp = [p - ini for p, c in marcas]

def col69(p):
    k = bisect.bisect_right(mp, p) - 1
    return marcas[k][1] if k >= 0 else None

por = {c: [] for c in C.CAPS}
resumo = []
for i, (tit, rot, liv, caps) in enumerate(EPIS):
    a, b = pos[i], pos[i + 1]
    seg = TT[a:b].strip()
    ca = col69(a)
    cb = max([int(x) for x in re.findall(r'\b69\.(\d{3,4})\b', seg)] + [ca or 0])
    pt = G.pontuar_nv(seg)
    resumo.append((rot, caps, sorted(pt.items(), key=lambda x: -x[1])[:4]))
    for cap in caps:
        por[cap].append((liv, rot, ca, cb, seg))
n_arq = 0
for cap in C.CAPS:
    if not por[cap]:
        continue
    partes = por[cap]
    corpo = '\n\n'.join(f'**[Glaphyra in Exodum, livro {liv}, PG 69, {ca}–{cb}: {rot}]**\n\n{seg}' for liv, rot, ca, cb, seg in partes)
    cs = [x for p in partes for x in (p[2], p[3])]
    campos = {
        'Autor': 'São Cirilo de Alexandria (c. 376–444)',
        'Obra': 'Glaphyra in Exodum (Glaphyra in Pentateuchum, livros do Êxodo: «Comentários elegantes»)',
        'Passagem': f'Êx {cap}; ' + '; '.join(f'livro {p[0]}: {p[1]}' for p in partes),
        'Edição': f'PG 69, {min(cs)}–{max(cs)} (a obra: PG 69, 9–678)',
        'Fonte': UG,
        'Cobre': 'os episódios do Êxodo que a Glaphyra comenta como figura de Cristo (11 episódios, cada um com título); episódio inteiro, não versículo a versículo',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('A Glaphyra não segue o texto versículo a versículo: cada «Περὶ …» é um episódio lido em sentido espiritual. Capítulo(s) de cada episódio lido(s) do título e '
            'conferido(s) por 4-gramas da LXX (numeração NV). O episódio de «os três sinais» (livro II) trata de Êx 4,1-9, com o prelúdio em Êx 3; o da «Páscoa» '
            'inclui, no fim, Êx 13 (os primogênitos). O texto entra inteiro: cortar o trecho do capítulo. Colunas da PG pelos marcadores «69.NNN» do PDF.')
    C.gravar(cap, 'cirilo-glaphyra-in-exodum', 'São Cirilo de Alexandria, Glaphyra in Exodum', campos, corpo, nota)
    n_arq += 1
print('Glaphyra:', n_arq, 'arquivos')
for r in resumo:
    print('  ', r)

# ------------------------------------------------------------------ De adoratione (as falas que citam o Êxodo)
UA = C.khazarzar_url('Cyril of Alexandria_PG 68-77', 'De adoratione et cultu in spiritu et veritate.pdf')
if not os.path.exists(C.caminho('cirilo-deadoratione.pdf.txt')):
    C.baixar(UA, 'cirilo-deadoratione.pdf', minimo=1000)
texto = '\n'.join(C.pdf_linhas('cirilo-deadoratione.pdf'))
cortes = [0] + [m.start() for m in re.finditer(r'\{(?:ΚΥΡ|ΠΑΛΛ)\.\}', texto)] + [len(texto)]
unidades = [(a, texto[a:b]) for a, b in zip(cortes, cortes[1:]) if b - a >= 200]
mpg = [(m.start(), int(m.group(1))) for m in re.finditer(r'\b68\.(\d{3,4})\b', texto)]
ppg = [p for p, c in mpg]

def col68(p):
    k = bisect.bisect_right(ppg, p) - 1
    return mpg[k][1] if k >= 0 else None

pa = {c: [] for c in C.CAPS}
for a, u in unidades:
    pt = G.pontuar_nv(u)
    for cap in G.principais(pt, minimo=12, rel=0.4, maxn=3):
        pa[cap].append((a, u, pt[cap]))
n2 = 0
for cap in C.CAPS:
    partes = pa[cap]
    if not partes:
        C.ausente(cap, 'gregos-cirilo', 'Cirilo de Alexandria, De adoratione: nenhuma fala cita este capítulo em quantidade (≥ 12 4-gramas da LXX); Glaphyra: ver arquivo próprio, se houver.')
        continue
    corpo = '\n\n'.join(f'**[De adoratione, PG 68, {col68(a)}; {n} 4-gramas da LXX de Êx {cap}]**\n\n{u.strip()}' for a, u, n in partes)
    cs = [col68(a) for a, u, n in partes] + [int(x) for x in re.findall(r'\b68\.(\d{3,4})\b', corpo)]
    campos = {
        'Autor': 'São Cirilo de Alexandria (c. 376–444)',
        'Obra': 'De adoratione et cultu in spiritu et veritate (as falas que citam o Êxodo)',
        'Passagem': f'Êx {cap}; {len(partes)} fala(s) do diálogo com Paládio, PG 68, ' + ', '.join(str(x) for x in sorted(set(col68(a) for a, u, n in partes))),
        'Edição': f'PG 68, {min(cs)}–{max(cs)} (a obra: PG 68, 133–1125)',
        'Fonte': UA,
        'Cobre': 'APROXIMADO: só as falas com ≥ 12 4-gramas da LXX deste capítulo (e ≥ 40% do capítulo mais citado na fala); alusões sem citação ficam de fora',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Seleção por pontuação pela LXX (numeração convertida para a NV; Êx 35–40 da LXX estão em outra ordem, por isso a atribuição aí é só indicativa). '
            'A fala inteira entra (pode ser longa; cortar o trecho do capítulo). O De adoratione trata do culto em espírito e verdade e cita o Êxodo '
            '(tabernáculo, sacerdócio, Páscoa, decálogo…) para mostrar a figura em Cristo. Texto da PG 68 (khazarzar), colunas pelos marcadores «68.NNN».')
    C.gravar(cap, 'cirilo-de-adoratione-exodo', 'São Cirilo de Alexandria, De adoratione (trechos sobre o Êxodo)', campos, corpo, nota)
    n2 += 1
    print(f'Êx {cap:2d}: {len(partes)} falas, {len(corpo)//1024 or 1} KB')
print('De adoratione:', n2, 'arquivos')
C.apagar('cirilo-glaphyra.pdf')
C.gravar_extras('gregos-cirilo')
C.finalizar()
