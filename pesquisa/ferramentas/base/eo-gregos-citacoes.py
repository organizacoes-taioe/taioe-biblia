"""Eclesiástico, grupo gregos: passagens do Eclesiástico nos Padres gregos (varredura por citação da LXX) sobre os textos da PG já extraídos nos caches
(um por nome). Região = >= 3 quatro-gramas da LXX do Eclo (ausentes do resto da LXX) em 30 palavras, ou uma citação curta inconfundível (eo-gregos-comum.FRASES).
As sinopses ficam em eo-gregos-sinopses.py.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-gregos-citacoes.py

Grava eclesiastico/<ccc>/base/<autor>-passagens.md."""
import os, sys, re, glob, hashlib, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

AUTORES = [  # (prefixo do arquivo, autor, slug)
    ('antioco', 'Antíoco de São Sabas, monge (séc. VII)', 'antioco-pandectes'), ('doroteu', 'São Doroteu de Gaza (séc. VI)', 'doroteu'),
    ('maximo', 'São Máximo Confessor (c. 580–662)', 'maximo'),
    ('cris', 'São João Crisóstomo (c. 349–407; obras atribuídas: conferir)', 'crisostomo'), ('crisx', None, None), ('crisy', None, None),
    ('bas', 'São Basílio Magno (c. 330–379)', 'basilio'), ('ath', 'Santo Atanásio de Alexandria (c. 296–373; obras atribuídas: conferir)', 'atanasio'), ('aten', 'Atenágoras de Atenas', 'atenagoras'),
    ('nissa', 'São Gregório de Nissa (c. 335–395)', 'nisseno'), ('nazianzo', 'São Gregório de Nazianzo (329–390)', 'nazianzeno'), ('nazianzeno', None, None),
    ('cir', 'São Cirilo de Alexandria (c. 376–444)', 'cirilo-alex'), ('cirilo', None, None), ('cirj', 'São Cirilo de Jerusalém (c. 313–386)', 'cirilo-jer'),
    ('teodoreto', 'Teodoreto de Ciro (c. 393–458)', 'teodoreto'), ('dam', 'São João Damasceno (c. 675–749)', 'damasceno'),
    ('orig', 'Orígenes de Alexandria (c. 185–253)', 'origenes'), ('origenes', None, None), ('euseb', 'Eusébio de Cesareia (c. 260–339)', 'eusebio'),
    ('clem', 'Clemente de Alexandria / Clemente de Roma (conferir pela obra)', 'clemente'), ('just', 'São Justino (e pseudo-Justino; conferir pela obra)', 'justino'),
    ('epif', 'Santo Epifânio de Salamina (c. 315–403)', 'epifanio'), ('dion', 'Pseudo-Dionísio Areopagita', 'ps-dionisio'), ('anf', 'Santo Anfilóquio de Icônio', 'anfiloquio'),
    ('evag', 'Evágrio Pôntico (†399; fora da comunhão? condenado em 553: só pista)', 'evagrio'), ('hes', 'São Hesíquio de Jerusalém', 'hesiquio'), ('mac', 'Pseudo-Macário (Homilias espirituais)', 'ps-macario'),
    ('ast', 'Santo Astério de Amaseia', 'asterio'), ('afr', 'Júlio Africano', 'africano'), ('iren', 'Santo Ireneu de Lião', 'ireneu'), ('taum', 'São Gregório Taumaturgo', 'taumaturgo'),
    ('sev', 'Severiano de Gábala', 'severiano'), ('didimo', 'Dídimo, o Cego', 'didimo'), ('nem', 'Nemésio de Emesa', 'nemesio'), ('const', 'Constituições Apostólicas', 'const-apost'),
    ('hermas', 'Pastor de Hermas', 'hermas'), ('olimp', 'Olimpiodoro de Alexandria', 'olimpiodoro'), ('barn', 'Epístola de Barnabé', 'barnabe'), ('polic', 'São Policarpo', 'policarpo'), ('ped', 'Pedro de Alexandria', 'pedro-alex'),
    ('tac', 'Taciano', 'taciano'), ('mal', 'João Malalas', 'malalas'), ('cp', 'Crônica Pascal', 'cronica-pascal'), ('sinc', 'Jorge Sincelo', 'sincelo'), ('eustatio', 'Eustácio de Antioquia', 'eustacio'),
]
PREF = {p: (a, s) for p, a, s in AUTORES if a}
for p, a, s in AUTORES:
    if not a:
        PREF[p] = PREF['cris'] if p.startswith('cris') else PREF['nazianzo'] if p.startswith('naz') else PREF['cir'] if p == 'cirilo' else PREF['orig']
