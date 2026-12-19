"""São Basílio de Cesareia (PG 29–32): homilias (esmola, ricos, jejum, gratidão, virgindade, Salmos, Hexaémeron), Regras morais, Epístolas e Isaías, por nome, frase típica e citação da LXX de Tobias (esmola e oração com jejum, Tb 12,8; Rafael e os anjos custódios: Adv. Eunomium III, Tb 5).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-basilio.py

Grava tobias/<ccc>/base/basilio-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Basílio': 'São Basílio de Cesareia (c. 330–379)'}
VOL = {'Basílio': '29–32'}
falhas, fontes = [], []
fontes += G.colher('Basilius Caesariensis_PG 29-32', 'Basílio', [(x + '.pdf', x) for x in ['Homiliae super Psalmos', 'Homilia in Psalmum XXXVII 1', 'Homilia dicta tempore famis et siccitatis', 'Homilia in illud Attende tibi ipsi', 'Homilia adversus eos qui irascuntur', 'Homilia de gratiarum actione', 'Homilia de invidia', 'Homilia de misericordia et judicio', 'Homilia de paenitentia', 'Homilia in Psalmum CXV', 'Homilia in Psalmum CXXII', 'In Psalmum XXVIII', 'Homilia in divites', 'Quod rebus mundanis adhaerendum non sit', 'In ebriosos', 'Homilia dicta in Lacisis', 'Homilia de virginitate', 'Consolatoria ad aegrotum', 'Homilia exhortatoria ad sanctum baptisma', 'Homilia in principium proverbiorum', 'Quod deus non est auctor malorum', 'Homilia in aquas', 'Homilia de spiritu sancto', 'Oratio pro inimicis et amicis', 'Sermo de contubernalibus', 'In quadraginta martyres Sebastenses', 'In Mamantem martyrem', 'In Gordium martyrem', 'In Barlaam martyrem', 'Regulae morales', 'Constitutiones asceticae', 'Asceticon magnum', 'Epistulae', 'Homiliae in hexaemeron', 'Enarratio in prophetam Isaiam', 'Adversus Eunomium', 'Sermones de moribus a Symeone Metaphrasta collecti', 'Epitimia', 'Sermo 10', 'Sermo 11', 'Sermo 12', 'Sermo 13', 'Sermo 14', 'Sermo 15']], falhas, 'bas')
print(len(fontes), 'obras;', falhas)
PISTAS = [(5, 'Basílio, Adversus Eunomium III 1 (PG 29): o anjo companheiro de Tobias como figura dos anjos tutelares; Homilia in Psalmum 33 (anjo que acampa em redor dos que o temem): ver os trechos acima (indicação de memória, a conferir).'), (12, 'Basílio, Hom. in Ps. 14 e Hom. de gratiarum actione (esmola): os trechos de Tb 12,8-9 só entram se achados acima (indicação de memória, a conferir).')]
G.lote('tb-gregos-basilio', 'gregos-basilio', 'basilio', AUT, VOL, fontes, falhas, PISTAS, descr='Basílio por nome, frase e LXX (homilias, Regras, Epístolas, Isaías, Hexaémeron)', obras_txt='homilias, Regulae morales, Epistulae, Hexaemeron, In Isaiam, Adversus Eunomium, Asceticon')
