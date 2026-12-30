import json,sys
W='/home/geremias/.cache/taioe-cont-am1-5/wt/';sys.path.insert(0,W+'ferramentas')
import formato
def x(s): return [a.strip() for a in s.split(' / ')]
L={1:{3:x('Assim diz o Senhor: / Pelos três crimes de Damasco, / e pelos quatro, não revogarei a sentença: / porque trilharam Galaad / com trilhos de ferro,'),
11:x('Assim diz o Senhor: / Pelos três crimes de Edom, / e pelos quatro, não revogarei a sentença: / porque perseguiu à espada o seu irmão / e sufocou toda compaixão; / a sua ira despedaça sem cessar, / e ele guarda para sempre o seu furor;'),
14:x('atearei fogo às muralhas de Rabá, / e ele devorará os seus palácios / entre gritos de guerra, no dia da batalha, / em meio à tempestade, no dia do furacão;')},
2:{1:x('Assim diz o Senhor: / Pelos três crimes de Moab, / e pelos quatro, não revogarei a sentença: / porque queimou os ossos do rei de Edom / até reduzi-los a cal,'),
4:x('Assim diz o Senhor: / Pelos três crimes de Judá, / e pelos quatro, não revogarei a sentença: / porque rejeitaram a lei do Senhor / e não guardaram os seus estatutos; / as suas mentiras os desviaram, / aquelas que os seus pais tinham seguido;'),
7:x('esmagam no pó da terra / a cabeça dos fracos / e desviam o caminho dos humildes; / o filho e o pai vão à mesma moça, / para profanar o meu santo nome;'),
11:x('Suscitei profetas dentre os vossos filhos / e nazireus dentre os vossos jovens. / Não é assim, filhos de Israel? / Oráculo do Senhor.'),
13:x('Eis que vou esmagar-vos / no lugar onde estais, / como esmaga a carroça / carregada de feixes.')},
3:{3:x('Andam dois homens juntos / sem estarem de acordo?'),
5:x('Cai o pássaro por terra, na rede, / se não lhe armaram um laço? / Salta do chão a rede / sem ter apanhado nada?'),
9:x('Fazei ouvir nos palácios de Azoto / e nos palácios da terra do Egito / e dizei: Reuni-vos sobre os montes de Samaria / e vede quantas desordens há no meio dela / e quantos oprimidos no seu seio.'),
11:x('Por isso assim diz o Senhor Deus: / O inimigo cercará a terra, / lançará por terra a tua força, / e os teus palácios serão saqueados.'),
12:x('Assim diz o Senhor: / Como o pastor arranca da boca do leão / duas patas ou um pedaço de orelha, / assim serão arrancados os filhos de Israel / que habitam em Samaria, / na beira de um leito / e num divã de Damasco.'),
15:x('Destruirei a casa de inverno / com a casa de verão; / perecerão as casas de marfim, / e muitas casas terão fim, / oráculo do Senhor.')},
4:{7:x('Também vos neguei a chuva, / quando ainda faltavam três meses para a colheita; / mandei chuva sobre uma cidade / e sobre outra cidade não a mandei; / um campo recebeu chuva, / e o campo sobre o qual não choveu secou.'),
9:x('Eu vos feri com o vento abrasador e com a ferrugem; / os vossos numerosos jardins e vinhas, / as vossas figueiras e oliveiras, / o gafanhoto cortador os devorou; / mas não voltastes para mim, / oráculo do Senhor.'),
13:x('pois eis aquele que forma os montes e cria o vento, / que revela ao homem o seu pensamento, / que faz da aurora escuridão / e caminha sobre as alturas da terra: / Senhor, Deus dos exércitos, é o seu nome.')},
5:{2:x('Caiu, e não tornará a levantar-se, / a virgem de Israel; / jaz abandonada na sua terra, / e não há quem a levante.'),
7:x('Eles transformam o direito em absinto / e lançam por terra a justiça.'),
8:x('Aquele que fez as Plêiades e o Órion, / que muda em manhã a sombra da morte / e escurece o dia em noite, / que chama as águas do mar / e as derrama sobre a face da terra: / Senhor é o seu nome.'),
11:x('Por isso, porque pisais o fraco / e lhe tomais um tributo de trigo, / construístes casas de pedra lavrada, / mas não habitareis nelas; / plantastes vinhas deliciosas, / mas não bebereis o seu vinho.'),
12:x('Pois conheço os vossos numerosos crimes / e os vossos enormes pecados: / oprimis o justo, aceitais suborno / e, à porta, repelis os pobres.'),
20:x('Não será trevas o dia do Senhor, e não luz? / Não será escuridão, sem nenhum brilho?'),
22:x('Ainda que me ofereçais holocaustos, / não aceitarei as vossas oferendas / e não olharei para os sacrifícios / dos vossos animais cevados.'),
25:x('Acaso me oferecestes sacrifícios e oferendas no deserto, / durante quarenta anos, casa de Israel?'),
26:x('Carregastes Sacut, o vosso rei, / e Caivã, as vossas imagens, / a estrela do vosso deus, / que fizestes para vós.')}}
T={1:{1:'Palavras de Amós, que era um dos pastores de Técua, visões que ele teve a respeito de Israel no tempo de Ozias, rei de Judá, e no tempo de Jeroboão, filho de Joás, rei de Israel, dois anos antes do terremoto.'}}
TR={1:[(1,'O Senhor ruge de Sião'),(3,'Os crimes das nações vizinhas')],
2:[(1,'Contra Moab e Judá'),(6,'Contra Israel')],
3:[(1,'O Senhor falou: quem não profetizará?'),(9,'Contra Samaria')],
4:[(1,'Contra as mulheres de Samaria'),(4,'Mas não voltastes para mim')],
5:[(1,'Buscai o Senhor e vivereis'),(18,'O dia do Senhor e o culto que ele rejeita')]}
NP={1:[2,6,9,11,13],2:[4,9,13],3:[3,7,13],4:[6,7,9,10,11,12],5:[4,7,8,10,14,16,21,25]}
N={1:[(1,'Amós','Amós era de Judá, mas pregou no reino do norte, por volta de 760 a.C., num tempo de riqueza e de injustiça.'),
(3,'quatro','«Três crimes, e quatro»: modo de dizer que a medida está cheia.'),
(3,'ferro','O trilho era uma prancha com pontas, puxada sobre as espigas para soltar o grão.'),
(6,'Edom','Os prisioneiros de guerra eram vendidos como escravos.'),
(11,'irmão','O irmão de Edom é Israel: os dois povos descendem de Esaú e de Jacó.')],
2:[(1,'cal','Queimar os ossos de um morto era negar-lhe a sepultura, a maior das ofensas.'),
(6,None,'Depois dos povos vizinhos, o profeta chega aos seus próprios ouvintes.'),
(8,'penhor','A lei mandava devolver antes da noite o manto tomado em penhor, porque o pobre dormia coberto com ele (Ex 22,25-26).'),
(11,'nazireus','Homens consagrados a Deus por um voto, que não bebiam vinho (Nm 6,1-21).')],
3:[(2,'conheci','Conhecer, aqui, é escolher com amor.'),
(6,None,'Nota do tradutor: a desgraça de que se fala é a calamidade, e não o pecado.'),
(9,'Azoto','Cidade dos filisteus. Os estrangeiros são chamados como testemunhas.'),
(12,'orelha','O pastor levava ao dono os restos do animal devorado, para provar que não o tinha roubado (Ex 22,12).'),
(14,'altar','As pontas dos quatro cantos do altar, em que se agarrava quem buscava refúgio (1 Rs 1,50).'),
(15,'marfim','Casas com móveis e paredes enfeitados de placas de marfim.')],
4:[(1,'Basã','Região de bons pastos, a leste do Jordão, famosa pelo gado gordo. O profeta fala às mulheres ricas de Samaria.'),
(3,'Armon','Lugar desconhecido.'),
(4,None,'O profeta fala com ironia: Betel e Guilgal eram santuários do reino do norte.'),
(6,'limpos','Limpos porque não havia o que comer.'),
(9,'ferrugem','Doença que seca as espigas.')],
5:[(1,'lamentação','O profeta canta por Israel o lamento que se cantava pelos mortos.'),
(6,'José','O reino do norte, onde ficavam as tribos de Efraim e Manassés, filhos de José.'),
(7,'absinto','Planta amarga.'),
(10,'porta','Os julgamentos se faziam à porta da cidade.'),
(18,None,'O povo esperava esse dia como o da vitória sobre os inimigos.'),
(26,'Caivã','Sacut e Caivã eram deuses dos astros, adorados na Mesopotâmia.')]}
ESC={2:[{"id":"am-2-13-esmagar-ou-ranger","ref":"Am 2,13","titulo":"Am 2,13: «vou esmagar-vos» ou «rangerei debaixo de vós»?","contexto":"O verbo hebraico só aparece aqui, e o seu sentido é incerto. A Nova Vulgata entende «esmagar». A Vulgata antiga diz «rangerei debaixo de vós, como range a carroça carregada de feno», e nela alguns Padres viram Deus que suporta com paciência o peso dos nossos pecados.","opcoes":[{"id":"a","texto":"«Eis que vou esmagar-vos no lugar onde estais, como esmaga a carroça carregada de feixes»","nota":"Como a Nova Vulgata; combina com os versículos seguintes, em que ninguém consegue fugir.","recomendada":True},{"id":"b","texto":"«Eis que vou ranger debaixo de vós, como range a carroça carregada de feixes»","nota":"Como a Vulgata antiga; é a forma que os Padres latinos comentam."}]}]}
for c in TR:
    f=f'{W}conteudo/amos/{c:03d}.json';d=json.load(open(f));vs=[i for i in d['texto'] if 'v' in i];o=[];ini=dict(TR[c])
    for i in vs:
        if i['v'] in L.get(c,{}): i.pop('t',None);i['l']=L[c][i['v']]
        if i['v'] in T.get(c,{}): i['t']=T[c][i['v']]
        i.pop('np',None)
        if i['v'] in ini: o.append({'s':ini[i['v']]})
        elif i['v'] in NP[c]: i['np']=1
        o.append(i)
    d['texto']=o;d['trechos']=[{'id':str(k+1),'titulo':t,'de':a} for k,(a,t) in enumerate(TR[c])];d['notas']=[]
    for k,(v,ap,t) in enumerate(N[c]):
        n={'id':f'n{k+1:02d}','v':v}
        if ap:
            s=' '.join((i.get('t') or ' '.join(i['l'])) for i in vs if i['v']==v)
            if ap not in s: print('APOS',c,v,ap)
            n['apos']=ap
        n.update(texto=t,origem='revista do projeto antigo ou nova: contexto histórico');d['notas'].append(n)
    if c in ESC: d['revisao']={'escolhas':ESC[c]}
    open(f,'w').write(formato.dump(d)+'\n')
