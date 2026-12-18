"""Padres gregos que tocam em Esdras (1–10) de passagem: Basílio, Nissa, Atanásio (e Pseudo-Atanásio), Nazianzo e 29 obras de Crisóstomo, já extraídas em pesquisa/cache/ (as de Samuel e Reis), varridas por palavra-chave
e por citação da LXX de Esdras B (REGRAS_ESD em _esdras_gregos.py: Ciro e o edito, Zorobabel e Josué, os vasos, Ageu/Zacarias e o templo, Artaxerxes e a carta dos adversários, Esdras e a Lei, a viagem e o jejum, as mulheres
estrangeiras). O Esdras A (apócrifo; três pajens) vai só como pista.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 esd-gregos-padres.py

Grava esdras/<ccc>/base/padres-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar. As obras maiores (Crisóstomo In Mt., In Ps., In Is.; Basílio In Is.) NÃO foram varridas (não estão no cache).
"""
import os, re, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

CACHE_G = os.path.join(C.RAIZ, 'cache', '2samuel')
CACHE_C = os.path.join(C.RAIZ, 'cache', '1reis')
B = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
PASTAS = {'Basílio': 'Basilius Caesariensis_PG 29-32', 'Nissa': 'Gregory of Nyssa_PG 44-46', 'Atanásio': 'Athanasius the Great of Alexandria_ PG 25-28', 'Nazianzo': 'Gregory of Nazianzus_PG 35-38',
          'Crisóstomo': 'John Chrysostom_PG 47-64'}
AUT = {'Basílio': 'São Basílio de Cesareia (c. 330–379)', 'Nissa': 'São Gregório de Nissa (c. 335–c. 395)', 'Atanásio': 'Santo Atanásio de Alexandria (c. 296–373)',
       'PsAtanásio': 'Pseudo-Atanásio (obra atribuída a Santo Atanásio, de autoria incerta)', 'Nazianzo': 'São Gregório de Nazianzo (329–390)', 'Crisóstomo': 'São João Crisóstomo (c. 349–407; obras atribuídas: conferir)'}
VOL = {'Basílio': '29–32', 'Nissa': '44–46', 'Atanásio': '25–28', 'PsAtanásio': '28', 'Nazianzo': '35–38', 'Crisóstomo': '47–64'}
# (arquivo sem «g-»/«.pdf.txt», autor, título)
G_OBRAS = [('homiliae-super-psalmos', 'Basílio', 'Homiliae super Psalmos'), ('homilia-in-psalmum-xxxvii-1', 'Basílio', 'Homilia in Psalmum XXXVII (atribuída)'),
           ('homilia-dicta-tempore-famis-et-siccitatis', 'Basílio', 'Homilia dicta tempore famis et siccitatis'), ('homilia-in-illud-attende-tibi-ipsi', 'Basílio', 'Homilia in illud Attende tibi ipsi'),
           ('homilia-adversus-eos-qui-irascuntur', 'Basílio', 'Homilia adversus eos qui irascuntur'), ('homilia-de-gratiarum-actione', 'Basílio', 'Homilia de gratiarum actione'),
           ('homilia-de-invidia', 'Basílio', 'Homilia de invidia'), ('homilia-de-misericordia-et-judicio', 'Basílio', 'Homilia de misericordia et judicio'), ('homilia-de-paenitentia', 'Basílio', 'Homilia de paenitentia'),
           ('homilia-in-psalmum-cxv', 'Basílio', 'Homilia in Psalmum CXV'), ('homilia-in-psalmum-cxxii', 'Basílio', 'Homilia in Psalmum CXXII'), ('in-psalmum-xxviii', 'Basílio', 'Homilia in Psalmum XXVIII'),
           ('in-inscriptiones-psalmorum', 'Nissa', 'In inscriptiones Psalmorum'), ('de-vita-mosis', 'Nissa', 'De vita Moysis'), ('de-pauperum-amore', 'Nissa', 'De pauperum amore'),
           ('de-perfectione-christiana-ad-olympium-monachum', 'Nissa', 'De perfectione christiana ad Olympium monachum'), ('in-sanctum-pascha', 'Nissa', 'In sanctum Pascha'), ('in-sancta-lumina', 'Nissa', 'In sancta lumina'),
           ('de-pace-i', 'Nissa', 'De pace I'), ('de-pace-iii', 'Nissa', 'De pace III'), ('de-pythonissa-ad-theodosium-episcopum', 'Nissa', 'De pythonissa ad Theodosium episcopum'),
           ('expositiones-in-psalmos', 'Atanásio', 'Expositiones in Psalmos'), ('epistula-ad-marcellinum-de-interpretatione-psalmorum', 'Atanásio', 'Epistula ad Marcellinum'),
           ('orationes-contra-arianos', 'Atanásio', 'Orationes contra Arianos'), ('apologia-ad-constantium-imperatorem', 'Atanásio', 'Apologia ad Constantium'), ('apologia-de-fuga-sua', 'Atanásio', 'Apologia de fuga sua'),
           ('epistula-festalis-xxxix', 'Atanásio', 'Epistula festalis 39'), ('quaestiones-in-scripturam-sacram', 'PsAtanásio', 'Quaestiones in Scripturam sacram'), ('quaestiones-aliae', 'PsAtanásio', 'Quaestiones aliae'),
           ('doctrina-ad-antiochum-ducem', 'PsAtanásio', 'Doctrina ad Antiochum ducem'), ('apologetica', 'Nazianzo', 'Oratio 2 (Apologetica de fuga sua)'),
           ('funebris-in-laudem-caesarii-fratris-oratio', 'Nazianzo', 'Oratio 7 (Funebris in laudem Caesarii fratris)'), ('funebris-oratio-in-laudem-basilii-magni-caesareae-in-cappado', 'Nazianzo', 'Oratio 43 (Funebris in laudem Basilii)'),
           ('contra-julianum-imperatorem-i', 'Nazianzo', 'Oratio 4 (Contra Julianum I)'), ('de-moderatione-in-disputando', 'Nazianzo', 'Oratio 32 (De moderatione in disputando)'),
           ('in-laudem-heronis-philosophi-1', 'Nazianzo', 'Oratio 25 (In laudem Heronis philosophi)')]
