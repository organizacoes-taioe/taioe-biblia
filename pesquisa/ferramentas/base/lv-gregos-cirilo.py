"""São Cirilo de Alexandria sobre o Levítico: Glaphyra in Leviticum (PG 69, 539–590) e De adoratione (PG 68; só as falas que citam o Levítico).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-gregos-cirilo.py

Glaphyra: o texto extraído do PDF da khazarzar «Glaphyra in Pentateuchum» (cache/levitico/cirilo-glaphyra.pdf.txt, copiado de cache/exodo/) vai de «ΓΛΑΦΥΡΩΝ ΕΙΣ
ΤΟ ΛΕΥΙΤΙΚΟΝ ΒΙΒΛΙΟΝ» à do livro dos Números. O livro tem 4 partes (a 1.ª é «Ὅτι Χριστοῦ τὸ πάθος σωτήριον», as outras com títulos «Περὶ…»); o corte em partes
é pelos títulos e pela pontuação pela LXX (4-gramas), e o capítulo de cada parte, lido da pontuação e conferido. De adoratione (PG 68, cirilo-deadoratione.pdf.txt):
falas {ΚΥΡ.}/{ΠΑΛΛ.} com ≥ 12 4-gramas da LXX do capítulo e ≥ 40% do mais citado (no máximo 3): APROXIMADO.
"""
import bisect, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C
import _levitico_gregos as G

UG = C.khazarzar_url('Cyril of Alexandria_PG 68-77', 'Glaphyra in Pentateuchum.pdf')
if not os.path.exists(C.caminho('cirilo-glaphyra.pdf.txt')):
    C.baixar(UG, 'cirilo-glaphyra.pdf', minimo=1000)
T = unicodedata.normalize('NFC', '\n'.join(C.pdf_linhas('cirilo-glaphyra.pdf')))
ini = T.find('ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΟ ΛΕΥΙΤΙΚΟΝ ΒΙΒΛΙΟΝ')
fim = T.find('ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΟΥΣ ΑΡΙΘΜΟΥΣ ΒΙΒΛΙΟΝ')
assert 0 < ini < fim
TT = T[ini:fim]
marcas = [(m.start(), int(m.group(1))) for m in re.finditer(r'\b69\.(\d{3,4})\b', T[:fim])]
mp = [p - ini for p, c in marcas]


def col69(p):
    k = bisect.bisect_right(mp, p) - 1
    return marcas[k][1] if k >= 0 else 540


# partes: (começo no texto [título], rótulo, capítulos NV). Fim de cada parte = começo da seguinte.
TIT = [(0, 'a Paixão de Cristo como sacrifício de salvação: o holocausto, a oblação, o sacrifício de comunhão (gordura, rins, fígado), o sacrifício pelo pecado e o sangue', 'I, II', None),
       ('Περὶ τοῦ καθαρισμοῦ τῆς', 'a purificação do leproso: as duas aves, o cedro, o escarlate, o hissopo (Lv 14,1-32)', None, None),
       ('Περὶ τῆς τῶν Ἰουδαίων Συναγωγῆς', 'a Sinagoga dos judeus caída por incredulidade: a lepra da casa (Lv 14,33-57)', None, None),
       ('Περὶ τοῦ μὴ εἰσέρχεσθαι τὸν Ἀαρὼν', 'Aarão não entra a todo tempo no Santo dos Santos: o dia da expiação, os dois bodes (Lv 16)', None, None)]
cortes = []
for t, *_ in TIT:
    cortes.append(0 if t == 0 else re.search(r'\s+'.join(re.escape(w) for w in t.split()), TT).start())
cortes.append(len(TT))
# a 1.ª parte divide-se por pontuação (Lv 1–2 | 3 | 6, 17); as demais ficam inteiras
P1 = TT[:cortes[1]]
segs, _ = G.cortar_monotonico(P1.replace('\n', ' '), 900, caps=list(range(1, 10)) + [17], troca=5)
sub = G.agrupar(segs)
print('Glaphyra, parte 1 (pontuação monotônica):', [(a, b, c) for a, b, c in sub])
PARTES = []  # (a, b, rótulo, [caps])
cap1 = {0: [1, 2], 1: [3], 2: [6], 3: [17]}
# sub tem, na ordem, os blocos de capítulos 2, 3, 6; mapeia por ordem
for k, (a, b, c) in enumerate(sub):
    rot = ['a Paixão de Cristo como sacrifício: o holocausto e a oblação (Lv 1–2); Cirilo abre com a morte, a vida e Cristo «primícias»',
           'o sacrifício de comunhão (Lv 3): a gordura que cobre as entranhas, os rins, o lóbulo do fígado, em figura de Cristo',
           'o sacrifício pelo pecado e a parte dos sacerdotes (Lv 4–7, sobretudo 6): Cristo vítima por nós, comida e santificação',
           'a proibição do sangue e da gordura (Lv 17, com Lv 3 e 7) e a Páscoa dos santos: o fim da parte dos sacrifícios'][min(k, 3)]
    PARTES.append((a, b, rot, cap1[min(k, 3)]))
