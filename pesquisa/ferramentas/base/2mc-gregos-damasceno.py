"""São João Damasceno (PG 94-96) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens (as homilias inteiras sobre 2 Mc 6-7 estão em Nazianzeno e Crisóstomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-damasceno.py

Grava 2macabeus/<ccc>/base/damasceno-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Damasceno': 'São João Damasceno (c. 675–c. 749)'}
VOL = {'Damasceno': '94–96'}
falhas, fontes = [], []
fontes += G.colher('John of Damascus_PG 94-96', 'Damasceno', [(x + '.pdf', x) for x in ['Expositio fidei', 'Sacra parallela', 'Sacra parallela Rupefucaldina', 'Sacra parallela recensiones secundum alphabeti', 'De sacris jejuniis', 'De virtutibus et vitiis', 'De octo spiritibus nequitiae', 'Vita Barlaam et Joasaph', 'Orationes de imaginibus tres', 'Oratio de his qui in fide dormierunt', 'Commentarii in epistulas Pauli', 'Fragmenta in Matthaeum', 'Fragmenta in Lucam', 'Homilia in ficum arefactam', 'Laudatio sanctae Barbarae', 'Passio sancti Artemii', 'Contra Manichaeos', 'De haeresibus', 'Qua ratione homo imago dei', 'Quid est homo', 'De sancta trinitate', 'Institutio elementaris', 'Dialectica sive Capita philosophica']], falhas, 'dam')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'João Damasceno, Expositio fidei IV 17 (PG 94,1180: cânon do AT sem Macabeus, pista de cânon), Oratio de his qui in fide dormierunt (PG 95,247-278: orações pelos mortos; cita 2 Mc 12,43-45?) e Sacra parallela (florilégio, 2 Mc 6-7 sob «mártires»): só se achados acima (indicação de memória, a conferir).')]
G.lote('2mc-gregos-damasceno', 'gregos-damasceno', 'damasceno', AUT, VOL, fontes, falhas, PISTAS, descr='João Damasceno por nome, frase e LXX (Expositio fidei, Sacra parallela, De sacris jejuniis etc.)', obras_txt='obras de Damasceno da PG 94–96 (lista no script)')
