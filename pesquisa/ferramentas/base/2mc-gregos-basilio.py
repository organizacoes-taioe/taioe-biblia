"""São Basílio de Cesareia (PG 29-32) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens (as homilias inteiras sobre 2 Mc 6-7 estão em Nazianzeno e Crisóstomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-basilio.py

Grava 2macabeus/<ccc>/base/basilio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Basílio': 'São Basílio de Cesareia (c. 330–379)'}
VOL = {'Basílio': '29–32'}
falhas, fontes = [], []
fontes += G.colher('Basilius Caesariensis_PG 29-32', 'Basílio', [(x + '.pdf', x) for x in ['Homiliae super Psalmos', 'Homilia in Psalmum XXXVII 1', 'Homilia dicta tempore famis et siccitatis', 'Homilia in illud Attende tibi ipsi', 'Homilia adversus eos qui irascuntur', 'Homilia de gratiarum actione', 'Homilia de invidia', 'Homilia de misericordia et judicio', 'Homilia de paenitentia', 'Homilia in Psalmum CXV', 'Homilia in Psalmum CXXII', 'In Psalmum XXVIII', 'Homilia in divites', 'Quod rebus mundanis adhaerendum non sit', 'In ebriosos', 'Homilia dicta in Lacisis', 'Homilia de virginitate', 'Consolatoria ad aegrotum', 'Homilia exhortatoria ad sanctum baptisma', 'Homilia in principium proverbiorum', 'Quod deus non est auctor malorum', 'Homilia in aquas', 'Homilia de spiritu sancto', 'Oratio pro inimicis et amicis', 'Sermo de contubernalibus', 'In quadraginta martyres Sebastenses', 'In Mamantem martyrem', 'In Gordium martyrem', 'In Barlaam martyrem', 'Regulae morales', 'Constitutiones asceticae', 'Asceticon magnum', 'Epistulae', 'Homiliae in hexaemeron', 'Enarratio in prophetam Isaiam', 'Adversus Eunomium', 'Sermones de moribus a Symeone Metaphrasta collecti', 'Epitimia', 'Sermo 10', 'Sermo 11', 'Sermo 12', 'Sermo 13', 'Sermo 14', 'Sermo 15']], falhas, 'bas')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Basílio, In quadraginta martyres Sebastenses (PG 31,508-525), In Gordium e In Mamantem, e Epístolas: os Macabeus e Eleazar como modelo de martírio (2 Mc 6-7): só se achados acima; Homilia de gratiarum actione e Hexaémeron I 7 (criação do nada): a conferir se aludem a 2 Mc 7,28 (indicação de memória).')]
G.lote('2mc-gregos-basilio', 'gregos-basilio', 'basilio', AUT, VOL, fontes, falhas, PISTAS, descr='Basílio por nome, frase e LXX (homilias, Regras, Epístolas, Isaías, Hexaémeron)', obras_txt='homilias, Regulae morales, Epistulae, Hexaemeron, In Isaiam, Adversus Eunomium, Asceticon')