CRIS = ['De siccitate', 'De pseudoprophetis', 'De prophetiarum obscuritate', 'De jejunio et eleemosyna', 'De eleemosyna', 'De eleemosyna_-', 'De eleemosyna_-_-', 'De eleemosyna_-_', 'De eleemosyna_', 'De Lazaro',
        'De Lazaro et divite', 'In Lazarum i', 'In Lazarum ii', 'In Lazarum iii', 'De patientia sermo 1', 'De patientia sermo 2', 'De Maccabeis', 'Comparatio regis et monachi', 'De perfecta caritate',
        'In illud Attendite ne eleemosynam vestram faciatis coram hom', 'Ad viduam juniorem', 'In illud Vidua eligatur', 'De futurae vitae deliciis', 'De profectu evangelii', 'In natale sancti Joannis prophetae',
        'De Davide et Saule', 'In illud Vidi dominum', 'De patientia et de consummatione huius saeculi', 'In filium viduae']



fontes = []
for arq, aut, tit in G_OBRAS:
    p = os.path.join(CACHE_G, f'g-{arq}.pdf.txt')
    if os.path.exists(p):
        fontes.append((C.ler(p), aut, tit, C.KHAZARZAR + up.quote(PASTAS.get(aut, PASTAS['Atanásio'])) + '/ (obra «' + tit + '»; fora do ar em 12/2026, ver o Wayback ' + B + ')'))
for n in CRIS:
    p = os.path.join(CACHE_C, 'cris1-' + re.sub(r'\W+', '-', n) + '.pdf.txt')
    if os.path.exists(p):
        fontes.append((C.ler(p), 'Crisóstomo', n, C.khazarzar_url(PASTAS['Crisóstomo'], n + '.pdf') + ' (Wayback: ' + B + up.quote(PASTAS['Crisóstomo']) + '/' + up.quote(n + '.pdf') + ')'))
print(len(fontes), 'obras')
GR = 'gregos-padres'
arquivos, tem, A_HITS = G.varrer(fontes, GR, 'padres', AUT, VOL)
print(len(arquivos), 'arquivos de passagens')
nA = G.pistas_esdras_a(GR, A_HITS, cap_alvo=2)
for cap in C.CAPS:
    falt = [a for a in ('Basílio', 'Nissa', 'Atanásio', 'Nazianzo', 'Crisóstomo') if a not in tem.get(cap, set())]
    if falt:
        C.ausente(cap, GR, 'Varridos por palavra-chave e por citação da LXX, sem trecho que trate deste capítulo: ' + ', '.join(falt) + ' (as obras varridas são as homilias sobre Salmos, esmola, paciência, discursos, Orationes contra Arianos etc.; não é comentário contínuo).')
C.pista(1, GR, 'Ciro, «meu ungido» (Is 44,28–45,1) e o edito (Esd 1; 2 Cr 36,22-23): Crisóstomo, In Isaiam e Hom. in Ps.; Basílio, In Isaiam (PG 30); Nissa, Contra Eunomium (Ciro como figura): obras maiores não varridas (indicação de memória, a conferir).')
C.pista(3, GR, 'Os que viram o primeiro templo e choraram ao ver os fundamentos do segundo (Esd 3,12; Ag 2,3): Crisóstomo, In Ep. ad Hebr. e In Mt.; Basílio e Gregório de Nazianzo (Or. 40?): não varridos (indicação de memória, a conferir).')
C.pista(7, GR, 'Esdras restaurador da Escritura (Esd 7; a lenda de 4 Esd 14, citada por Clemente, Basílio, Crisóstomo e Teodoreto): Basílio, Ep. 28?; Crisóstomo, In Ps.? e Hom. in Hebr.: não varridos; ver o Synopsis (esd-gregos-synopsis) e a base de Neemias 8 quando houver (indicação de memória, a conferir).')
C.pista(9, GR, 'A confissão de Esdras (Esd 9,6-15) e o divórcio das mulheres estrangeiras (Esd 10): Crisóstomo, De paenitentia hom. e Basílio, Hom. de paenitentia/Ep. canônicas (c. 199, 217; PG 32): não varridos além das obras listadas (indicação de memória, a conferir).')
C.gravar_extras(GR)
C.finalizar()
G.registrar('esd-gregos-padres', 'Padres gregos por palavra-chave e LXX (Basílio, Nissa, Atanásio, Ps.-Atanásio, Nazianzo, Crisóstomo)', sorted(set(c for (_a, c) in [(a, c) for c, s in tem.items() for a in s])), arquivos,
            f'janelas aproximadas; Esdras A só como pista ({nA} obras); obras maiores não varridas')
