# obras iguais às já publicadas e passagens achadas na fonte; rodar DEPOIS do prov.py e do acertos.py
import json,glob
O={('Santo Alberto Magno','Comentário aos doze Profetas (Enarr'):'Comentário aos Profetas Menores (Enarrationes in duodecim prophetas minores)',
('São Tomás de Aquino','Suma Teológica'):'Suma Teológica (Summa Theologiae)',
('São João Cassiano','Sobre a encarnação do Senhor'):'A encarnação do Senhor, contra Nestório (De incarnatione Christi)',
('Santo Afonso Maria de Ligório','Nove discursos em'):'Nove discursos para tempos de flagelos (Nove discorsi)',
('Gerhoh de Reichersberg','Comentário aos Salmos'):'Comentário aos Salmos (Commentarius aureus in Psalmos)',
('Quodvultdeus (atribuído)','Sobre as promessas'):'Livro das promessas e predições de Deus (De promissionibus et praedictionibus Dei)',
('Smaragdo de Saint-Mihiel','Coleção'):'Coletâneas sobre as epístolas e os evangelhos (Collectiones in epistolas et evangelia)',
('Guiberto de Nogent','Tropologias'):'Tropologias sobre Oseias, Amós e as Lamentações (Tropologiae)',
('São Bruno de Segni','Exposição sobre os Salmos'):'Exposição dos Salmos (Expositio in Psalmos)',
('Papa Francisco','Homilia do Domingo de Ramos'):'Homilia do Domingo de Ramos, 5 de abril de 2020'}
P={'leao-os13-14':'sermão 59, oitavo sobre a Paixão','gregorio-moralia-os13-11':'livro XXV, cap. 16, sobre Os 13,11','fulgencio-os13-14':'carta 14, a Ferrando, sobre Os 13,14',
'gilberto-hoyland':'sermão 15, sobre Os 13,15','pedro-de-blois-os14-3':'sermão 41, na festa de Todos os Santos','cassiano-os14-10':'conferência 24, cap. 25'}
for f in glob.glob('wt/pesquisa/oseias/01[1234]/achados-*.json'):
    A=json.load(open(f))
    for a in A:
        for (au,o),n in O.items():
            if a['autor']==au and a['obra'].startswith(o): a['obra']=n
        for p,v in P.items():
            if a['id'].startswith(p): a['passagem']=v
    json.dump(A,open(f,'w'),ensure_ascii=False,indent=1)
