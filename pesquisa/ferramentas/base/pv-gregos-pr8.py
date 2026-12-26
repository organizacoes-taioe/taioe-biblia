"""Provérbios, grupo gregos: Pr 8,22-31 («O Senhor me criou/possuiu») nos Padres gregos antiarianos, mais a Homilia 12 de Basílio sobre Pr 1.
Cada trecho é cortado por seção/coluna da PG e gravado no cap. 8 (a Hom. de Basílio, no cap. 1):
  - Atanásio, Orationes contra Arianos II (c. 44–82: PG 26, 236–321; início aproximado)
  - Gregório Nazianzeno, Or. 30 (De filio), § 2
  - Gregório de Nissa, Contra Eunomium I,1.297–301 e III,1.21–54 (GNO)
  - Basílio, Adversus Eunomium II (PG 29, 616–624) e Adv. Eun. IV (espúrio, PG 29, 704–708)
  - Cirilo de Alexandria, Thesaurus, Logos XV («Εἰς τὸ ἐν ταῖς Παροιμίαις, Κύριος ἔκτισέ με», PG 75), e Fragmentum in Proverbia
  - Basílio, Homilia 12 «Εἰς τὴν ἀρχὴν τῶν Παροιμιῶν» (PG 31, 388–424): cap. 1

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-gregos-pr8.py"""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
problemas = []
feitos = []  # (cap)


def grava(cap, arq, titulo, autor, obra, pas, ed, fonte, cobre, texto, nota=None, uso=None):
    corpo = '\n'.join(G.limpo(texto))
    C.gravar(cap, arq, titulo, G.campos(autor, obra, pas, ed, fonte, cobre), corpo, nota=nota, uso=uso)
    feitos.append((arq, cap, len(corpo)))
    print(arq, cap, len(corpo))


# Atanásio
t, u = G.texto('Athanasius the Great of Alexandria_ PG 25-28', 'Orationes contra Arianos.pdf', 'g-orationes-contra-arianos.pdf')
if t:
    a = t.find('26.236'); b = t.find('ΛΟΓΟΣ ΤΡΙΤΟΣ')
    if a > 0 and b > a:
        grava(8, 'atanasio-contra-arianos-ii-44-82', 'Santo Atanásio, Orationes contra Arianos II (c. 44–82)', 'Santo Atanásio de Alexandria (c. 296–373)',
              'Orationes contra Arianos, Oração II', 'Pr 8,22-31 (c. 44–82 da Oração II)', 'PG 26, 236–321', u, 'a exegese de «O Senhor me criou» (Pr 8,22) na Oração II, c. 44–82',
              t[a:b], nota='Cortado por colunas da PG (o texto digital não marca os números dos capítulos): o começo (c. 44) é aproximado, pode haver algumas linhas a mais ou a menos. A discussão de Pr 8,22 começa antes, em II, 18 (PG 26, 185 ss.): ver pista.')
        C.pista(8, 'gregos-pr8', 'Atanásio, Contra Arianos II, 18–43 (PG 26, 184–236): primeira parte da exegese de Pr 8,22 (e I, 53–64, PG 26, 121–145?): não cortado; conferir na PG.')
    else:
        problemas.append('Atanásio: colunas não achadas')
else:
    problemas.append('Atanásio não obtido')

# Nazianzeno
t, u = G.texto('Gregory of Nazianzus_PG 35-38', 'De filio orat 30.pdf', 'nazianzo-De-filio-orat-30.pdf')
if t:
    m2 = re.search(r'\n2 Ἔστι γὰρ', t); m3 = re.search(r'\n3 [^\n]', t[m2.end():]) if m2 else None
    if m2 and m3:
        grava(8, 'nazianzeno-or30-2', 'São Gregório Nazianzeno, Oratio 30 (Sobre o Filho), § 2', 'São Gregório Nazianzeno (329–390)', 'Oratio 30 (De filio), § 2', 'Pr 8,22 (§ 2)',
              'PG 36 (Or. 30); ed. Gallay, SC 250', u, 'o § 2: «Κύριος ἔκτισέ με», resposta aos arianos', t[m2.start():m2.end() + m3.start()],
              nota='Texto digital segundo a ed. moderna (Gallay, SC 250): citação curta; § 2 inteiro (a «Sophia» de Pr 8,22 e a resposta antiariana).')
    else:
        problemas.append('Nazianzeno: § 2 não achado')
