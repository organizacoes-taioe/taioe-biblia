"""Eusébio de Cesareia (PG 19-24) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-eusebio.py

Grava 1macabeus/<ccc>/base/eusebio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Eusébio': 'Eusébio de Cesareia (c. 265–339)'}
VOL = {'Eusébio': '19–24'}
falhas, fontes = [], []
fontes += G.colher('Eusebius Caesariensis_PG 19-24', 'Eusébio', [(x + '.pdf', x) for x in ['Demonstratio evangelica', 'Praeparatio evangelica__', 'Generalis elementaria introductio', 'De theophania', 'Fragmenta in Danielem', 'Commentarius in Isaiam', 'Quaestiones evangelicae ad Marinum', 'Quaestiones evangelicae ad Stephanum', 'Commentaria in Psalmos', 'Historia ecclesiastica', 'Onomasticon', 'De ecclesiastica theologia', 'De laudibus Constantini', 'Contra Marcellum', 'De vitis prophetarum']], falhas, 'euseb')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Eusébio, Historia ecclesiastica VI 25 (cânon de Orígenes: «Macabeus» fora dos 22, ΣΑΡΒΗΘ ΣΑΒΑΝΑΙ ΕΛ); Chronicon (Antíoco Epifânio, Judas, Jônatas, Simão; texto armênio/latim de Jerônimo) e Demonstratio VIII (Dn 9,24-27): o Chronicon só como pista, o resto se achado acima (indicação de memória, a conferir).')]
G.lote('1mc-gregos-eusebio', 'gregos-eusebio', 'eusebio', AUT, VOL, fontes, falhas, PISTAS, descr='Eusébio de Cesareia por nome, frase e LXX', obras_txt='obras de Eusébio da PG 19–24 (lista no script)')
