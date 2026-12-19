"""São João Damasceno (PG 94–96): Expositio fidei (II 3: os anjos), Sacra parallela (florilégio com extratos bíblicos, entre eles Tobias), De sacris jejuniis, De virtutibus et vitiis, Vita Barlaam et Joasaph, Orationes de imaginibus, Homilias e Comentários a Paulo, por nome, frase típica e citação da LXX de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-damasceno.py

Grava tobias/<ccc>/base/damasceno-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Damasceno': 'São João Damasceno (c. 675–c. 749)'}
VOL = {'Damasceno': '94–96'}
falhas, fontes = [], []
fontes += G.colher('John of Damascus_PG 94-96', 'Damasceno', [(x + '.pdf', x) for x in ['Expositio fidei', 'Sacra parallela', 'Sacra parallela Rupefucaldina', 'Sacra parallela recensiones secundum alphabeti', 'De sacris jejuniis', 'De virtutibus et vitiis', 'De octo spiritibus nequitiae', 'Vita Barlaam et Joasaph', 'Orationes de imaginibus tres', 'Oratio de his qui in fide dormierunt', 'Commentarii in epistulas Pauli', 'Fragmenta in Matthaeum', 'Fragmenta in Lucam', 'Homilia in ficum arefactam', 'Laudatio sanctae Barbarae', 'Passio sancti Artemii', 'Contra Manichaeos', 'De haeresibus', 'Qua ratione homo imago dei', 'Quid est homo', 'De sancta trinitate', 'Institutio elementaris', 'Dialectica sive Capita philosophica']], falhas, 'dam')
print(len(fontes), 'obras;', falhas)
PISTAS = [(5, 'João Damasceno, De fide orthodoxa II 3 (os anjos; PG 94,865-880) e Sacra parallela: o anjo de Tobias: ver os trechos acima, se achados (indicação de memória, a conferir).')]
G.lote('tb-gregos-damasceno', 'gregos-damasceno', 'damasceno', AUT, VOL, fontes, falhas, PISTAS, descr='João Damasceno por nome, frase e LXX (Expositio fidei, Sacra parallela, De sacris jejuniis etc.)', obras_txt='obras de Damasceno da PG 94–96 (lista no script)')
