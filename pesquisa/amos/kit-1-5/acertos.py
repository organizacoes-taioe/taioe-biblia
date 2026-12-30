import json,glob,re
exec(open('esc.py').read())
SEL=[(c,p) for c,ts in E.items() for xs in ts.values() for x in xs for p in x[3]]
O={ # autor -> [(começo da obra antiga, nova)]
'São Cirilo de Alexandria':[('Comentário aos doze','Comentário aos Doze Profetas (Commentarius in XII prophetas)')],
'Teodoreto de Ciro':[('Comentário aos doze','Comentário aos Doze Profetas (Interpretatio in XII prophetas)'),('Interpretação dos doze','Comentário aos Doze Profetas (Interpretatio in XII prophetas)')],
'Cornélio a Lápide':[('Comentários aos doze','Comentário aos Profetas Menores (Commentaria in duodecim prophetas minores)')],
'Dionísio, o Cartuxo':[('Comentário aos doze','Comentário aos Profetas Menores (Enarrationes in duodecim prophetas minores)')],
'Haimo de Auxerre':[('Exposição sobre os doze','Comentário aos Doze Profetas (Enarratio in duodecim prophetas minores)')],
'Ruperto de Deutz':[('Comentário aos doze','Comentário aos Doze Profetas (Commentaria in duodecim prophetas minores)'),('Sobre a glória','Comentário a Mateus, sobre a glória e a honra do Filho do homem (De gloria et honore Filii hominis)')],
'São Gregório Magno':[('Moralia','Morais sobre Jó (Moralia in Iob)'),('Homilias sobre Ez','Homilias sobre Ezequiel (Homiliae in Hiezechihelem)'),('Testemunhos','Exposição do Antigo e do Novo Testamento, compilada por Patério (De testimoniis)')],
'São Tomás de Aquino':[('Comentário à Carta aos Heb','Comentário à Carta aos Hebreus (Super Epistolam ad Hebraeos)'),('Suma Teol','Suma Teológica (Summa Theologiae)'),('Comentário aos Sal','Comentário aos Salmos (Super Psalmos)'),('Suma contra','Suma contra os gentios (Summa contra Gentiles)')],
'Filipe de Harvengt':[('Sobre a formação','Sobre a instrução dos clérigos (De institutione clericorum)')],
'São João Crisóstomo':[('Homilias sobre o Evangelho de Mat','Homilias sobre São Mateus (In Matthaeum homiliae)')],
'São Basílio Magno':[('Homilia em tempo','Homilia pregada em tempo de fome e seca (Homilia dicta tempore famis et siccitatis)'),('Homilia: Deus','Homilia «Deus não é autor dos males» (Quod Deus non est auctor malorum)')],
'Santo Agostinho':[('Sermões sobre','Sermões (Sermones)')],
'São Beda, o Venerável':[('Exposição sobre os Atos','Comentário aos Atos dos Apóstolos (Expositio super Acta Apostolorum)')],
'Gerhoh de Reichersberg':[('Comentário aos Sal','Comentário aos Salmos (Commentarius aureus in Psalmos)')],
'Alcuíno':[('Sobre três','Breve comentário a algumas sentenças de São Paulo (Commentatio brevis in quasdam sancti Pauli sententias)')],
'Santo Afonso Maria de Ligório':[('Nove discursos','Nove discursos para tempos de flagelos (Nove discorsi)')],
'São John Henry Newman':[('Sermões paroquiais','Sermões paroquiais e simples (Parochial and Plain Sermons)')],
}
K='https://khazarzar.skeptik.net/pgm/PG_Migne/'
J=K+'John%20Chrysostom_PG%2047-64/';B=K+'Basilius%20Caesariensis_PG%2029-32/';OR=K+'Origenes_PG%2011-17/In%20Jeremiam.pdf'
CI=K+'Cyril%20of%20Alexandria_PG%2068-77/Commentarius%20in%20xii%20prophetas%20minores.pdf'
L={'crisostomo-sacerdocio':J+'De%20sacerdotio.pdf','crisostomo-tito':J+'In%20epistulam%20ad%20Titum.pdf','crisostomo-job':J+'Commentarius%20in%20Job.pdf','crisostomo-mt-am3-6':J+'In%20Matthaeum.pdf','joao-am5-25':J+'In%20Acta%20apostolorum.pdf',
'basilio-deus-nao-autor':B+'Quod%20deus%20non%20est%20auctor%20malorum.pdf','basilio-fome-am3-8':B+'Homilia%20dicta%20tempore%20famis%20et%20siccitatis.pdf','basilio-am4-7-pai':B+'Homilia%20dicta%20tempore%20famis%20et%20siccitatis.pdf','basilio-am4-7-parte':B+'Enarratio%20in%20prophetam%20Isaiam.pdf',
'cirilo-am3-8':CI,'cirilo-am3-15':CI,'origenes-jer-am3-2':OR,'origenes-jer-am3-12':OR,'damasceno-fe':K+'John%20of%20Damascus_PG%2094-96/Expositio%20fidei.pdf','eusebio-salmos':K+'Eusebius%20Caesariensis_PG%2019-24/Commentaria%20in%20Psalmos.pdf','clemente-am4-11':K+'Clement%20of%20Alexandria_PG%2008-09/Paedagogus.pdf'}
P={'cirilo-am1-1-profeta':'prólogo a Amós','hildeberto-serm69-am1':'sermão 69, na festa de Santa Madalena','hildeberto-serm69-am2':'sermão 69, na festa de Santa Madalena','agostinho-serm-am1-3':'sermão 51, sobre as gerações de Cristo, cap. 24','ruperto-eccl':'cap. 5, sobre os quatro crimes de Amós','bernardo-moribus':'cap. 7, n. 28 (carta 42)','gregorio-past':'parte III, cap. 24','filipe-harveng-am3-2':'cap. 57','isidoro-sent':'livro III, cap. 1','origenes-jer-am3-2':'homilia 20, sobre Jr 20,7','hildeberto-serm-am3-3':'sermão 13, na Epifania do Senhor','crisostomo-job':'sobre os exemplos de Am 3,3-5','basilio-deus-nao-autor':'sobre Am 3,6','agostinho-adimanto':'cap. 26','damasceno-fe':'livro IV, cap. 19','cassiano-conf6':'conferência 6, do abade Teodoro, cap. 6','crisostomo-mt-am3-6':'homilia 22, sobre Mt 6,34','ruperto-victoria':'livro VIII, cap. 32','basilio-fome-am3-8':'n. 1, sobre Am 3,8','rabano-universo':'livro VIII, cap. 1, sobre os animais selvagens','gregorio-moralia-am3-8':'livro XXXII, cap. 11, sobre Jó 40','gregorio-moralia-am2-13':'livro XXXII, cap. 5, sobre Jó 40','damiao-bono':'cap. 1','eusebio-salmos':'sobre o Sl 70 (71) (PG 23, col. 776)','origenes-jer-am3-12':'homilia 5, sobre Jr 4,7','tomas-salmo44':'sobre o Sl 44 (45), n. 6','pedro-am4-1':'sermão 86, no sínodo','basilio-am4-7-pai':'sobre Am 4,7-8','hildeberto-am4-7':'sermão 32, no Domingo de Ramos, sobre Am 4,7-8','clemente-am4-11':'livro I, cap. 8, n. 69-70','afonso-flagelos':'discurso VII','alcuino-am4-12':'carta 198, a Gundrada','newman-advento':'vol. 5, sermão 1, «O culto, preparação para a vinda de Cristo»','basilio-am4-13':'livro III (PG 29, col. 669)','atanasio-am4-13':'carta I (PG 26, col. 536)','ruperto-mt-am2-6':'livro X','joao-paulo-ii-evangelium':'n. 49','crisostomo-sacerdocio':'livro VI','crisostomo-tito':'homilia 2','beda-tropos':'livro II, 1, sobre a metáfora','alcuino-am5-2':'sobre 1 Cor 6,18','antonio-sermao-litanias':'sermão nas Ladainhas','gregorio-am5-8':'discurso I (PG 35, col. 541)','olimpiodoro-am5-8':'sobre Ecl 1,7','basilio-am5-10':'sobre o Sl 33 (34)','pedro-am5-10':'cap. 5, da carta a Honesto, sobre Am 5,10-11','gregorio-am5-15':'sobre Amós, cap. 4','herve-am5-13':'livro I, sobre Is 5,6','ambrosio-am5-14':'cap. 6, n. 35','haimo-am5-18':'homilia 2, no 2º domingo do Advento','granada-guia':'livro II, cap. 20','gerhoh-am5-23':'sobre o Sl 70 (71),8','didimo-am5-23':'livro II, n. 85','joao-am5-25':'homilia 17, sobre At 7,42-44','beda-am5-26':'sobre At 7,43','afonso-sermao15':'sermão 15, para o 1º domingo da Quaresma'}
C={'atanasio-am4-13':('Εἴπατε γοῦν','Dizei, pois, se em algum'),'ambrosio-am5-14':('[...] Ubi ergo','[...] Onde, pois')}
S={'ruperto-am5-13':('quando, diante de juízes iníquos, porque o tempo era mau, se calou, como narra','O justo e prudente fez isso quando, diante de juízes iníquos, porque o tempo era mau, se calou, como narra','quando coram','Revera et in isto sermone valde veracem istum prophetam suum justus ac prudens ille fecit, quando coram'),
'ruperto-am5-24':('assim como a água','«O direito se revelará como a água, e a justiça como uma torrente impetuosa», porque, assim como a água','sicut aqua latentem','Et revelabitur, inquit, quasi aqua judicium, et justitia quasi torrens fortis, quia videlicet sicut aqua latentem')}
S['ruperto-am5-13']=(S['ruperto-am5-13'][0],'Na verdade, também nesta palavra aquele justo e prudente mostrou bem verdadeiro este seu profeta, quando, diante de juízes iníquos, porque o tempo era mau, se calou, como narra')+S['ruperto-am5-13'][2:]
us=set()
for f in sorted(glob.glob('wt/pesquisa/amos/00[12345]/achados-*.json')):
    c=f.split('/')[-2];A=json.load(open(f))
    for a in A:
        if not any(c==d and a['id'].startswith(p) for d,p in SEL): continue
        for st,o in O.get(a['autor'],[]):
            if a['obra'].startswith(st): a['obra']=o
        for p,v in L.items():
            if a['id'].startswith(p): a['fonte_url']=v;us.add('L'+p)
        for p,v in P.items():
            if a['id'].startswith(p): a['passagem']=v;us.add('P'+p)
        for p,(o,t) in C.items():
            if a['id'].startswith(p) and o in a['original']:
                a['original']=a['original'][:a['original'].index(o)].strip();a['traducao_pt']=a['traducao_pt'][:a['traducao_pt'].index(t)].strip();us.add('C'+p)
        for p,(d,pa,do,po) in S.items():
            if a['id'].startswith(p) and po not in a['original']:
                assert d in a['traducao_pt'] and do in a['original'],p
                a['traducao_pt']=a['traducao_pt'].replace(d,pa,1);a['original']=a['original'].replace(do,po,1)
        a['traducao_pt']=re.sub(r'[;:,]\.?$','.',a['traducao_pt'].strip())
        a['passagem']=re.sub(r' \(sobre (Am [^)]*)\)$',r', sobre \1',a['passagem'])
    json.dump(A,open(f,'w'),ensure_ascii=False,indent=1)
print('sem uso',[k for k in ['L'+x for x in L]+['P'+x for x in P]+['C'+x for x in C] if k not in us])
