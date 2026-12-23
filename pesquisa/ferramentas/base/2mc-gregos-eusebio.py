"""Eusébio de Cesareia (PG 19-24) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens (as homilias inteiras sobre 2 Mc 6-7 estão em Nazianzeno e Crisóstomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-eusebio.py

Grava 2macabeus/<ccc>/base/eusebio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Eusébio': 'Eusébio de Cesareia (c. 265–339)'}
VOL = {'Eusébio': '19–24'}
falhas, fontes = [], []
fontes += G.colher('Eusebius Caesariensis_PG 19-24', 'Eusébio', [(x + '.pdf', x) for x in ['Demonstratio evangelica', 'Praeparatio evangelica__', 'Generalis elementaria introductio', 'De theophania', 'Fragmenta in Danielem', 'Commentarius in Isaiam', 'Quaestiones evangelicae ad Marinum', 'Quaestiones evangelicae ad Stephanum', 'Commentaria in Psalmos', 'Historia ecclesiastica', 'Onomasticon', 'De ecclesiastica theologia', 'De laudibus Constantini', 'Contra Marcellum', 'De vitis prophetarum']], falhas, 'euseb')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Eusébio, Historia ecclesiastica III 10,6 (Josefo, «Sobre o império da razão» = 4 Macabeus, com a história de Eleazar e dos sete irmãos), VI 25 (cânon de Orígenes, «Σαρβὴθ Σαβανὲ ἘΛ» = 1 Mc); Praeparatio VII (criação do nada), Chronicon (Antíoco, Judas; armênio/latim): o Chronicon só como pista, o resto se achado acima (indicação de memória, a conferir).')]
G.lote('2mc-gregos-eusebio', 'gregos-eusebio', 'eusebio', AUT, VOL, fontes, falhas, PISTAS, descr='Eusébio de Cesareia por nome, frase e LXX', obras_txt='obras de Eusébio da PG 19–24 (lista no script)')
