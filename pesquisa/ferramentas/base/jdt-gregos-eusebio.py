"""Eusébio de Cesareia (PG 19-24) por nome, frase típica e citação da LXX de Judite (REGRAS_JDT em _judite_gregos.py). Nenhum Padre grego comentou Judite seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jdt-gregos-eusebio.py

Grava judite/<ccc>/base/eusebio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_gregos as G, _judite_comum as C

AUT = {'Eusébio': 'Eusébio de Cesareia (c. 265–339)'}
VOL = {'Eusébio': '19–24'}
falhas, fontes = [], []
fontes += G.colher('Eusebius Caesariensis_PG 19-24', 'Eusébio', [(x + '.pdf', x) for x in ['Demonstratio evangelica', 'Praeparatio evangelica__', 'Generalis elementaria introductio', 'De theophania', 'Fragmenta in Danielem', 'Commentarius in Isaiam', 'Quaestiones evangelicae ad Marinum', 'Quaestiones evangelicae ad Stephanum', 'Commentaria in Psalmos', 'Historia ecclesiastica', 'Onomasticon', 'De ecclesiastica theologia', 'De laudibus Constantini', 'Contra Marcellum', 'De vitis prophetarum']], falhas, 'euseb')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Eusébio, Historia ecclesiastica VI 25 (cânon de Orígenes, sem Judite); Chronicon (Holofernes e Nabucodonosor; texto armênio/latim, Jerônimo): só pista (indicação de memória, a conferir).')]
G.lote('jdt-gregos-eusebio', 'gregos-eusebio', 'eusebio', AUT, VOL, fontes, falhas, PISTAS, descr='Eusébio de Cesareia por nome, frase e LXX', obras_txt='obras de Eusébio da PG 19–24 (lista no script)')
