"""São Gregório de Nissa (PG 44-46) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-nissa.py

Grava 1macabeus/<ccc>/base/nissa-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Nissa': 'São Gregório de Nissa (c. 335–c. 395)'}
VOL = {'Nissa': '44–46'}
falhas, fontes = [], []
fontes += G.colher('Gregory of Nyssa_PG 44-46', 'Nissa', [(x + '.pdf', x) for x in ['De beneficentia', 'Contra usurarios', 'De pauperum amore', 'De virginitate', 'De vita Mosis', 'In Ecclesiasten', 'Orationes viii de beatitudinibus', 'Oratio catechetica magna', 'De instituto Christiano', 'De perfectione Christiana ad Olympium monachum', 'De mortuis non esse dolendum', 'De infantibus praemature abreptis', 'De oratione dominica orationes v', 'Dialogus de anima et resurrectione', 'In inscriptiones Psalmorum', 'Testimonia adversus Judaeos', 'De iis qui baptismum differunt', 'Epistulae', 'In sanctum pascha', 'In diem luminum', 'Contra fornicarios', 'Adversus eos qui castigationes aegre ferunt', 'De professione Christiana ad Harmonium', 'De opificio hominis', 'In Canticum canticorum', 'Vita sanctae Macrinae', 'Encomium in xl martyres i', 'Encomium in xl martyres ii', 'De pythonissa ad Theodosium episcopum', 'De sancto Theodoro', 'In illud Quatenus uni ex his fecistis mihi fecistis', 'Epistula canonica ad Letoium']], falhas, 'nissa')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Gregório de Nissa: sem passagem esperada de I Macabeus; só se achada acima (indicação de memória, a conferir).')]
G.lote('1mc-gregos-nissa', 'gregos-nissa', 'nissa', AUT, VOL, fontes, falhas, PISTAS, descr='Gregório de Nissa por nome, frase e LXX (De beneficentia, De virginitate, Vita Mosis, In Eccl., Beatitudes etc.)', obras_txt='obras da PG 44–46 listadas no script')
