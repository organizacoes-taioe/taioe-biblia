"""Peças menores: fragmentos de São Cirilo e de «Gregório Taumaturgo», a homilia de Crisóstomo sobre Jr 10,23, as sinopses gregas
e as pistas do grupo. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-gregos-extras.py"""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')
U = lambda s: unicodedata.normalize('NFC', s)

# Cirilo: cada fragmento começa no lema (primeiras palavras conferidas no texto)
t = U('\n'.join(G.do_cache('esdras/cir-Fragmenta-in-Jeremiam.pdf.txt')))
P = G.palavras(t); w = [p[0] for p in P]
ANC = [(3, 'Οντως εις ψευδος'), (4, 'οτι εκλειπει η ψυχη'), (5, 'περιδραμετε εν ταις'), (6, 'Προς τινα λαλησω'), (7, 'Ουχι ορας τι αυτοι'),
       (8, 'Οσια δη ουν τετιμωρηνται'), (11, 'Ελαιαν ωραιαν'), (16, 'Προς σε εθνη'), (17, 'Και εσται ως το ξυλον'), (18, 'Ιδου ως ο πηλος'),
       (23, 'Ουκ ιδου οι λογοι'), (34, 'Και υπεστρεψατε'), (42, 'Εαν υμεις δωτε'), (44, 'Του επιστρεψαι'), (46, 'Ιδου εγω εκδικω'),
       (49, 'Και αγγελους εις εθνη'), (51, 'Ιατρευσαμεν την βαβυλωνα')]
pos, falta = [], []
de = 0
for c, fr in ANC:
    q = G.norm(fr)
    i = next((i for i in range(de, len(w) - len(q)) if w[i:i + len(q)] == q), None)
    if i is None:
        falta.append(c)
        continue
    pos.append((P[i][1], c)); de = i + 1
feitos = []
for k, (a, c) in enumerate(pos):
    seg = t[0 if k == 0 else a:pos[k + 1][0] if k + 1 < len(pos) else len(t)].strip()
    if k:
        seg = seg
    C.gravar(c, 'cirilo-fragmenta-in-jeremiam', 'São Cirilo de Alexandria, Fragmenta in Jeremiam',
             G.campos('São Cirilo de Alexandria (c. 376–444; fragmentos de catenas)', 'Fragmenta ex catenis in Ieremiam', G.passagem(c), 'PG 70, 1451–1458',
                      G.fonte('Cyril of Alexandria_PG 68-77', 'Fragmenta in Jeremiam.pdf'), 'o fragmento sobre o capítulo'), seg,
             'Cortado à mão pelos lemas; o primeiro versículo de um fragmento pode estar no fim do trecho anterior.')
    feitos.append(c)
G.registrar('jr-gregos-extras.py (cirilo)', 'Cirilo, fragmentos', feitos, len(feitos), f'âncoras não achadas: {falta}' if falta else '')

# Taumaturgo (atribuído)
t = '\n'.join(G.do_cache('2macabeus/taum-Fragmenta-in-Jeremiam.pdf.txt'))
k = t.index('Cap. x, 2.')
for c, seg in ((9, t[:k].strip()), (10, t[k:].strip())):
    C.gravar(c, 'gregorio-taumaturgo-fragmenta-in-jeremiam', 'Gregório Taumaturgo (atribuído), Fragmenta in Jeremiam',
             G.campos('São Gregório Taumaturgo (c. 213–c. 270; atribuição muito duvidosa)', 'Fragmenta in Jeremiam (catenas)', G.passagem(c), 'PG 10 (colunas a conferir)',
                      G.fonte('Gregorius Thaumaturgus_PG 10', 'Fragmenta in Jeremiam.pdf') + ' (pasta a conferir)', 'o que há sobre o capítulo'), seg,
             'Fragmentos sobre Jr 8,26 (= 9,8), 9 e 10,2; autoria não conferida.')

