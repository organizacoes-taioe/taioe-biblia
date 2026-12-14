"""São Cirilo de Alexandria, Fragmenta in libros Regum, «Βιβλὸς Δʹ» = II Reis (4 Reinos; PG 69, 693–696), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2rs-gregos-cirilo.py

PDF «Fragmenta in libros Regum.pdf» (pasta Cyril of Alexandria_PG 68-77 da «Ψηφιακή Πατρολογία»; khazarzar fora do ar em 12/2026; cópia do Wayback Machine de 2024; cache cirilo-reg.pdf, 216 KB;
o baixar acha o arquivo em cache/2samuel). Catena de 9 fragmentos curtos no livro Δʹ (≈4 KB), cada um sob o lema bíblico (a LXX, 4 Reinos), repartidos pelo lema em LEMAS.
A PG marca as colunas no texto («69.696»); o rodapé do PDF («Fragmenta in libros Regum 69.696.30 to …») é tirado do texto.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_gregos as G, _2reis_comum as C
import urllib.parse as up

PASTA, ARQ = 'Cyril of Alexandria_PG 68-77', 'Fragmenta in libros Regum.pdf'
U = C.khazarzar_url(PASTA, ARQ)
WBU = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/' + up.quote(ARQ)
G.garantir(WBU, 'cirilo-reg.pdf', minimo=500)
L = C.pdf_linhas('cirilo-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΒΙΒΛΟΣ Δ'))
t = ' '.join(L[a + 1:])
t = re.sub(r'Fragmenta in libros Regum \d+\.\d+(?:\.\d+)? to Fragmenta in libros Regum', '', t)
LEMAS = [('Καὶ νῦν ἔλαβες τὸ ἀργύριον', 5, '2 Rs 5,26: «agora recebeste a prata» (Giezi; o anúncio sem desvio, Mt 10 e Lc 10)'),
         ('Καὶ ἐκληρονόμησαν τὴν Σαμάρειαν', 17, '2 Rs 17,24: os colonos de Samaria e os leões'),
         ('Ἐβασίλευσεν Ἐζεκίας υἱὸς Ἀχὰζ', 18, '2 Rs 18,1: Ezequias (e a lepra de Ozias, 2 Cr 26)'),
         ('Ποῦ ἔστιν ὁ Θεὸς Αἰμάθ', 18, '2 Rs 18,34: «onde está o deus de Emat?» (a blasfêmia do Rabsaces)'),
         ('Διέῤῥηξε τὰ ἱμάτια αὐτοῦ', 19, '2 Rs 19,1: Ezequias rasga as vestes'),
         ('Ἔκοψα τὸ μέγεθος τῆς κέδρου', 19, '2 Rs 19,23: «cortei a altura dos cedros»'),
         ('Καὶ θήσω, φησὶ, τὰ ἄγκιστρά μου', 19, '2 Rs 19,28: «porei meu anzol em tuas narinas»'),
         ('Καὶ ὑπερασπιῶ', 19, '2 Rs 19,34: «protegerei esta cidade por mim»'),
         ('Καὶ ἐξῆλθεν ἄγγελος Κυρίου', 19, '2 Rs 19,35: o anjo fere 185 mil assírios')]
pos = []
for lem, cap, rot in LEMAS:
    p = t.find(lem)
    assert p >= 0, lem
    pos.append((p, cap, rot))
assert pos == sorted(pos), 'ordem'
FR = []
for k, (p, cap, rot) in enumerate(pos):
    fim = pos[k + 1][0] if k + 1 < len(pos) else len(t)
    FR.append((cap, rot, re.sub(r'\s+', ' ', t[p:fim]).strip()))
for cap in C.CAPS:
    fs = [(r, x) for c, r, x in FR if c == cap]
    if not fs:
        C.ausente(cap, 'gregos-cirilo', 'Cirilo de Alexandria, Fragmenta in libros Regum (livro Δʹ, 9 fragmentos): nenhum sob lemas deste capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Cirilo, Fragm. in Regum IV: {r}]**\n\n{x}' for r, x in fs)
    campos = {'Autor': 'São Cirilo de Alexandria (c. 376–444)', 'Obra': 'Fragmenta in libros Regum (ἐκ τῆς ἑρμηνείας… εἰς τὰς Βασιλειῶν βίβλους), livro Δʹ = II Reis',
              'Passagem': f'2 Rs {cap}; ' + '; '.join(r.split(':')[0] for r, _ in fs), 'Edição': 'PG 69, 693–696 (as colunas aparecem no texto, «69.696»)',
              'Fonte': U + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + WBU + ')',
              'Cobre': 'os fragmentos de catena de Cirilo sob lemas deste capítulo (lema → capítulo, certo; só os versículos comentados)', 'Oriental': 'sim', 'Língua': 'grc'}
    nota = 'Catena: cada fragmento vem sob o lema bíblico e a rubrica «{Κυρίλλου.}»; o do lema de Ezequias (18,1) traz um trecho sobre a lepra de Ozias (2 Cr 26). Hifens e espaços no meio de palavras são da digitação.'
    C.gravar(cap, 'cirilo-fragmenta-in-regna', 'São Cirilo de Alexandria, Fragmenta in libros Regum (II Reis)', campos, corpo, nota)
    print(f'2 Rs {cap}: {len(fs)} fragmentos')
C.pista(5, 'gregos-cirilo', 'Cirilo de Alexandria, Comm. in Lucam 4,27 (Naamã, o sírio, e Eliseu: o leproso estrangeiro curado) e In Ioh.; não varridos.')
C.pista(2, 'gregos-cirilo', 'Cirilo de Alexandria, De adoratione e Glaphyra, Comm. in Lucam 9,54 (Elias e o fogo, 2 Rs 1) e 9,8: citam Elias e Eliseu; não varridos.')
C.pista(18, 'gregos-cirilo', 'Cirilo de Alexandria, Comm. in Isaiam 36–37 (Ezequias, Senaquerib e Rabsaces, paralelo de 2 Rs 18–19): não varrido; é o comentário mais próximo.')
C.pista(19, 'gregos-cirilo', 'Cirilo de Alexandria, Comm. in Isaiam 37 (o anjo e os assírios, a oração de Ezequias), paralelo de 2 Rs 19: não varrido.')
C.gravar_extras('gregos-cirilo')
C.finalizar()