else:
    problemas.append('Nazianzeno não obtido')

# Nissa
t, u = G.texto('Gregory of Nyssa_PG 44-46', 'Contra Eunomium.pdf', 'g-nissa-contra-eunomium.pdf')
if t:
    def corte(ini, fim, tam=None):
        a = [m.start() for m in re.finditer(re.escape(ini), t)]
        b = [m.start() for m in re.finditer(re.escape(fim), t)]
        a = [x for x in a if x > 100000]
        return (a[0], next(y for y in b if y > a[0])) if a and any(y > a[0] for y in b) else None
    c1 = corte(' 1.1.297 ', ' 1.1.302 ')
    c2 = corte(' 3.1.21 ', ' 3.1.54 ')
    ok = False
    if c2:
        grava(8, 'nisseno-contra-eunomium-iii-pr8', 'São Gregório de Nissa, Contra Eunomium III, 1, §§ 21–53 (Pr 8,22)', 'São Gregório de Nissa (c. 335–395)', 'Contra Eunomium III, 1, §§ 21–53',
              'Pr 8,22 (a «criação» da Sabedoria)', 'GNO II (Jaeger); PG 45', u, 'III, 1, 21–53: «Κύριος ἔκτισέ με ἀρχὴν ὁδῶν»', t[c2[0]:c2[1]],
              nota='Texto digital da ed. Jaeger (GNO), sem colunas da PG: citação curta; cortado pelas marcas «3.1.N» (a discussão começa em 3.1.21; fim aproximado).')
        ok = True
    if c1:
        grava(8, 'nisseno-contra-eunomium-i-pr8', 'São Gregório de Nissa, Contra Eunomium I, 1, §§ 297–301 (Pr 8,22)', 'São Gregório de Nissa (c. 335–395)', 'Contra Eunomium I, 1, §§ 297–301',
              'Pr 8,22 (a «criação» da Sabedoria)', 'GNO I (Jaeger); PG 45', u, 'I, 1, 297–301: «Κύριος ἔκτισέ με»', t[c1[0]:c1[1]],
              nota='Texto digital da ed. Jaeger (GNO), sem colunas da PG: citação curta.')
        ok = True
    if not ok:
        problemas.append('Nissa: marcas não achadas')
else:
    problemas.append('Nissa não obtido')

# Basílio
t, u = G.texto('Basilius Caesariensis_PG 29-32', 'Adversus Eunomium.pdf', 'bas-Adversus-Eunomium.pdf')
if t:
    a = t.find('29.616'); b = t.find('29.624')
    a0 = t.rfind('\n', 0, a - 1200) if a > 0 else 0
    if a > 0 and b > a:
        grava(8, 'basilio-contra-eunomio-ii-pr8', 'São Basílio, Adversus Eunomium II (Pr 8,22)', 'São Basílio Magno (c. 330–379)', 'Adversus Eunomium, livro II, c. 20–22',
              'Pr 8,22 (a «criação» da Sabedoria)', 'PG 29, 616–624', u, 'o texto de «Κύριος ἔκτισέ με» no livro II', t[a - 120:b + 800],
              nota='Cortado por colunas da PG (o texto traz as falas «ΕΥΝ.» e «ΒΑΣ.»): início e fim aproximados.')
    else:
        problemas.append('Basílio II: colunas não achadas')
    a = t.find('με.» Εἰ ὁ ἐν'); a = t.rfind('Εἰς τὸ', 0, a) if a > 0 else -1; b = t.find('29.708')
    if a > 0 and b > a:
        grava(8, 'basilio-contra-eunomio-iv-espurio-pr8', 'Pseudo-Basílio (?), Adversus Eunomium IV, «Εἰς τὸ, Κύριος ἔκτισέ με»', 'Pseudo-Basílio (livros IV–V do Adv. Eunomium, espúrios; autor a conferir)', 'Adversus Eunomium, livro IV',
              'Pr 8,22', 'PG 29, 704–708', u, 'trecho sobre «Κύριος ἔκτισέ με»', t[a:b + 600], nota='Os livros IV e V do Adv. Eunomium são atribuídos a Dídimo ou a outro (autor a conferir). Fim aproximado.')
    else:
        problemas.append('Basílio IV: trecho não achado')