GMAP = {'g-apologia-de-fuga-sua': 'ath', 'g-apologia-ad-constantium-imperatorem': 'ath', 'g-orationes-contra-arianos': 'ath', 'g-epistula-festalis-xxxix': 'ath',
        'g-epistula-ad-marcellinum-de-interpretatione-psalmorum': 'ath', 'g-synopsis-scripturae-sacrae': 'ath', 'g-doctrina-ad-antiochum-ducem': 'ath', 'g-ad-julianum-tributorum-exaequatorem': 'bas',
        'g-adversus-eos-qui-castigationes-aegre-ferunt': 'bas', 'g-homilia-adversus-eos-qui-irascuntur': 'bas', 'g-homilia-de-gratiarum-actione': 'bas', 'g-homilia-de-invidia': 'bas',
        'g-homilia-de-misericordia-et-judicio': 'bas', 'g-homilia-de-paenitentia': 'bas', 'g-homilia-dicta-tempore-famis-et-siccitatis': 'bas', 'g-homiliae-super-psalmos': 'bas',
        'g-homilia-in-illud-attende-tibi-ipsi': 'bas', 'g-homilia-in-psalmum-cxv': 'bas', 'g-homilia-in-psalmum-cxxii': 'bas', 'g-homilia-in-psalmum-xxxvii-1': 'bas', 'g-in-psalmum-xxviii': 'bas',
        'g-in-sextum-psalmum': 'bas', 'g-contra-fornicarios': 'bas', 'g-de-moderatione-in-disputando': 'bas', 'g-in-sanctum-pascha': 'nissa', 'g-in-sancta-lumina': 'nissa', 'g-de-vita-mosis': 'nissa',
        'g-in-inscriptiones-psalmorum': 'nissa', 'g-de-perfectione-christiana-ad-olympium-monachum': 'nissa', 'g-de-pythonissa-ad-theodosium-episcopum': 'nissa', 'g-funebris-in-laudem-caesarii-fratris-oratio': 'nazianzo',
        'g-funebris-oratio-in-laudem-basilii-magni-caesareae-in-cappado': 'nazianzo', 'g-in-laudem-heronis-philosophi-1': 'nazianzo', 'g-de-pauperum-amore': 'nazianzo', 'g-de-pace-i': 'nazianzo',
        'g-de-pace-iii': 'nazianzo', 'g-expositiones-in-psalmos': 'cris', 'g-argumentum-in-psalmos': 'ath', 'g-apologetica': 'ath', 'g-contra-julianum-imperatorem-i': 'nazianzo'}


def autor_de(nome):
    for k, p in (('g-crisostomo', 'cris'), ('g-didimo', 'didimo'), ('g-olimpiodoro', 'olimp'), ('g-origenes', 'orig'), ('g-nissa', 'nissa')):
        if nome.startswith(k):
            return PREF[p]
    if nome in GMAP:
        return PREF[GMAP[nome]]
    pre = nome.split('-')[0]
    if nome.startswith('g-cirilo'):
        pre = 'cir'
    if pre == 'olimpiodoro':
        pre = 'olimp'
    if pre == 'cris1':
        pre = 'cris'
    if nome.startswith('clem-alex'):
        pre = 'clem'
    if pre in PREF:
        return PREF[pre]
    return ('Padre grego a conferir (obra: ' + nome + ')', 'a-conferir')



arqs = {}
for d in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*'))):
    for q in glob.glob(os.path.join(d, '*.pdf.txt')):
        arqs.setdefault(os.path.basename(q)[:-8], q)
print(len(arqs), 'obras')
idx = G.indice()
G.FRASES.append((4, 'μη γινου προσ μεν το λαβειν εκτεινων'))  # paráfrase de Barnabé 19,9 e das Constituições (Didaqué 4,5)
POR, VISTO, AUTNOME, CONT = {}, set(), {}, {}
for nome in sorted(arqs):
    if re.search('[Ss]ynopsis', nome) or nome == 'nazianzeno-or2':
        continue
    t = G.limpo(C.ler(arqs[nome]))
    regs = G.regioes(t, idx)
    if not regs:
        continue
    titulo = C.ler(arqs[nome]).split('\n', 1)[0].strip() or nome
    aut, slug = autor_de(nome)
    if nome.startswith('dam-Sacra'):
        slug, aut = 'damasceno-sacra-parallela', 'São João Damasceno (atribuído): Sacra parallela (florilégio)'
    if nome == 'antioco-PG89':
        titulo = 'Pandectes (PG 89, 1421–1856; OCR do archive.org)'
    elif nome == 'doroteu-PG88':
        titulo = 'Instruções e cartas (PG 88, 1611–1844; OCR do archive.org)'
    if nome == 'maximo-PG91-10':
        slug, aut = 'ps-maximo-loci-communes', 'Pseudo-Máximo, Loci communes (Capita theologica; florilégio, PG 91, 721–1018)'
        titulo = 'Capita theologica (Loci communes)'
    elif nome.startswith('maximo'):
        titulo = 'Máximo, PG 91 (parte ' + nome.rsplit('-', 1)[1] + ')'
    if nome.startswith('clem-Epistula'):
        slug, aut = 'clemente-romano', 'São Clemente de Roma (a 2.ª carta é de autor desconhecido)'
    elif nome.startswith('clem-alex'):
        slug, aut = 'clemente-alexandrino', 'Clemente de Alexandria (c. 150–c. 215)'
    AUTNOME[slug] = aut
    for cap, bl in G.blocos(t, regs, **({'w': 60, 'funde': 0} if nome.startswith('dam-Sacra') or nome == 'maximo-PG91-10' else {'w': 300} if nome == 'antioco-PG89' else {})).items():
        for a, tr in bl:
            if len(G.norm(tr)) < 6:
                continue
            h = hashlib.md5(''.join(G.norm(tr))[100:400].encode()).hexdigest()
            if (slug, cap, h) in VISTO:
                continue
            VISTO.add((slug, cap, h))
            col = G.coluna(t, a)
            POR.setdefault((slug, cap), []).append((titulo, f'**[{titulo}, ~col. {col or "?"} da PG; arquivo {nome}]**\n\n{tr}'))
            CONT.setdefault(nome, []).append(cap)
    del t
