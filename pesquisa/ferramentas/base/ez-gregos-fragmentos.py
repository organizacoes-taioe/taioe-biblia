"""Peças menores: fragmentos de São Cirilo de Alexandria (PG 70), a «Significatio in Ezechielem» (atribuída a São Gregório),
a homilia 1 de Pseudo-Macário (o carro, Ez 1) e as sinopses pseudo-Atanásio e pseudo-Crisóstomo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-gregos-fragmentos.py"""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
G = importlib.import_module('ez-gregos-comum')
U = lambda s: unicodedata.normalize('NFC', s)


def texto(rel):
    return U(' '.join(' '.join(G.do_cache(rel)).split()))


t = texto('esdras/cir-Fragmenta-in-Ezechielem.pdf.txt')
ANC = [(1, 'Καὶ τέσσαρες πτέρυγες'), (7, 'Καὶ ἔσονται ἐπὶ τῶν'), (14, 'Καὶ ἐὰν ὦσιν οἱ τρεῖς'), (17, 'Καὶ λήψομαι ἐγὼ'), (20, 'Καὶ ἐγὼ ἔδωκα αὐτοῖς'), (34, 'Ἰδοὺ τὸ γάλα')]
pos = [(t.index(U(a)), c) for c, a in ANC]
for k, (a, c) in enumerate(pos):
    seg = t[a:pos[k + 1][0] if k + 1 < len(pos) else len(t)].strip()
    C.gravar(c, 'cirilo-fragmenta-in-ezechielem', 'São Cirilo de Alexandria, Fragmenta in Ezechielem',
             G.campos('São Cirilo de Alexandria (c. 376–444; fragmentos de catenas)', 'Fragmenta ex catenis in Ezechielem', f'Ez {c}', 'PG 70, ~col. 1457–1462 (conferir)',
                      G.fonte('Cyril of Alexandria_PG 68-77', 'Fragmenta in Ezechielem.pdf'), 'o fragmento sobre o capítulo'), seg, 'Cortado à mão pelos lemas.')

t = texto('genesis/gregos/corpus4/Gregory__Significatio in Ezechielem.txt')
C.gravar(1, 'gregorio-significatio-in-ezechielem', 'São Gregório de Nazianzo (atribuído), Significatio in Ezechielem',
         G.campos('São Gregório de Nazianzo (atribuído; autenticidade muito duvidosa)', 'Significatio in Ezechielem (os quatro viventes e o carro)', 'Ez 1', 'PG 36, ~col. 665 (de memória: conferir)',
                  'corpus grego já no cache (genesis/gregos/corpus4)', 'a peça inteira'), t)

L = C.ler(os.path.join(C.RAIZ, 'cache', '2macabeus/mac-Homiliae-spirituales-50.pdf.txt')).split('\n')
a = next(i for i, l in enumerate(L) if l.strip().startswith('ΟΜΙΛΙΑ Α'))
b = next(i for i, l in enumerate(L) if i > a and l.strip().startswith('ΟΜΙΛΙΑ Β'))
rod = G.RODAPE
h1 = '\n'.join(l for l in L[a:b] if l.strip() and not l.strip().startswith(rod) and not re.fullmatch(r'\s*\d{1,4}\s*', l))
C.gravar(1, 'ps-macario-homilia-1', 'Pseudo-Macário, Homilia espiritual 1 (a visão do carro de Ezequiel)',
         G.campos('Pseudo-Macário (séc. IV–V)', 'Homiliae spirituales (coleção II), 1', 'Ez 1,4-28', 'PG 34, 449–464',
                  G.fonte('Macarius the Egyptian_PG 34', 'Homiliae spirituales 50.pdf') + ' (pasta a conferir)', 'a homilia 1 inteira'), h1)

t = texto('cantico/ath-synopsis.pdf.txt')
a = re.search(r'Βιβλ\S+ \S{1,4} Ἰεζεκι', t)
b = re.compile(r'Βιβλίον \S{1,4} Δανι').search(t, a.start() + 20) if a else None
if a:
    C.gravar(1, 'ps-atanasio-sinopse', 'Pseudo-Atanásio, Synopsis scripturae sacrae (Ezequiel)',
             G.campos('Pseudo-Atanásio (séc. V–VI?)', 'Synopsis scripturae sacrae', 'Ez 1–48 (resumo do livro)', 'PG 28, 283–438',
                      G.fonte('Athanasius the Great of Alexandria_ PG 25-28', 'Synopsis scripturae sacrae.pdf'), 'o livro inteiro, em poucas linhas'),
             t[a.start():b.start() if b else a.start() + 4000], 'Resumo geral do livro.')
else:
    C.pista(1, 'gregos-fragmentos', 'Pseudo-Atanásio, Synopsis scripturae sacrae (PG 28): o texto do khazarzar no cache não traz o resumo de Ezequiel (só uma nota sobre os «dois livros» de Ezequiel segundo Josefo, PG 28, ~437).')
t = texto('sabedoria/crys-synopsis.pdf.txt')
a = re.search(r'Σύνοψις τῶν τῷ προφήτῃ Ἰεζεκιὴλ', t)
b = re.compile(r'Σύνοψις (?:τῶν|τοῦ) [^.]{0,30}(?:Δανι|Ὠση|Ὡση)').search(t, a.start() + 40)
C.gravar(1, 'ps-crisostomo-sinopse', 'Pseudo-Crisóstomo, Synopsis scripturae sacrae (Ezequiel)',
         G.campos('Pseudo-Crisóstomo (séc. VI?)', 'Synopsis scripturae sacrae', 'Ez 1–48 (resumo por assuntos)', 'PG 56 (colunas a conferir)',
                  G.fonte('John Chrysostom_PG 47-64', 'Synopsis scripturae sacrae.pdf'), 'a seção de Ezequiel inteira'),
         t[a.start():b.start() if b else len(t)], 'Recapitulação em tópicos; não cortada por capítulo.')
print('sinopses', len(t) - a.start(), b.start() - a.start() if b else None)
C.gravar_extras('gregos-fragmentos')
C.finalizar()
G.registrar('ez-gregos-fragmentos.py', 'Cirilo (frag.), Significatio, Ps-Macário hom. 1, sinopses', [c for c, _ in ANC], len(ANC) + 3, '')
