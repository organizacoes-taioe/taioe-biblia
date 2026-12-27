"""Sabedoria, grupo gregos: passagens da Sabedoria nos Padres gregos (varredura por citação da LXX) sobre os textos da PG já extraídos nos caches
(um por nome). Região = >= 3 quatro-gramas da LXX da Sb (ausentes do resto da LXX) em 30 palavras, ou uma citação curta inconfundível (sb-gregos-comum.FRASES).
As sinopses ficam em sb-gregos-sinopses.py.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-gregos-citacoes.py

Grava sabedoria/<ccc>/base/<autor>-passagens.md."""
import os, sys, re, glob, hashlib, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _sabedoria_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sb-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

AUTORES = [  # (prefixo do arquivo, autor, slug)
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
    if nome.startswith('clem-Epistula'):
        slug, aut = 'clemente-romano', 'São Clemente de Roma (a 2.ª carta é de autor desconhecido)'
    elif nome.startswith('clem-alex'):
        slug, aut = 'clemente-alexandrino', 'Clemente de Alexandria (c. 150–c. 215)'
    AUTNOME[slug] = aut
    for cap, bl in G.blocos(t, regs, **({'w': 60, 'funde': 0} if nome.startswith('dam-Sacra') else {})).items():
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
n_arq, caps_tot, autores_ = 0, set(), set()
for (slug, cap), bl in sorted(POR.items()):
    aut = AUTNOME[slug]
    obras = sorted({b[0] for b in bl})
    campos = G.campos(aut, 'passagens de várias obras (ver cada bloco)', f'Sb {cap} (citação reconhecida na LXX)', 'PG e afins (edição moderna em alguns textos: citação curta); colunas aproximadas, a conferir',
                      'https://khazarzar.skeptik.net/pgm/PG_Migne/ (PDFs da «Ψηφιακή Πατρολογία»; cada bloco traz o arquivo de origem)', 'só os trechos que citam a Sabedoria neste capítulo, com contexto (~600 caracteres de cada lado)')
    uso = 'só pista (condenado em 553; não vai ao site)' if slug == 'evagrio' else None
    nota = (f'Varredura da LXX da Sabedoria em {len(obras)} obra(s): {"; ".join(obras[:12])}{"…" if len(obras) > 12 else ""}. '
            'Capítulo conferido por sequências de palavras da LXX; conferir o versículo e o contexto na PG antes de citar. Texto da «Ψηφιακή Πατρολογία», com acentos às vezes perdidos.')
    if slug in ('crisostomo', 'atanasio', 'basilio', 'justino'):
        nota += ' O corpus do autor traz obras espúrias ou duvidosas: conferir a atribuição de cada uma.'
    C.gravar(cap, f'{slug}-passagens', f'{aut}: passagens que citam Sb {cap}', campos, '\n\n'.join(b[1] for b in bl), nota=nota, uso=uso)
    n_arq += 1; caps_tot.add(cap); autores_.add(slug)
C.finalizar()
for q in glob.glob(os.path.join(C.RAIZ, 'sabedoria', '*', 'base', '*-passagens.md')):
    slug, cap = os.path.basename(q)[:-13], int(q.split(os.sep)[-3])
    if (slug, cap) not in POR and (slug in AUTNOME or slug == 'a-conferir'):
        os.remove(q)
# conferência: capítulo dominante de cada arquivo
ruins = []
for (slug, cap), bl in sorted(POR.items()):
    p = C.pontuar('\n'.join(b[1].split(']**', 1)[1] for b in bl))
    if not p or p.get(cap, 0) < max(p.values()):
        ruins.append((slug, cap, sorted(p.items(), key=lambda x: -x[1])[:4]))
    print(f'{cap:2d} {slug:28s} {len(bl):3d} blocos  pont={sorted(p.items(), key=lambda x: -x[1])[:3]}')
print(n_arq, 'arquivos;', len(autores_), 'autores; caps', sorted(caps_tot))
print('NÃO DOMINANTES', ruins)
import collections
print('obras:', {n: len(v) for n, v in sorted(CONT.items(), key=lambda x: -len(x[1]))[:50]}, len(CONT))
G.registrar('sb-gregos-citacoes', 'Passagens que citam a Sabedoria nos textos gregos do cache (PG)', caps_tot, n_arq, f'{len(autores_)} autores, {len(CONT)} obras')
