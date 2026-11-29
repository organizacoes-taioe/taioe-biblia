"""Orígenes, textos GREGOS sobre Josué (khazarzar, «Ψηφιακή Πατρολογία»), por capítulo de Josué (NV): três arquivos.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-grc-origenes.py

Baixa UMA vez de https://khazarzar.skeptik.net/pgm/PG_Migne/Origenes_PG%2011-17/ (cache: origenes-*-jos.pdf, pequenos; ficam):
- «Adnotationes in Jesum filium Nave» (PG 17, 36–37; 1,5 KB): três escólios com «ΚΕΦ. Γʹ/ʹ/Ηʹ. Στίχ.»: Js 3,14 (3), Js 6 (a numeral do capítulo
  sumiu do PDF: pelo lema «Κεκράξατε» é Js 6,16, e a pergunta sobre o anátema de Jericó é Js 6,17) e Js 8 (8,2 e 8,18).
- «Selecta in Jesum Nave» (PG 12, 820–824; 6 KB): glosas de cadeia sobre Js 1, 2, 4, 5, 6 e 14, uma a uma; cortadas à mão pelas frases iniciais.
- «In Jesu Nave homiliae» (27 KB): **fragmentos gregos das homilias de Orígenes sobre Josué** (os mesmos que a catena de Procópio traz), com a
  paginação da ed. Baehrens (GCS 30; o número solto «291», «406» é a página da GCS, com «.20» = linha 20 da página). O PDF dá só os fragmentos
  conservados em grego (Js 1–4, 13–22); o texto completo das homilias é o latim de Rufino (outro script, `js-lat-origenes.py`). Cada trecho vai ao
  capítulo pela tabela PAG abaixo (leitura do assunto de cada faixa de páginas; confere com a tabela homilia → Js do script latino).
Atribuição a Orígenes: as Adnotationes e a Selecta são escólios de cadeia, de atribuição incerta; os fragmentos das homilias são dele (ou de
Rufino/da cadeia?): no site, «Orígenes (fragmento grego)». Orígenes não é santo: escrever «Orígenes».
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

PASTA = 'Origenes_PG 11-17'
U_ADN = C.khazarzar_url(PASTA, 'Adnotationes in Jesum filium Nave.pdf')
U_SEL = C.khazarzar_url(PASTA, 'Selecta in Jesum Nave.pdf')
U_HOM = C.khazarzar_url(PASTA, 'In Jesu Nave homiliae.pdf')
C.baixar(U_ADN, 'origenes-adn-jos.pdf', minimo=500)
C.baixar(U_SEL, 'origenes-sel-jos.pdf', minimo=500)
C.baixar(U_HOM, 'origenes-hom-jos.pdf', minimo=500)
RODAPE = re.compile(r'Ερευνητικό έργο.*?ελεύθερη χρήση[^\n]*\n', re.S)


def limpo(nome):
    t = RODAPE.sub('', C.pdf_texto(nome))
    t = re.sub(r'\n\d{1,2}\n', '\n', t)  # número de página do PDF
    return unicodedata.normalize('NFC', t)


por = {c: [] for c in C.CAPS}  # cap -> [(obra, ref, texto)]

# ----------------------------------------------------------------- Adnotationes
A = limpo('origenes-adn-jos.pdf').split('\n', 2)[2]
A = re.sub(r'\s+', ' ', A).strip()
m = [(x.start(), x.group(0)) for x in re.finditer(r'ΚΕΦ\.', A)]
cortes = [x for x, _ in m] + [len(A)]
ADN = [(3, 'ΚΕΦ. Γʹ (Js 3,14)'), (6, 'Js 6 (numeral do capítulo ilegível no PDF; lemas 6,16-17)'), (8, 'ΚΕΦ. Ηʹ (Js 8,2 e 8,18)')]
assert len(m) == 3, m
for (cap, ref), a, b in zip(ADN, cortes, cortes[1:]):
    por[cap].append(('Adnotationes in Jesum filium Nave (PG 17, 36–37)', ref, A[a:b].strip()))

# ----------------------------------------------------------------- Selecta
S = limpo('origenes-sel-jos.pdf').split('\n', 2)[2]
S = re.sub(r'\s+', ' ', S).strip()
SEL = [('Σὺ, καὶ πᾶς ὁ λαὸς οὗτος', [1], 'Js 1,2-3 (com uma glosa sobre Hai e Acã)'), ('Καὶ εἰσήλθοσαν εἰς', [2], 'Js 2 (Raab, os espias, o fio de linho, os três dias)'),
       ('Τετράκις μύριοι εὔζωνοι', [4], 'Js 4,13'), ('Ποίησόν σοι μαχαίρας', [5], 'Js 5,2 (a circuncisão, as facas de pedra)'),
       ('Ἐγὼ ἀρχιστράτηγος', [5], 'Js 5,14 (o chefe do exército do Senhor)'), ('Πορευόμενοι καὶ σαλπίζοντες', [6], 'Js 6 (as trombetas, o grito, «Ozã»)'),
       ('Ἔτι σήμερον ἰσχύω', [14], 'Js 14,11 (Caleb)')]
pos = []
for ini, caps, ref in SEL:
    i = S.find(unicodedata.normalize('NFC', ini))
    assert i >= 0, ini
    pos.append(i)
assert pos == sorted(pos), pos
for (ini, caps, ref), a, b in zip(SEL, pos, pos[1:] + [len(S)]):
    txt = S[a:b].strip()
    for cap in caps:
        por[cap].append(('Selecta in Jesum Nave (PG 12, 820–824)', ref, txt))
C.pista(7, 'js-grc-origenes', 'Orígenes (escólio), Selecta in Jesum Nave, PG 12, 820: no escólio sobre Js 1,3 há uma frase sobre Hai e Acã («Ἀντέστησαν οἱ ἐπὶ τῆς Γαῒ διὰ τὴν τοῦ Ἀχὰρ παρανομίαν») '
        '(texto em josue/001/base/origenes-escolios-gregos-josue.md).')

# ----------------------------------------------------------------- Homiliae (fragmentos gregos, paginação da GCS)
H = limpo('origenes-hom-jos.pdf').split('\n', 1)[1]
H = re.sub(r'\s+', ' ', H).strip()
ult, marcas = 289, []
for mm in re.finditer(r'(?<![\d.])(\d{3})(\.\d+)?(?=\s)', H):
    n = int(mm.group(1))
    if ult < n <= 470 and n - ult <= 100:
        marcas.append((mm.start(), n))
        ult = n
PAG = [(290, 297, [1], 'Js 1,1-4 (Moisés morreu; o sol de Josué; o deserto e o Antilíbano)'), (298, 304, [1], 'Js 1,12-18 (Rúben, Gad e a meia tribo; as duas tribos e meia)'),
       (305, 307, [2], 'Js 2 (Raab)'), (308, 311, [3], 'Js 3 (a travessia do Jordão)'), (312, 312, [3, 4], 'Js 3–4 (a travessia no décimo dia do mês)'),
       (394, 405, [13], 'Js 13,1-6 («Josué estava velho»; a terra que ficou por conquistar)'), (406, 410, [14], 'Js 14,1-15 (as sortes; Caleb)'),
       (411, 414, [15], 'Js 15 (os limites de Judá)'), (415, 427, [14, 15], 'Homilia XX: Js 14,6-15 e 15,13-19 (o consolo ao leitor; Caleb, Hebron, Axa)'),
       (428, 429, [15], 'Js 15,63 (os jebuseus até hoje)'), (430, 432, [16], 'Js 16,10 (o cananeu em Gazer)'), (433, 436, [16, 17], 'Js 16,10; 17,13 (as três vezes do cananeu)'),
       (437, 438, [17], 'Js 17,16-18 (os carros de ferro)'), (439, 447, [18], 'Js 18 (a assembleia em Silo; as sortes)'),
       (448, 451, [19], 'Js 19,42-50 (o amorreu em Elom; a parte de Josué)'), (452, 459, [21], 'Js 21 (as sortes dos levitas)'),
       (460, 470, [22], 'Js 22 (o altar dos de além do Jordão)')]
runs = {}
for k, (p, n) in enumerate(marcas):
    fim = marcas[k + 1][0] if k + 1 < len(marcas) else len(H)
    runs[n] = H[p:fim].strip()
cob = set()
for (a, b, caps, ref) in PAG:
    ns = [n for n in sorted(runs) if a <= n <= b]
    if not ns:
        continue
    txt = ' '.join(runs[n] for n in ns)
    if a == 290:  # o começo (antes do primeiro marcador) é a p. 290
        txt = H[:marcas[0][0]].strip() + ' ' + txt
    cob.update(ns)
    for cap in caps:
        por[cap].append((f'In Jesu Nave homiliae, fragmentos gregos (GCS 30, pp. {ns[0]}–{ns[-1]})', ref, txt))
    if a == 290:  # a frase do sol (p. 293) também vale para Js 10,12
        pass
sol = runs[293]
por[10].append(('In Jesu Nave homiliae, fragmento grego (GCS 30, p. 293)', 'Js 10,12-14 («Pare, ó sol»), comparado a Moisés e ao Josué de Cristo', sol))
perdidos = [n for n in runs if n not in cob and n != 293]
print('marcadores não usados (páginas fora das faixas):', perdidos)

n_arq = 0
for cap in C.CAPS:
    ps = por[cap]
    if not ps:
        C.ausente(cap, 'js-grc-origenes', 'Orígenes (grego): Adnotationes, Selecta e fragmentos das homilias sobre Josué não têm nada deste capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Orígenes, {o}: {r}]**\n\n{t}' for o, r, t in ps)
    obras = sorted(set(o.split(' (')[0].split(',')[0] for o, r, t in ps))
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253), escólios de cadeia e fragmentos gregos das homilias',
        'Obra': 'Adnotationes e Selecta in Jesum Nave; fragmentos gregos das Homiliae in Jesu Nave',
        'Passagem': f'Js {cap}; ' + '; '.join(sorted(set(o.split(' (')[0] for o, r, t in ps))),
        'Edição': 'PG 17, 36–37 (Adnotationes); PG 12, 820–824 (Selecta); GCS 30, Baehrens 1921 (os fragmentos das homilias, paginação da GCS)',
        'Fonte': f'{U_SEL} ; {U_ADN} ; {U_HOM}',
        'Cobre': 'os escólios e fragmentos gregos que tratam deste capítulo (atribuição de capítulo pela leitura do assunto)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Texto grego da «Ψηφιακή Πατρολογία» (Univ. do Egeu, 2006; uso livre com a fonte indicada). As Adnotationes e a Selecta são glosas de cadeia: a atribuição a '
            'Orígenes é incerta. Os fragmentos das homilias trazem a paginação da GCS (número solto = página; «.20» = linha 20); o texto completo das homilias é o latim '
            'de Rufino (arquivo origenes-homilias-in-iesu-nave.md). Cuidado: o mesmo grego aparece na catena de Procópio de Gaza (citar Orígenes).')
    C.gravar(cap, 'origenes-escolios-gregos-josue', 'Orígenes, escólios e fragmentos gregos sobre Josué', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {[r[:25] for o, r, t in ps][:4]}  {sum(len(t) for o, r, t in ps)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('js-grc-origenes')
C.finalizar()
