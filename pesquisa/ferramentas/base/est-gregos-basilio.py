"""São Basílio de Cesareia (PG 29-32) por nome, frase típica e citação da LXX de Ester (REGRAS_EST em _ester_gregos.py). Nenhum Padre grego comentou Ester seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 est-gregos-basilio.py

Grava ester/<ccc>/base/basilio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_gregos as G, _ester_comum as C

AUT = {'Basílio': 'São Basílio de Cesareia (c. 330–379)'}
VOL = {'Basílio': '29–32'}
falhas, fontes = [], []
fontes += G.colher('Basilius Caesariensis_PG 29-32', 'Basílio', [(x + '.pdf', x) for x in ['Homiliae super Psalmos', 'Homilia in Psalmum XXXVII 1', 'Homilia dicta tempore famis et siccitatis', 'Homilia in illud Attende tibi ipsi', 'Homilia adversus eos qui irascuntur', 'Homilia de gratiarum actione', 'Homilia de invidia', 'Homilia de misericordia et judicio', 'Homilia de paenitentia', 'Homilia in Psalmum CXV', 'Homilia in Psalmum CXXII', 'In Psalmum XXVIII', 'Homilia in divites', 'Quod rebus mundanis adhaerendum non sit', 'In ebriosos', 'Homilia dicta in Lacisis', 'Homilia de virginitate', 'Consolatoria ad aegrotum', 'Homilia exhortatoria ad sanctum baptisma', 'Homilia in principium proverbiorum', 'Quod deus non est auctor malorum', 'Homilia in aquas', 'Homilia de spiritu sancto', 'Oratio pro inimicis et amicis', 'Sermo de contubernalibus', 'In quadraginta martyres Sebastenses', 'In Mamantem martyrem', 'In Gordium martyrem', 'In Barlaam martyrem', 'Regulae morales', 'Constitutiones asceticae', 'Asceticon magnum', 'Epistulae', 'Homiliae in hexaemeron', 'Enarratio in prophetam Isaiam', 'Adversus Eunomium', 'Sermones de moribus a Symeone Metaphrasta collecti', 'Epitimia', 'Sermo 10', 'Sermo 11', 'Sermo 12', 'Sermo 13', 'Sermo 14', 'Sermo 15']], falhas, 'bas')
print(len(fontes), 'obras;', falhas)
PISTAS = [(4, 'Basílio, cartas e homilias sobre o jejum (De jejunio, hom. 1-2, PG 31): Ester jejuou três dias (Est 4,16): só se achado acima (indicação de memória, a conferir).')]
G.lote('est-gregos-basilio', 'gregos-basilio', 'basilio', AUT, VOL, fontes, falhas, PISTAS, descr='Basílio por nome, frase e LXX (homilias, Regras, Epístolas, Isaías, Hexaémeron)', obras_txt='homilias, Regulae morales, Epistulae, Hexaemeron, In Isaiam, Adversus Eunomium, Asceticon')