PARTES += [(cortes[1], cortes[2], TIT[1][1], [14]), (cortes[2], cortes[3], TIT[2][1], [14]), (cortes[3], cortes[4], TIT[3][1], [16])]
for a, b, rot, caps in PARTES:
    pt = sorted(C.pontuar(TT[a:b]).items(), key=lambda x: -x[1])[:4]
    print(f'  {a}-{b} → Lv {caps}: LXX {pt}')
por = {c: [] for c in C.CAPS}
for a, b, rot, caps in PARTES:
    for cap in caps:
        por[cap].append((a, b, rot))
n_arq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, 'gregos-cirilo', 'Cirilo de Alexandria, Glaphyra in Leviticum (PG 69, 539–590): sem parte sobre este capítulo (comenta só sacrifícios, lepra e o dia da expiação).')
        continue
    partes = por[cap]
    corpo = '\n\n'.join(f'**[Glaphyra in Leviticum, PG 69, {col69(a)}–{col69(b - 1)}: {rot}]**\n\n{TT[a:b].strip()}' for a, b, rot in partes)
    cs = [col69(x) for a, b, r in partes for x in (a, b - 1)]
    campos = {
        'Autor': 'São Cirilo de Alexandria (c. 376–444)',
        'Obra': 'Glaphyra in Leviticum (Glaphyra in Pentateuchum, livro do Levítico: «Comentários elegantes»)',
        'Passagem': f'Lv {cap}; ' + '; '.join(p[2][:80] for p in partes),
        'Edição': f'PG 69, {min(cs)}–{max(cs)} (o Levítico: PG 69, 539–590)',
        'Fonte': UG,
        'Cobre': 'APROXIMADO: o livro do Levítico das Glaphyra, em 4 partes (sacrifícios, purificação do leproso, a lepra da casa, o dia da expiação); a parte dos sacrifícios corta-se por pontuação pela LXX e vale por ±1 unidade',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('A Glaphyra não segue o texto versículo a versículo: cada parte é uma leitura espiritual de uma passagem. Lv 1–2 e 4–7 só têm, como parte própria, a primeira (sacrifícios), '
            'e Lv 14 tem duas (a purificação do leproso e a lepra da casa). A 1.ª parte entra inteira ou cortada por pontuação da LXX (aproximado). Colunas da PG pelos marcadores «69.NNN» do PDF; '
            'o PDF segue a ed. de Migne (PG 69). Texto grego com acentos e ligaduras do PDF.')
    C.gravar(cap, 'cirilo-glaphyra-in-leviticum', 'São Cirilo de Alexandria, Glaphyra in Leviticum', campos, corpo, nota)
    n_arq += 1
print('Glaphyra:', n_arq, 'arquivos')

# ------------------------------------------------------------------ De adoratione (as falas que citam o Levítico)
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
    pt = C.pontuar(u)
    for cap in G.principais(pt, minimo=12, rel=0.4, maxn=3):
        pa[cap].append((a, u, pt[cap]))
n2 = 0
for cap in C.CAPS:
    partes = pa[cap]
    if not partes:
        C.ausente(cap, 'gregos-cirilo', 'Cirilo de Alexandria, De adoratione: nenhuma fala cita este capítulo em quantidade (≥ 12 4-gramas da LXX).')
        continue
    corpo = '\n\n'.join(f'**[De adoratione, PG 68, {col68(a)}; {n} 4-gramas da LXX de Lv {cap}]**\n\n{u.strip()}' for a, u, n in partes)
    cs = [col68(a) for a, u, n in partes] + [int(x) for x in re.findall(r'\b68\.(\d{3,4})\b', corpo)]
    campos = {
        'Autor': 'São Cirilo de Alexandria (c. 376–444)',
        'Obra': 'De adoratione et cultu in spiritu et veritate (as falas que citam o Levítico)',
        'Passagem': f'Lv {cap}; {len(partes)} fala(s) do diálogo com Paládio, PG 68, ' + ', '.join(str(x) for x in sorted(set(col68(a) for a, u, n in partes))),
        'Edição': f'PG 68, {min(cs)}–{max(cs)} (a obra: PG 68, 133–1125)',
        'Fonte': UA,
        'Cobre': 'APROXIMADO: só as falas com ≥ 12 4-gramas da LXX deste capítulo (e ≥ 40% do capítulo mais citado na fala); alusões sem citação ficam de fora',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Seleção por pontuação pela LXX do Levítico. A fala inteira entra (pode ser longa; cortar o trecho do capítulo). O De adoratione (livros XI–XVII sobretudo) usa o Levítico '
            'para o culto, os sacrifícios, o sacerdócio, a lepra, as purificações, as festas e o jubileu como figuras em Cristo. Falas que citam também passagens paralelas do Êxodo, Números '
            'e Deuteronômio podem entrar por semelhança. Texto da PG 68 (khazarzar), colunas pelos marcadores «68.NNN».')
    C.gravar(cap, 'cirilo-de-adoratione-levitico', 'São Cirilo de Alexandria, De adoratione (trechos sobre o Levítico)', campos, corpo, nota)
    n2 += 1
    print(f'Lv {cap:2d}: {len(partes)} falas, {len(corpo)//1024 or 1} KB')
print('De adoratione:', n2, 'arquivos')
C.gravar_extras('gregos-cirilo')
C.finalizar()
