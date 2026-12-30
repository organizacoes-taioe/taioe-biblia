import json,sys
W='/home/geremias/.cache/taioe-cont-jl1-4/wt/';sys.path.insert(0,W+'ferramentas')
import formato
L={1:{6:['Pois subiu contra a minha terra','uma nação poderosa e inumerável;','os seus dentes são dentes de leão,','e tem presas de leoa.'],
7:['Devastou a minha videira','e despedaçou a minha figueira;','descascou-a por completo e a jogou fora;','os seus ramos ficaram brancos.'],
9:['Foram cortadas da casa do Senhor','a oferenda e a libação;','estão de luto os sacerdotes,','os ministros do Senhor.'],
15:['Ai, que dia!','Pois está próximo o dia do Senhor','e vem, como devastação, do Todo-poderoso.'],
16:['Não foi diante dos nossos olhos','que foi cortado o alimento,','e, da casa do nosso Deus,','a alegria e a exultação?'],
18:['Como gemem os animais!','As manadas de bois andam aterrorizadas,','porque não há pasto para elas;','até os rebanhos de ovelhas padecem.']},
2:{11:['O Senhor faz ouvir a sua voz','à frente do seu exército,','pois é imenso o seu acampamento,','é poderoso quem executa a sua palavra;','sim, grande é o dia do Senhor','e muito terrível: quem poderá suportá-lo?'],
12:['Mas, mesmo agora, oráculo do Senhor,','voltai para mim de todo o vosso coração,','com jejum, com choro e com lamentos;'],
13:['rasgai os vossos corações, e não as vossas vestes,','e voltai para o Senhor, vosso Deus,','pois ele é clemente e compassivo,','lento para a ira e rico em misericórdia,','e se arrepende do mal.'],
14:['Quem sabe se ele não volta atrás e se arrepende,','e deixa depois de si uma bênção,','oferenda e libação','para o Senhor, vosso Deus?'],
15:['Tocai a trombeta em Sião,','proclamai um jejum sagrado,','convocai uma assembleia;'],
16:['reuni o povo, santificai a assembleia,','congregai os anciãos,','reuni as crianças e os que ainda mamam;','saia o noivo do seu quarto,','e a noiva, do seu aposento nupcial.'],
17:['Entre o vestíbulo e o altar,','chorem os sacerdotes, ministros do Senhor,','e digam: Poupa, Senhor, o teu povo,','não entregues a tua herança ao opróbrio,','ao domínio das nações.','Por que haveriam de dizer entre os povos:','Onde está o Deus deles?'],
23:['E vós, filhos de Sião, exultai','e alegrai-vos no Senhor, vosso Deus,','pois ele vos deu','a chuva da justiça','e fez descer sobre vós a chuva,','a do outono e a da primavera,','no primeiro mês.']},
3:{2:['até sobre os servos e as servas,','naqueles dias, derramarei o meu espírito.']},
4:{11:['Apressai-vos e vinde,','todas as nações ao redor,','e reuni-vos ali!','Faze descer, Senhor, os teus valentes!'],
19:['O Egito se tornará uma desolação,','e Edom, um deserto desolado,','por causa da violência contra os filhos de Judá,','pois derramaram sangue inocente na sua terra.'],
21:['Declararei inocente o sangue deles,','que eu não tinha declarado inocente;','e o Senhor habita em Sião.']}}
NP={1:[2,4,5,8,10,15,16,19],2:[3,6,10,15,17,20,21,24,26],3:[3,5],4:[4,7,11,14,16,19]}
TR={1:[(1,'A praga dos gafanhotos'),(13,'Chamado ao jejum e à súplica')],
2:[(1,'O dia do Senhor'),(12,'Voltai para mim de todo o coração'),(18,'O Senhor responde ao seu povo')],
3:[(1,'A efusão do espírito')],
4:[(1,'O julgamento das nações'),(9,'No vale da Decisão'),(18,'A bênção de Judá')]}
N={1:[(4,None,'São quatro nomes de gafanhotos, talvez as fases do seu crescimento: a praga vem em ondas, e cada uma devora o que a anterior deixou.'),
(9,'libação','Todos os dias se ofereciam no templo farinha, azeite e vinho (Ex 29,38-42). Sem colheita, o culto cessa.')],
2:[(12,None,'A Igreja lê este trecho (2,12-18) na missa da Quarta-feira de Cinzas.'),
(13,'vestes','Rasgar a roupa era sinal de luto e de penitência.'),
(17,'altar','O pátio dos sacerdotes, diante da entrada do templo.'),
(20,'ocidental','O mar oriental é o mar Morto; o ocidental, o Mediterrâneo.'),
(23,'primavera','A chuva do outono preparava a terra para a semeadura; a da primavera fazia amadurecer as espigas.')],
3:[(1,None,'Em outras Bíblias, este capítulo é o fim do capítulo 2 (2,28-32). São Pedro cita estas palavras no dia de Pentecostes (At 2,16-21).')],
4:[(1,None,'Em outras Bíblias, este é o capítulo 3.'),
(2,'Josafá','Josafá significa «o Senhor julga». É o mesmo vale que adiante se chama vale da Decisão, isto é, da sentença.'),
(3,'sortes','Os prisioneiros de guerra eram repartidos por sorteio e vendidos como escravos.'),
(8,'sabeus','Povo mercador do sul da Arábia.'),
(11,'valentes','O exército dos anjos.'),
(18,'Setim','O nome quer dizer «acácias», árvores de lugar seco.')]}
ESC={2:[{"id":"jl-2-23-chuva-ou-mestre","ref":"Jl 2,23","titulo":"Jl 2,23: «a chuva da justiça» ou «o mestre da justiça»?","contexto":"A palavra hebraica *moreh* quer dizer «mestre», e também «chuva do outono», como no fim deste mesmo versículo. A Vulgata antiga diz «o mestre da justiça», e nele alguns Padres viram Cristo; a Nova Vulgata diz «a chuva da justiça». O contexto fala da terra que volta a dar fruto.","opcoes":[{"id":"a","texto":"«pois ele vos deu a chuva da justiça»","nota":"Como a Nova Vulgata; combina com a chuva e as colheitas dos versículos vizinhos.","recomendada":True},{"id":"b","texto":"«pois ele vos deu o mestre da justiça»","nota":"Como a Vulgata antiga; é a forma que os Padres comentam."}]}]}
for c in L:
    f=f'{W}conteudo/joel/{c:03d}.json';d=json.load(open(f));vs=[i for i in d['texto'] if 'v' in i];o=[]
    ini=dict(TR[c])
    for i in vs:
        if i['v'] in L[c]: i['l']=L[c][i['v']]
        i.pop('np',None)
        if i['v'] in ini: o.append({'s':ini[i['v']]})
        elif i['v'] in NP[c]: i['np']=1
        o.append(i)
    d['texto']=o;d['trechos']=[{'id':str(k+1),'titulo':t,'de':a} for k,(a,t) in enumerate(TR[c])]
    d['notas']=[]
    for k,(v,ap,t) in enumerate(N[c]):
        n={'id':f'n{k+1:02d}','v':v}
        if ap:
            s=' '.join((i.get('t') or ' '.join(i['l'])) for i in vs if i['v']==v)
            if ap not in s: print('APOS',c,v,ap)
            n['apos']=ap
        n.update(texto=t,origem='revista do projeto antigo ou nova: contexto histórico');d['notas'].append(n)
    if c in ESC: d['revisao']={'escolhas':ESC[c]}
    open(f,'w').write(formato.dump(d)+'\n')
