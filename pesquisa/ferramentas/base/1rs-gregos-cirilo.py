"""São Cirilo de Alexandria, Fragmenta in libros Regum, «Βιβλὸς Γʹ» = I Reis (3 Reinos; PG 69, 689–693), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-gregos-cirilo.py

PDF «Fragmenta in libros Regum.pdf» (pasta Cyril of Alexandria_PG 68-77 da «Ψηφιακή Πατρολογία»; khazarzar fora do ar em 12/2026; cópia do Wayback Machine de 2024; cache cirilo-reg.pdf, 216 KB;
o baixar acha o arquivo em cache/2samuel). Catena de 12 fragmentos curtos no livro Γʹ, cada um sob o lema bíblico (a LXX, 3 Reinos), repartidos pelo lema em LEMAS.
A PG marca as colunas no texto («69.689»). Os dois últimos (Θεὸς ὀρέων; Πάταξόν με) são de 1 Rs 20 (NV; na LXX 21).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
import urllib.parse as up

PASTA, ARQ = 'Cyril of Alexandria_PG 68-77', 'Fragmenta in libros Regum.pdf'
U = C.khazarzar_url(PASTA, ARQ)
WBU = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/' + up.quote(ARQ)
C.baixar(WBU, 'cirilo-reg.pdf', minimo=500)
L = C.pdf_linhas('cirilo-reg.pdf')
a = next(i for i, l in enumerate(L) if l.startswith('ΒΙΒΛΟΣ Γ'))
b = next(i for i, l in enumerate(L) if l.startswith('ΒΙΒΛΟΣ Δ'))
t = ' '.join(L[a + 1:b])
LEMAS = [('Καὶ ὁ βασιλεὺς Δαβὶδ πρεσβύτερος', 1, '1 Rs 1,1: Davi velho'), ('Καὶ δώσεις τῷ δούλῳ σου καρδίαν', 3, '1 Rs 3,9: «um coração que ouça» (o leme da alma)'),
         ('Καὶ ἤρεσεν ἐνώπιον Κυρίου', 3, '1 Rs 3,10: agradou ao Senhor o pedido de Salomão'), ('Καὶ ἃ οὐκ ᾐτήσω δέδωκά σοι', 3, '1 Rs 3,13: «o que não pediste»'),
         ('Τοῦ εἶναι τοὺς ὀφθαλμούς σου ἠνεῳγμένους', 8, '1 Rs 8,29: «teus olhos abertos» sobre este templo (antropomorfismos)'),
         ('Ἡ δὲ βασίλισσα Σαβὰ', 10, '1 Rs 10,1: a rainha de Sabá (de Cirilo sobre Lucas)'), ('Τότε ᾠκοδόμησε Σολομὼν ὑψηλὸν', 11, '1 Rs 11,7: o altar a Camos'),
         ('Καὶ ὠργίσθη Κύριος ἐπὶ Σολομὼν', 11, '1 Rs 11,9: a ira do Senhor; o reino rasgado'), ('Καὶ ἐβουλεύσατο ὁ βασιλεὺς καὶ ἐπορεύθη', 12, '1 Rs 12,28: Jeroboão e os bezerros'),
         ('Καὶ ἀμπελὼν εἷς ἦν τῷ Ναβουθαί', 21, '1 Rs 21,1: a vinha de Nabot (Israel, a Sinagoga, Emanuel)'), ('Θεὸς ὀρέων Θεὸς Ἰσραήλ', 20, '1 Rs 20,28: «o Deus dos montes»'),
         ('Καὶ εὑρίσκει ἄνθρωπον ἄλλον', 20, '1 Rs 20,35-36: «fere-me»; a obediência à palavra do Senhor')]
t = t.replace('ἀμπελὼν εἶς ἦν', 'ἀμπελὼν εἷς ἦν')  # a digitação traz «εἶς»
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
        C.ausente(cap, 'gregos-cirilo', 'Cirilo de Alexandria, Fragmenta in libros Regum (livro Γʹ, 12 fragmentos): nenhum sob lemas deste capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Cirilo, Fragm. in Regum III: {r}]**\n\n{x}' for r, x in fs)
    campos = {'Autor': 'São Cirilo de Alexandria (c. 376–444)', 'Obra': 'Fragmenta in libros Regum (ἐκ τῆς ἑρμηνείας… εἰς τὰς Βασιλειῶν βίβλους), livro Γʹ = I Reis',
              'Passagem': f'1 Rs {cap}; ' + '; '.join(r.split(':')[0] for r, _ in fs), 'Edição': 'PG 69, 689–693 (as colunas aparecem no texto, «69.689»)',
              'Fonte': U + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + WBU + ')',
              'Cobre': 'os fragmentos de catena de Cirilo sob lemas deste capítulo (lema → capítulo, certo; só os versículos comentados)', 'Oriental': 'sim', 'Língua': 'grc'}
    nota = 'Catena: cada fragmento vem sob o lema bíblico e a rubrica «{Κυρίλλου.}»; o da rainha de Sabá é extrato do comentário a Lucas. Hifens e espaços no meio de palavras são da digitação.'
    C.gravar(cap, 'cirilo-fragmenta-in-regna', 'São Cirilo de Alexandria, Fragmenta in libros Regum (I Reis)', campos, corpo, nota)
    print(f'1 Rs {cap}: {len(fs)} fragmentos')
C.pista(17, 'gregos-cirilo', 'Cirilo de Alexandria, Comm. in Lucam (4,25-26: Elias e a viúva de Sarepta, a fome de três anos e meio) e Glaphyra/De adoratione citam Elias (1 Rs 17–19): não varridos.')
C.pista(19, 'gregos-cirilo', 'Cirilo de Alexandria, Comm. in Ioh. e in Lucam (9,30-33) e Comm. in Os.: Elias em Horeb e no Tabor; não varridos.')
C.pista(3, 'gregos-cirilo', 'Cirilo de Alexandria, Thesaurus/Comm. in Lucam 11,31 (a rainha do Sul, Salomão): ver 1 Rs 10; sobre o pedido de Salomão (1 Rs 3), não varrido.')
C.gravar_extras('gregos-cirilo')
C.finalizar()
