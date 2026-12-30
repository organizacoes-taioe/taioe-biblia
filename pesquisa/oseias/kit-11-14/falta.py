import json,glob,re,unicodedata,difflib,os
def n(s):
    s=unicodedata.normalize('NFD',re.sub(r'-\s*\n\s*','',s).lower()).replace('ς','σ').replace('j','i').replace('v','u').replace('æ','ae').replace('œ','oe')
    return re.sub('[^a-zα-ω]','',s)
C='wt/pesquisa/cache/'
G={'antonio':glob.glob(C+'eclo-46-51/modernos/ant/**/*',recursive=True),'irineu':glob.glob(C+'oseias-1-5/antigos-a/sanctiiren*')+glob.glob(C+'eclo-*/**/*iren*',recursive=True)+glob.glob(C+'sabedoria/sanctiiren*'),
'resto':[f for f in glob.glob(C+'oseias-11-14/modernos/*')+glob.glob('wt/pesquisa/oseias/01[1234]/base/*')+glob.glob(C+'oseias*/modernos/*')]}
T={}
def tx(f):
    if f not in T: T[f]=n(open(f,errors='replace').read())
    return T[f]
us={}
for c in ['011','012','013','014']:
    for t in json.load(open(f'wt/pesquisa/oseias/{c}/temas.json')).values():
        for x in t:
            for i in x['itens']: us[i]=c
al='''tomas-mt2 bento catecismo-208 alberto-os11-11 antonio irineu tomas-st-i-q1 tomas-hebreus lapide-os12-6 lapide-os12-15 lapide-os14-6 lapide-os14-9 alberto-os14-10'''.split()
for f in glob.glob('wt/pesquisa/oseias/01[1234]/achados-*.json'):
    for a in json.load(open(f)):
        if a['id'] not in us or not a['id'].startswith(tuple(al)): continue
        g=G['antonio'] if a['id'].startswith('antonio') else G['irineu'] if a['id'].startswith('irineu') else G['resto']
        o=n(a['original'].replace('[...]',''));best=(0,'','')
        for x in g:
            if not os.path.isfile(x) or x.endswith('.pdf'): continue
            s=tx(x);pos=[p-i for i in range(0,len(o)-14,7) for p in [s.find(o[i:i+14])] if p>=0]
            if not pos: continue
            m=max(pos,key=lambda q:sum(abs(q-r)<80 for r in pos)); w=s[max(0,m-30):m+len(o)+60]
            r=sum(b.size for b in difflib.SequenceMatcher(None,o,w,False).get_matching_blocks() if b.size>2)/len(o)
            if r>best[0]: best=(r,x.split('/')[-1],[o[i1:i2]+'>'+w[j1:j2] for tg,i1,i2,j1,j2 in difflib.SequenceMatcher(None,o,w,False).get_opcodes() if tg!='equal'][:12])
        print(us[a['id']],a['id'][:45],round(best[0],2),best[1],best[2])
