"""Orígenes (PG 11-17; De oratione, Hom. in Jer., Ep. ad Africanum) por nome, frase típica e citação da LXX de Judite (REGRAS_JDT em _judite_gregos.py). Nenhum Padre grego comentou Judite seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jdt-gregos-origenes.py

Grava judite/<ccc>/base/origenes-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_gregos as G, _judite_comum as C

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
PISTAS = [(1, 'Orígenes, Epistula ad Africanum 13 (PG 11,76): Judite e Tobias fora do cânon hebraico, mas usados pelas Igrejas; In Jud. e Hom. in Jer. citam o nome: ver os trechos acima (indicação de memória, a conferir).'),
          (9, 'Orígenes, De oratione e In Jeremiam hom.: a prece de Judite (Jdt 9) como modelo de oração de quem confia só em Deus: ver os trechos, se achados (indicação de memória, a conferir). Hom. in Iudices: latim (Rufino), grupo latino.')]
G.lote('jdt-gregos-origenes', 'gregos-origenes', 'origenes', AUT, VOL, fontes, falhas, PISTAS, descr='Orígenes por nome, frase e LXX (Afr., Orat., Cels., Princ., Jo, Mt, Jr, Philoc., Mart., Sel. Ps., Ez, Lc)', obras_txt='as obras da PG 11–17 listadas no cabeçalho do script')
