import json,sys
W='/home/geremias/.cache/taioe-cont-am6-9/wt/';sys.path.insert(0,W+'ferramentas')
import formato
def x(s): return [a.strip() for a in s.split(' / ')]
L={6:{2:x('Passai por Calane e vede; / ide de lá a Emat, a grande, / e descei a Gat dos filisteus. / São elas melhores do que estes reinos? / É o território delas maior que o vosso?'),
10:x('um parente virá buscar o morto / e queimá-lo, para levar os ossos para fora da casa, / e dirá ao que está no fundo da casa: / Há ainda alguém contigo? / Ele responderá: Ninguém. / E o outro dirá: Silêncio! / Não se deve mencionar o nome do Senhor.'),
12:x('Correm cavalos sobre os rochedos, / ou se lavra ali com bois? / Mas vós transformastes o direito em veneno / e o fruto da justiça em absinto.'),
13:x('Vós vos alegrais por Lodabar / e dizeis: Não foi com a nossa força / que tomamos Carnaim?')},
7:{},
8:{3:x('Naquele dia, os cânticos do templo serão gemidos, / oráculo do Senhor Deus; / serão muitos os cadáveres, / em toda parte serão jogados: silêncio!'),
5:x('vós que dizeis: Quando passará a lua nova, / para vendermos o trigo? / E o sábado, para abrirmos os celeiros, / para diminuirmos a medida e aumentarmos o siclo / e falsearmos as balanças,'),
8:x('Não tremerá a terra por causa disso, / e não ficarão de luto todos os que nela habitam? / Não subirá toda ela como o rio, / não se agitará e baixará como o rio do Egito?'),
10:x('transformarei as vossas festas em luto / e todos os vossos cantos em lamentação; / farei que todos vistam pano de saco / e que todas as cabeças sejam raspadas; / farei que seja como o luto por um filho único, / e o seu fim, como um dia amargo.'),
13:x('Naquele dia desfalecerão de sede / as virgens formosas e os jovens.')},
9:{5:x('O Senhor, Deus dos exércitos, / toca a terra, e ela se derrete; / ficam de luto todos os que nela habitam; / ela sobe toda como o rio / e baixa como o rio do Egito.'),
11:x('Naquele dia erguerei / a tenda de Davi, que caiu, / e fecharei as suas brechas; / levantarei o que estava em ruínas / e a reconstruirei como nos dias antigos,'),
2:x('Ainda que cavem até a morada dos mortos, / de lá a minha mão os tirará; / ainda que subam ao céu, / de lá os farei descer.'),
13:x('Eis que vêm dias, / oráculo do Senhor, / em que o lavrador alcançará o ceifeiro, / e o que pisa as uvas, o que semeia; / os montes destilarão vinho novo, / e todas as colinas se derreterão.'),
14:x('Mudarei a sorte do meu povo Israel; / reconstruirão as cidades devastadas / e nelas habitarão, / plantarão vinhas e beberão o seu vinho, / cultivarão pomares e comerão os seus frutos.')}}
T={7:{3:'O Senhor se arrependeu disso: Não acontecerá, disse o Senhor.',
4:'Eis o que o Senhor Deus me mostrou: o Senhor Deus chamava o fogo para a contenda, e o fogo devorou o grande abismo e ia devorando também a terra.',
6:'O Senhor se arrependeu disso: Também isto não acontecerá, disse o Senhor Deus.',
7:'Eis o que ele me mostrou: o Senhor estava de pé sobre um muro levantado a prumo, com um fio de prumo na mão.',
8:'O Senhor me disse: Que vês, Amós? Respondi: Um fio de prumo. E o Senhor disse: Eis que vou pôr um fio de prumo no meio do meu povo Israel; não tornarei a perdoar-lhe.'}}
TR={6:[(1,'Ai dos que vivem tranquilos'),(8,'O Senhor detesta o orgulho de Jacó')],
7:[(1,'Os gafanhotos, o fogo e o fio de prumo'),(10,'Amós e Amasias')],
8:[(1,'Chegou o fim para o meu povo'),(4,'Contra os que exploram os pobres'),(9,'A fome da palavra do Senhor')],
9:[(1,'Ninguém escapará'),(11,'A tenda de Davi será reerguida')]}
NP={6:[3,4,7,9,11,12,13],7:[4,7,14,16],8:[2,7,11,13],9:[2,5,7,8,9,13,14]}
N={6:[(2,'filisteus','Três cidades que já tinham caído nas mãos de inimigos.'),
(6,'José','O reino do norte, onde ficavam as tribos de Efraim e Manassés, filhos de José.'),
(10,'Senhor','Os que sobrevivem têm medo até de dizer o nome de Deus, para não atrair um novo castigo.'),
(13,'Carnaim','Duas cidades que o rei Jeroboão II tinha reconquistado. O nome da primeira soa, em hebraico, como «coisa de nada».'),
(14,'Arabá','De Emat, ao norte, à Arabá, ao sul: todo o território de Israel.')],
7:[(1,'rei','O primeiro corte do capim era do rei; o que brotava depois era o sustento do povo.'),
(8,'povo Israel','O fio de prumo mostra se a parede está torta e tem de ser derrubada.'),
(10,'Betel','O santuário principal do reino do norte, fundado pelo primeiro rei Jeroboão (1 Rs 12,26-33).'),
(14,'sicômoros','«Filho de profeta» era o membro de um grupo de profetas. Amós vivia do seu trabalho, e não da profecia. O sicômoro é uma figueira de frutos pobres.'),
(17,'impura','Terra estrangeira, onde não se podia oferecer culto ao Senhor.')],
8:[(2,'maduras','Em hebraico, «fruta madura» e «fim» têm quase o mesmo som.'),
(5,'siclo','Vendiam menos trigo do que diziam e cobravam mais: o siclo era o peso com que se media a prata do pagamento. Na lua nova e no sábado não se fazia comércio.'),
(8,'Egito','O Nilo, que sobe e baixa todos os anos.'),
(10,'raspadas','Pano de saco e cabeça raspada eram sinais de luto.'),
(14,'Bersabeia','Dã e Bersabeia, no extremo norte e no extremo sul do país, tinham santuários. O «pecado de Samaria» é o ídolo que lá se adorava.')],
9:[(3,'Carmelo','Monte coberto de mata, à beira do mar.'),
(7,'Caftor','A ilha de Creta.'),
(11,'Davi','A casa real de Davi. São Tiago cita estes versículos no concílio de Jerusalém, para receber os pagãos na Igreja (At 15,16-17).'),
(13,'semeia','A colheita será tão grande que não terminará antes da semeadura seguinte.')]}
ESC={7:[{"id":"am-7-7-prumo-ou-colher","ref":"Am 7,7-8","titulo":"Am 7,7-8: «fio de prumo» ou «colher de pedreiro»?","contexto":"A palavra hebraica só aparece aqui, e o seu sentido é incerto. Muitas traduções modernas entendem o fio de prumo, com que se vê se a parede está torta. A Vulgata diz «colher de pedreiro», a ferramenta de quem reboca o muro, e é ela que os Padres latinos comentam.","opcoes":[{"id":"a","texto":"«o Senhor estava de pé sobre um muro levantado a prumo, com um fio de prumo na mão»","nota":"Combina com o juízo que vem depois, e com 2 Rs 21,13, em que o prumo também é imagem do juízo.","recomendada":True},{"id":"b","texto":"«o Senhor estava de pé sobre um muro rebocado, com uma colher de pedreiro na mão»","nota":"Como a Vulgata; é a forma que os Padres latinos comentam."}]}]}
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
