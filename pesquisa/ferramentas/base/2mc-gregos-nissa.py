"""São Gregório de Nissa (PG 44-46) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens (as homilias inteiras sobre 2 Mc 6-7 estão em Nazianzeno e Crisóstomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-nissa.py

Grava 2macabeus/<ccc>/base/nissa-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Nissa': 'São Gregório de Nissa (c. 335–c. 395)'}
VOL = {'Nissa': '44–46'}
falhas, fontes = [], []
fontes += G.colher('Gregory of Nyssa_PG 44-46', 'Nissa', [(x + '.pdf', x) for x in ['De beneficentia', 'Contra usurarios', 'De pauperum amore', 'De virginitate', 'De vita Mosis', 'In Ecclesiasten', 'Orationes viii de beatitudinibus', 'Oratio catechetica magna', 'De instituto Christiano', 'De perfectione Christiana ad Olympium monachum', 'De mortuis non esse dolendum', 'De infantibus praemature abreptis', 'De oratione dominica orationes v', 'Dialogus de anima et resurrectione', 'In inscriptiones Psalmorum', 'Testimonia adversus Judaeos', 'De iis qui baptismum differunt', 'Epistulae', 'In sanctum pascha', 'In diem luminum', 'Contra fornicarios', 'Adversus eos qui castigationes aegre ferunt', 'De professione Christiana ad Harmonium', 'De opificio hominis', 'In Canticum canticorum', 'Vita sanctae Macrinae', 'Encomium in xl martyres i', 'Encomium in xl martyres ii', 'De pythonissa ad Theodosium episcopum', 'De sancto Theodoro', 'In illud Quatenus uni ex his fecistis mihi fecistis', 'Epistula canonica ad Letoium']], falhas, 'nissa')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Gregório de Nissa, Encomium in XL martyres (PG 46,749-788; I e II), De anima et resurrectione e De mortuis non esse dolendum (oração pelos mortos): só se achados acima (indicação de memória, a conferir).')]
G.lote('2mc-gregos-nissa', 'gregos-nissa', 'nissa', AUT, VOL, fontes, falhas, PISTAS, descr='Gregório de Nissa por nome, frase e LXX (De beneficentia, De virginitate, Vita Mosis, In Eccl., Beatitudes etc.)', obras_txt='obras da PG 44–46 listadas no script')
