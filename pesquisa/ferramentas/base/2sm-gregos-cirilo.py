"""São Cirilo de Alexandria, Fragmenta in libros Regum, «Βιβλὸς Βʹ» = II Samuel (PG 69, 685–688), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-gregos-cirilo.py

PDF «Fragmenta in libros Regum.pdf» (pasta Cyril of Alexandria_PG 68-77 da «Ψηφιακή Πατρολογία»; khazarzar fora do ar em 12/2026; cópia do Wayback Machine de 2024; cache cirilo-reg.pdf, 216 KB).
É uma catena de ~20 fragmentos curtos por livro, cada um sob o lema bíblico (a LXX, 2 Reinos); o livro Βʹ = II Samuel: 14 fragmentos, repartidos pelo lema em MAPA.
A PG marca as colunas no texto («69.685»). O fragmento 14 («Καὶ ἔκλαυσε, καὶ οὕτως εἶπεν») é 2 Sm 19,1 hebr. = 18,33 LXX/Vg: entra no cap. 19 (NV) e na nota.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
import urllib.parse as up

PASTA, ARQ = 'Cyril of Alexandria_PG 68-77', 'Fragmenta in libros Regum.pdf'
U = C.khazarzar_url(PASTA, ARQ)
WBU = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/' + up.quote(ARQ)
C.baixar(WBU, 'cirilo-reg.pdf', minimo=500)
L = C.pdf_linhas('cirilo-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΒΙΒΛΟΣ Β'))
b = next(i for i, l in enumerate(L) if l.startswith('ΒΙΒΛΟΣ Γ'))
t = ' '.join(L[a + 1:b])
# lemas (começo de cada fragmento) -> capítulo NV, e rótulo
LEMAS = [('Καὶ ἐῤῥέθη τῷ Δαβὶδ', 5, '2 Sm 5,6-8: os cegos e coxos de Jebus'), ('Καὶ ἀπέστειλεν Δαβὶδ ἀγγέλους', 11, '2 Sm 11,4: Davi e Betsabeia; os santos que caem'),
         ('Καὶ εἶπε Δαβὶδ τῷ Νάθαν', 12, '2 Sm 12,13: «pequei contra o Senhor» (do comentário ao Sl 50)'), ('Καὶ γε ὁ υἱός σου', 12, '2 Sm 12,14: «morrerá o filho» (do comentário ao Salmo 37)'),
         ('Καὶ ἔλαβε τὸν στέφανον', 12, '2 Sm 12,30: a coroa de Melcom'), ('Καὶ Δαβὶδ ἀνέβαινε κλαίων', 15, '2 Sm 15,30: Davi sobe o Olivete chorando'),
         ('Διασκέδασον δὴ τὴν βουλὴν', 15, '2 Sm 15,31: «dissipa o conselho de Aquitofel»'), ('Καὶ ἰδοὺ εἰς ἀπαντὴν αὐτῷ Χουσί', 15, '2 Sm 15,32: Cusai'),
         ('Καὶ οὔτως ἔλεγε Σεμεῖ', 16, '2 Sm 16,7: Semei amaldiçoa'), ('Ὅτι Κύριος εἶπεν αὐτῷ καταρᾶσθαι', 16, '2 Sm 16,10: «o Senhor lhe disse que amaldiçoasse Davi»'),
         ('Καὶ εἶπεν Ἀχιτόφελ πρὸς', 17, '2 Sm 17,1: o conselho de Aquitofel e o de Cusai'), ('Καὶ ἔλαβεν ἡ γυνὴ καὶ διεπέτασε', 17, '2 Sm 17,19: a mulher e o poço'),
         ('Καὶ Ἀχιτόφελ εἶδεν ὅτι', 17, '2 Sm 17,23: Aquitofel se enforca'), ('Καὶ ἔκλαυσε, καὶ οὕτως εἶπεν', 19, '2 Sm 19,1 (hebr.) = 18,33 (LXX/Vg): o pranto de Davi por Absalão')]
import unicodedata
idx, plano = [], []
for k, ch in enumerate(t):
    for d in unicodedata.normalize('NFD', ch):
        if not unicodedata.combining(d):
            plano.append(d.lower().replace('ς', 'σ'))
            idx.append(k)
plano = ''.join(plano)


def N(x):
    return ''.join(d.lower().replace('ς', 'σ') for d in unicodedata.normalize('NFD', x) if not unicodedata.combining(d))


pos = []
for lem, cap, rot in LEMAS:
    q = N(lem).replace('ουτως', 'ο?υτως')
    m = re.search(re.escape(N(lem)).replace('ουτως', 'ου?τως') if False else re.escape(N(lem)).replace(r'\ ', r'\s+'), plano)
    assert m, lem
    pos.append((idx[m.start()], cap, rot))
assert pos == sorted(pos), 'ordem'
FR = []
for k, (p, cap, rot) in enumerate(pos):
    fim = pos[k + 1][0] if k + 1 < len(pos) else len(t)
    FR.append((cap, rot, re.sub(r'\s+', ' ', t[p:fim]).strip()))
for cap in C.CAPS:
    fs = [(r, x) for c, r, x in FR if c == cap]
    if not fs:
        continue
    corpo = '\n\n'.join(f'**[Cirilo, Fragm. in Regum II: {r}]**\n\n{x}' for r, x in fs)
    campos = {'Autor': 'São Cirilo de Alexandria (c. 376–444)', 'Obra': 'Fragmenta in libros Regum (ἐκ τῆς ἑρμηνείας… εἰς τὰς Βασιλειῶν βίβλους), livro Βʹ = II Samuel',
              'Passagem': f'2 Sm {cap}; ' + '; '.join(r.split(':')[0] for r, _ in fs), 'Edição': 'PG 69, 685–688 (as colunas aparecem no texto, «69.685»)',
              'Fonte': U + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + WBU + ')',
              'Cobre': 'os fragmentos de catena de Cirilo sob lemas deste capítulo (lema → capítulo, certo; só os versículos comentados)', 'Oriental': 'sim', 'Língua': 'grc'}
    nota = 'Catena: cada fragmento vem sob o lema bíblico e a rubrica «{Κυρίλλου.}»; dois deles são extratos dos comentários de Cirilo aos Salmos (rubrica «ἐκ τῆς εἰς τὸν νʹ ψαλμόν» etc.). Hifens e espaços no meio de palavras são da digitação.'
    C.gravar(cap, 'cirilo-fragmenta-in-regna', 'São Cirilo de Alexandria, Fragmenta in libros Regum (II Samuel)', campos, corpo, nota)
    print(f'2 Sm {cap}: {len(fs)} fragmentos')
C.pista(7, 'gregos-cirilo', 'Cirilo de Alexandria cita 2 Sm 7,14 («eu serei para ele pai») no De adoratione (PG 68) e nos comentários a Hebreus/Lucas: não varridos; nada sob 2 Sm 7 nos Fragmenta in Regna.')
C.gravar_extras('gregos-cirilo')
C.finalizar()
