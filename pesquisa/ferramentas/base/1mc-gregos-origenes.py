"""Orígenes (PG 11-17; De oratione, Hom. in Jer., Ep. ad Africanum) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-origenes.py

Grava 1macabeus/<ccc>/base/origenes-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Orígenes': 'Orígenes de Alexandria (c. 185–253)'}
VOL = {'Orígenes': '11–17'}
OBRAS = [('Epistula ad Africanum.pdf', 'Epistula ad Africanum'), ('De oratione.pdf', 'De oratione'), ('Contra Celsum.pdf', 'Contra Celsum'), ('De principiis.pdf', 'De principiis'),
         ('Commentarii in evangelium Joannis.pdf', 'Commentarii in evangelium Joannis'), ('Commentariorum series in evangelium Matthaei.pdf', 'Commentariorum series in evangelium Matthaei'),
         ('Commentarium in evangelium Matthaei.pdf', 'Commentarium in evangelium Matthaei'), ('In Jeremiam.pdf', 'In Jeremiam (homilias)'), ('In Jeremiam_.pdf', 'In Jeremiam (homilias, 2.ª captura)'),
         ('Philocalia.pdf', 'Philocalia'), ('Exhortatio ad martyrium.pdf', 'Exhortatio ad martyrium'), ('Selecta in Psalmos.pdf', 'Selecta in Psalmos'), ('Homiliae in Ezechielem.pdf', 'Homiliae in Ezechielem'),
         ('Homiliae in Lucam.pdf', 'Homiliae in Lucam'), ('Fragmenta in Lamentationes.pdf', 'Fragmenta in Lamentationes')]
falhas = []
fontes = G.baixar_lista('Origenes_PG 11-17', OBRAS, 'Orígenes', 'orig', falhas)
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Orígenes, Comentário a João X 35-36 (Encênias, Jo 10,22: «Encênias» e Judas Macabeu?), Contra Celsum e Epistula ad Africanum; Eusébio, HE VI 25,2 transmite o cânon de Orígenes, com «Σαρβὴθ Σαβαναιέλ» (= 1 Mc?) fora dos 22: só se achado acima (indicação de memória, a conferir). Hom. in Iudices e outras: latim (Rufino), grupo latino.')]
G.lote('1mc-gregos-origenes', 'gregos-origenes', 'origenes', AUT, VOL, fontes, falhas, PISTAS, descr='Orígenes por nome, frase e LXX (Afr., Orat., Cels., Princ., Jo, Mt, Jr, Philoc., Mart., Sel. Ps., Ez, Lc)', obras_txt='as obras da PG 11–17 listadas no cabeçalho do script')