else:
    problemas.append('Basílio Adv. Eun. não obtido')

# Cirilo
t, u = G.texto('Cyril of Alexandria_PG 68-77', 'Thesaurus de sancta consubstantiali trinitate.pdf', 'g-cirilo-thesaurus2.pdf')
if t:
    a = t.find('ΛΟΓΟΣ ΙΕ.'); b = t.find('ΛΟΓΟΣ Ις', a)
    if a > 0 and b > a:
        grava(8, 'cirilo-thesaurus-xv-pr8', 'São Cirilo de Alexandria, Thesaurus, Logos XV (Pr 8,22)', 'São Cirilo de Alexandria (c. 376–444)', 'Thesaurus de sancta et consubstantiali Trinitate, Logos XV',
              'Pr 8,22: «Κύριος ἔκτισέ με ἀρχὴν ὁδῶν αὐτοῦ»', 'PG 75 (o Logos XV)', u, 'o Logos XV inteiro, dedicado a Pr 8,22', t[a:b],
              nota='O Logos XV («Εἰς τὸ ἐν ταῖς Παροιμίαις, Κύριος ἔκτισέ με…») inteiro, cortado pela marca dos Logoi.')
    else:
        problemas.append('Cirilo Thesaurus: Logos XV não achado')
else:
    problemas.append('Cirilo não obtido')
t, u = G.texto('Cyril of Alexandria_PG 68-77', 'Fragmentum in Proverbia.pdf', 'g-cirilo-frag-prov.pdf')
if t:
    c = t.split('Ερευνητικό')[0]
    grava(8, 'cirilo-frag-prov', 'São Cirilo de Alexandria, Fragmentum in Proverbia (Pr 8,22)', 'São Cirilo de Alexandria (c. 376–444)', 'Fragmentum in Proverbia (Ἐκ τῆς ἑρμηνείας… εἰς τὰς Παροιμίας)',
          'Pr 8,22', 'PG 77 (fragmento de catena; coluna a conferir)', u, 'um fragmento curto sobre Pr 8,22', c)

# Basílio Hom 12 (cap 1)
t, u = G.texto('Basilius Caesariensis_PG 29-32', 'Homilia in principium proverbiorum.pdf', 'bas-Homilia-in-principium-proverbiorum.pdf')
if t:
    grava(1, 'basilio-hom12-principio-proverbios', 'São Basílio, Homilia 12, Εἰς τὴν ἀρχὴν τῶν Παροιμιῶν', 'São Basílio Magno (c. 330–379)', 'Homilia in principium Proverbiorum (Hom. 12)', 'Pr 1,1-? (o início do livro)',
          'PG 31, 388–424', u, 'a homilia inteira, sobre o proêmio de Pr 1', t, nota='A homilia comenta o proêmio (Pr 1,1-6 e o tema de «instrução e sabedoria»); ver também a pista sobre Pr 1,7.')
else:
    problemas.append('Basílio Hom. 12 não obtida')

C.pista(8, 'gregos-pr8', 'Gregório Nazianzeno, Or. 29 (De filio), 17–19 e Basílio, Hom. 16 (In principio erat Verbum): conferir se tratam de Pr 8,22-25.')
C.pista(8, 'gregos-pr8', 'Procópio de Gaza (PG 87/1) e Eusébio de Cesareia (Contra Marcelo, De ecclesiastica theologia III, 2): leem Pr 8,22; ver relatório.')
C.gravar_extras('gregos-pr8')
C.finalizar()
G.registrar('pv-gregos-pr8', 'Pr 8,22-31 e Basílio Hom. 12: Atanásio, Nazianzeno, Nissa, Basílio, Cirilo', [c for _, c, _ in feitos], len(feitos), '; '.join(problemas))