SITE = 'https://khazarzar.skeptik.net/pgm/PG_Migne/ (PDFs da «Ψηφιακή Πατρολογία»; cada bloco traz o arquivo de origem)'
n_arq, caps_tot, autores_ = 0, set(), set()
for (slug, cap), bl in sorted(POR.items()):
    aut = AUTNOME[slug]
    sobra = []
    if len(bl) > 12:  # teto: os 12 com mais palavras seguidas do capítulo; o resto vira pista
        nota_ = [C.pontuar(b[1].split(']**', 1)[1]).get(cap, 0) for b in bl]
        ficam = set(sorted(range(len(bl)), key=lambda i: (-nota_[i], i))[:12])
        sobra = [b for i, b in enumerate(bl) if i not in ficam]
        bl = [b for i, b in enumerate(bl) if i in ficam]
        POR[(slug, cap)] = bl
        C.pista(cap, 'gregos-citacoes', f'{aut}: mais {len(sobra)} passagem(ns) que citam Eclo {cap}, fora do teto de 12: ' +
                '; '.join(b[1].split(']**')[0].strip('*[') for b in sobra[:40]) + (' …' if len(sobra) > 40 else ''))
    obras = sorted({b[0] for b in bl})
    campos = G.campos(aut, 'passagens de várias obras (ver cada bloco)', f'Eclo {cap} (citação reconhecida na LXX)', 'PG e afins (edição moderna em alguns textos: citação curta); colunas aproximadas, a conferir',
                      'https://archive.org/details/PatrologiaGraeca' if slug in ('antioco-pandectes', 'doroteu') else SITE, 'só os trechos que citam o Eclesiástico neste capítulo, com contexto (~600 caracteres de cada lado)')
    uso = 'só pista (condenado em 553; não vai ao site)' if slug == 'evagrio' else None
    nota = (f'Varredura da LXX do Eclesiástico em {len(obras)} obra(s): {"; ".join(obras[:12])}{"…" if len(obras) > 12 else ""}. '
            'Capítulo conferido por sequências de palavras da LXX; conferir o versículo e o contexto na PG antes de citar. Nas edições gregas, 30,25–36,16a vêm em outra ordem: '
            'o número do capítulo que o Padre ou o editor dá pode não ser o nosso. Texto da «Ψηφιακή Πατρολογία», com acentos às vezes perdidos.')
    if slug in ('antioco-pandectes', 'doroteu'):
        nota += ' OCR do volume da PG, com a coluna latina misturada: transcrever o grego da imagem antes de citar.'
    if slug in ('crisostomo', 'atanasio', 'basilio', 'justino'):
        nota += ' O corpus do autor traz obras espúrias ou duvidosas: conferir a atribuição de cada uma.'
    C.gravar(cap, f'{slug}-passagens', f'{aut}: passagens que citam Eclo {cap}', campos, '\n\n'.join(b[1] for b in bl), nota=nota, uso=uso)
    n_arq += 1; caps_tot.add(cap); autores_.add(slug)
C.gravar_extras('gregos-citacoes')
for q in glob.glob(os.path.join(C.JOS, '*', 'base', '*-passagens.md')):
    slug, cap = os.path.basename(q)[:-13], int(q.split(os.sep)[-3])
    if (slug, cap) not in POR and slug in AUTNOME and not slug.startswith(('origenes-latino', 'metodio-gcs', 'hipolito')):
        os.remove(q)
ruins = []
for (slug, cap), bl in sorted(POR.items()):
    p = C.pontuar('\n'.join(b[1].split(']**', 1)[1] for b in bl))
    if not p or p.get(cap, 0) < max(p.values()):
        ruins.append((slug, cap, sorted(p.items(), key=lambda x: -x[1])[:3]))
print(n_arq, 'arquivos;', len(autores_), 'autores; caps', sorted(caps_tot))
print('faltam', [c for c in C.CAPS if c not in caps_tot])
print('NÃO DOMINANTES', len(ruins), ruins)
import collections
tot = collections.Counter()
for (slug, cap), bl in POR.items():
    tot[slug] += len(bl)
print(tot.most_common())
G.registrar('eo-gregos-citacoes', 'Passagens que citam o Eclesiástico nos textos gregos do cache (PG)', caps_tot, n_arq, f'{len(autores_)} autores, {len(CONT)} obras')
