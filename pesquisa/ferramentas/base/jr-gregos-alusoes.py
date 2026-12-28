"""Passagens gregas sobre Jeremias que não citam a LXX (alusões à narrativa), para os capítulos 37–40, sem passagem na varredura por
citação: escolhidas à mão entre os trechos com as palavras-chave (λάκκον, Ἀβδεμέλεχ, Γοδολίας, δεσμωτήριον).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-gregos-alusoes.py"""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')
AQUI = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(AQUI, 'jr-gregos-citacoes.py'), '__name__': 'q'}
src = C.ler(ns['__file__'])
exec(src[:src.index("if sys.argv[1] == 'gravar':")], ns)
ARQ = ns['arquivos']()
PIT, EB = r'λακκ', r'αβδεμελε'
# capítulo -> [(arquivo do cache, o que procurar (sem acento), o que o trecho faz)]
SEL = {38: [('dam-Sacra-parallela', r'ιερεμιασ εν βορβορω', 'Jeremias na lama invoca a Deus'),
            ('ath-Sermo-de-patientia', r'ιερεμιαν εισ λακκον', 'a paciência: Jeremias na cisterna'),
            ('bas-Epistulae', r'ιερεμιαν εισ λακκον', 'exemplo de constância'),
            ('cir-Commentarius-in-xii-prophetas-minores', r'εισ λακκον καθιει', 'os que perseguiam o profeta'),
            ('cirj-Catecheses-ad-illuminandos', r'ιερεμιασ εισ βορβορον λακκου', 'Jeremias na cisterna, em paralelo com Cristo'),
            ('cyr-Commentarii-in-Joannem', r'ιερεμιαν εκ του λακκου', 'a recompensa de Ebed-Melec'),
            ('didimo-Commentarii-in-Job', r'εισ λακκον βορβορου', 'os sofrimentos do justo'),
            ('didimo-Commentarii-in-Zacchariam', r'εισ λακκον ουκ εχοντα', 'os invejosos lançam o justo na cisterna'),
            ('teodoreto-De-providentia-orationes-decem', r'ουτοσ τον θειοτατον', 'a providência: Sedecias e o profeta'),
            ('teodoreto-Interpretatio-in-Psalmos', r'εισ λακκον εβληθησαν', 'a cova do salmo: Daniel e Jeremias'),
            ('orig-Philocalia', r'ο εμβληθεισ εισ λακκον', 'os profetas maltratados')],
       39: [('teodoreto-Commentaria-in-Isaiam', r'αβδεμελεχ και αλλογενη', 'Ebed-Melec, o estrangeiro eunuco lembrado para sempre'),
            ('const-Constitutiones-Apostolorum', r'αβδεμελεχ ο αιθιοψ', 'a liberdade de falar aos reis')],
       40: [('euseb-Commentarius-in-Isaiam', r'κατεστησεν επ αυτων τον γοδολιαν', 'Godolias posto sobre o povo'),
            ('teodoreto-Commentaria-in-Isaiam', r'αρχοντα εδεδωκει τον γοδολιαν', 'o resto sob Godolias'),
            ('cir-Commentarius-in-xii-prophetas-minores', r'γοδολιαν', 'o jejum pela morte de Godolias')],
       37: [('cir-De-adoratione-et-cultu-in-spiritu-et-veritate', r'προφητην ιερεμιαν', 'Sedecias consulta o profeta'),
            ('crisx-In-epistulam-ad-Ephesios', r'το του ιερεμιου', 'a prisão de Jeremias e a de Paulo')]}
feitos, falta = {}, []
for cap, l in SEL.items():
    por = {}
    for nome, rx, oque in l:
        q = ARQ.get(nome)
        if not q:
            falta.append((cap, nome, 'sem arquivo'))
            continue
        t = unicodedata.normalize('NFC', ' '.join(G.do_cache(os.path.relpath(q, os.path.join(C.RAIZ, 'cache')))))
        n = ''.join((C.sem_acento(ch) or ' ')[0].lower() for ch in t).replace('ς', 'σ')
        ms = list(re.finditer(rx, n))
        if nome.startswith('cir-Commentarius-in-xii') and cap == 40:
            ms = [m for m in ms if 'ισμαηλ' in n[max(0, m.start() - 300):m.end() + 300]]
        if not ms:
            falta.append((cap, nome, 'não achado'))
            continue
        i, j = ns['jan'](t, ms[0].start(), ms[0].end(), 600)[:2]
        aut, slug = ns['autor_de'](nome)
        por.setdefault((aut, slug), []).append(f'**[{nome}: {oque}]**\n\n[…] {t[i:j].strip()} […]')
    for (aut, slug), bl in por.items():
        C.gravar(cap, f'{slug}-alusoes', f'{aut}: trechos sobre a narrativa de Jr {cap}',
                 G.campos(aut, 'passagens de várias obras (ver cada bloco)', G.passagem(cap), 'PG e afins (colunas a conferir; alguns textos em edição moderna: citação curta)',
                          'https://khazarzar.skeptik.net/pgm/PG_Migne/ (o nome do arquivo está em cada bloco)', 'só o trecho que fala do episódio'),
                 '\n\n'.join(bl[:8]), 'Alusões à narrativa, sem citação literal da LXX; escolhidas à mão. Autoria das obras conforme o arquivo: conferir.')
        feitos.setdefault(cap, []).append(slug)
C.pista(19, 'gregos-alusoes', 'Passagens gregas avulsas sobre Jr 19: varridas (bilha, Tofet, polyandrion) e nada achado além de glosas (Eusébio, Onomasticon, «Ταφέθ»). Ver Teodoreto, Olimpiodoro e Crisóstomo no base.')
C.gravar_extras('gregos-alusoes')
C.finalizar()
G.registrar('jr-gregos-alusoes.py', 'Alusões à narrativa (caps. 37–40)', list(feitos), sum(map(len, feitos.values())), f'não achados: {falta}' if falta else '')
print(feitos, falta)