# Crisóstomo, homilia sobre Jr 10,23
t = '\n'.join(G.do_cache('jeremias/gregos/crisx-In-illud-Domine-non-est-in-homine.pdf.txt'))
C.gravar(10, 'crisostomo-homilia-non-est-in-homine', 'São João Crisóstomo, In illud: Domine, non est in homine via eius',
         G.campos('São João Crisóstomo (c. 349–407)', 'In illud: Domine, non est in homine via eius (homilia)', 'Jr 10,23', 'PG 56, 153–162',
                  G.fonte('John Chrysostom_PG 47-64', 'In illud Domine non est in homine.pdf'), 'a homilia inteira'), t)

# sinopses (livro inteiro, só no cap. 1)
def texto(rel):
    return U(' '.join(' '.join(G.do_cache(rel)).split()))


t = texto('cantico/ath-synopsis.pdf.txt')
a = re.search(r'Βιβλ\S+ κ\S* Ἱερεμ', t).start()
m = re.compile(r'Βιβλίον κ[αβγ]\S*').search(t, a + 20)
C.gravar(1, 'ps-atanasio-sinopse', 'Pseudo-Atanásio, Synopsis scripturae sacrae (Jeremias)',
         G.campos('Pseudo-Atanásio (séc. V–VI?)', 'Synopsis scripturae sacrae', 'Jr 1–52 (resumo do livro)', 'PG 28, 283–438',
                  G.fonte('Athanasius the Great of Alexandria_ PG 25-28', 'Synopsis scripturae sacrae.pdf'), 'o livro inteiro, em poucas linhas'),
         t[a:m.start() if m else a + 5000], 'Resumo geral do livro.')
t = texto('sabedoria/crys-synopsis.pdf.txt')
a = t.index('Σύνοψις τῶν τῷ προφήτῃ Ἱερεμίᾳ')
m = re.compile(r'Σύνοψις τῶν τῷ προφήτῃ|Σύνοψις τοῦ προφήτου|Σύνοψις τῶν τοῦ|Σύνοψις τ\S+ (?:Ἰεζεκι|Ἱεζεκι|Δανι)').search(t, a + 40)
fim = m.start() if m else len(t)
C.gravar(1, 'ps-crisostomo-sinopse', 'Pseudo-Crisóstomo, Synopsis scripturae sacrae (Jeremias)',
         G.campos('Pseudo-Crisóstomo (séc. VI?)', 'Synopsis scripturae sacrae', 'Jr 1–52 (resumo por assuntos)', 'PG 56 (colunas a conferir)',
                  G.fonte('John Chrysostom_PG 47-64', 'Synopsis scripturae sacrae.pdf'), 'a seção de Jeremias inteira'),
         t[a:fim], 'Recapitulação em tópicos; não cortada por capítulo. O texto digital pode acabar no meio do livro.')
print('sinopse crisostomo', fim - a, 'atanasio', (m.start() if m else 0))

P_ = lambda c, x: C.pista(c, 'ori', x)
P_(1, 'Sinopses pseudo-Atanásio e pseudo-Crisóstomo (seção de Jeremias, livro inteiro): no base do cap. 1.')
P_(1, 'Catena de Ghisleri (M. Ghislerius, In Ieremiam prophetam commentarii, Lyon 1623, 3 t.; dado de memória: conferir): não procurada nesta rodada.')
P_(1, 'Orientais: Afraates, São Tiago de Sarug e São Gregório de Narek não separados por capítulo (não há no cache texto deles com referência de capítulo).')
for c in range(1, 53):
    P_(c, 'Só pista (fora da comunhão com Roma; não vai ao site): Isho`dad de Merv, comentário a Jeremias (CSCO, ed. Van den Eynde); Dionísio bar Salibi; Teodoro bar Koni (Livro dos escólios). Dados de memória: conferir. Não cortados.')
C.gravar_extras('ori')
C.finalizar()
G.registrar('jr-gregos-extras.py', 'Taumaturgo, homilia Jr 10,23, sinopses, pistas', [1, 9, 10], 5, '')
print(feitos, falta)
