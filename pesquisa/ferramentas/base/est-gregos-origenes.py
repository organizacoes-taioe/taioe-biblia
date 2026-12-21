"""Orígenes (PG 11-17; De oratione, Hom. in Jer., Ep. ad Africanum) por nome, frase típica e citação da LXX de Ester (REGRAS_EST em _ester_gregos.py). Nenhum Padre grego comentou Ester seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 est-gregos-origenes.py

Grava ester/<ccc>/base/origenes-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_gregos as G, _ester_comum as C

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
PISTAS = [(4, 'Orígenes, De oratione 13-14 (PG 11,461-468): a oração de Ester e de Mardoqueu (acréscimos C, Est 4,17) como modelo de oração; Epistula ad Africanum 13 (PG 11,76): Ester e a numeração dos livros; In Jeremiam e Hom. in Iudices: ver os trechos, se achados (indicação de memória, a conferir). Homilias em latim (Rufino): grupo latino.'),
          (1, 'Orígenes, Epistula ad Africanum: Ester entre os livros do cânon hebraico (é a Esther dos 22 livros, na lista de Eusébio, HE VI 25) (indicação de memória, a conferir).')]
G.lote('est-gregos-origenes', 'gregos-origenes', 'origenes', AUT, VOL, fontes, falhas, PISTAS, descr='Orígenes por nome, frase e LXX (Afr., Orat., Cels., Princ., Jo, Mt, Jr, Philoc., Mart., Sel. Ps., Ez, Lc)', obras_txt='as obras da PG 11–17 listadas no cabeçalho do script')
