"""Eusébio de Cesareia (PG 19–24): Historia ecclesiastica (VI 25: o cânon de Orígenes, sem Tobias; III 25: os escritos «contestados»), Demonstratio evangelica, Praeparatio, Eclogae, Comentários aos Salmos e a Isaías, Onomasticon, Vita Constantini, por nome, frase típica e citação da LXX de Tobias (Ass. Aqiqar no Praep. evang.).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-eusebio.py

Grava tobias/<ccc>/base/eusebio-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Eusébio': 'Eusébio de Cesareia (c. 265–339)'}
VOL = {'Eusébio': '19–24'}
falhas, fontes = [], []
fontes += G.colher('Eusebius Caesariensis_PG 19-24', 'Eusébio', [(x + '.pdf', x) for x in ['Demonstratio evangelica', 'Praeparatio evangelica__', 'Generalis elementaria introductio', 'De theophania', 'Fragmenta in Danielem', 'Commentarius in Isaiam', 'Quaestiones evangelicae ad Marinum', 'Quaestiones evangelicae ad Stephanum', 'Commentaria in Psalmos', 'Historia ecclesiastica', 'Onomasticon', 'De ecclesiastica theologia', 'De laudibus Constantini', 'Contra Marcellum', 'De vitis prophetarum']], falhas, 'euseb')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Eusébio, Historia ecclesiastica VI 25 (o cânon de Orígenes: «Esdras 1 e 2 em um só», sem Tobias nem Judite) e III 25 (escritos contestados): a lista não cita Tobias; ver o trecho, se achado.'), (14, 'Eusébio, Praeparatio evangelica e Chronicon (Aqiqar, Nínive): só se achados acima (indicação de memória, a conferir).')]
G.lote('tb-gregos-eusebio', 'gregos-eusebio', 'eusebio', AUT, VOL, fontes, falhas, PISTAS, descr='Eusébio de Cesareia por nome, frase e LXX', obras_txt='obras de Eusébio da PG 19–24 (lista no script)')
