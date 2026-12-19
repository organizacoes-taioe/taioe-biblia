"""Orígenes (PG 11–17) por nome, frase típica e citação da LXX de Tobias: Epistula ad Africanum (13: Tobias e Judite fora do cânon hebraico, mas lidos nas Igrejas), De oratione (11 e 14: Rafael apresenta a oração, Tb 12,12-15), Contra Celsum (V: anjos), De principiis, Commentarii in Joannem e in Matthaeum, In Jeremiam, Philocalia, Exhortatio ad martyrium, Selecta in Psalmos, Homiliae in Ezechielem e in Lucam.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-origenes.py

Grava tobias/<ccc>/base/origenes-<autor>-passagens.md. As Homiliae in Numeros e outras só existem em latim (Rufino): são do grupo latino, não deste. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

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
PISTAS = [(1, 'Orígenes, Epistula ad Africanum 13 (PG 11,76): Tobias e Judite não estão no cânon hebraico, mas as Igrejas os usam, e os judeus não os têm nem em hebraico nem entre os apócrifos (há aramaico/hebraico de Tobias, segundo ele): ver o trecho acima, se foi achado; Orígenes, Hom. in Num. (latim, Rufino) e In Matth.: grupo latino.'),
          (12, 'Orígenes, De oratione 11 e 14 (Rafael oferece a oração dos santos, Tb 12,12-15) e Contra Celsum V 4 e VIII (anjos): ver os trechos acima, se achados; Orígenes, Comentário a Romanos IX (latim; «Tobias», a esmola): grupo latino (indicação de memória, a conferir).'),
          (4, 'Orígenes, Hom. in Num. XI e In Lev. (latim, Rufino), com a citação «o que odeias não o faças a ninguém» e a esmola de Tb 4,10: grupo latino (indicação de memória, a conferir).')]
G.lote('tb-gregos-origenes', 'gregos-origenes', 'origenes', AUT, VOL, fontes, falhas, PISTAS, descr='Orígenes por nome, frase e LXX (Afr., Orat., Cels., Princ., Jo, Mt, Jr, Philoc., Mart., Sel. Ps., Ez, Lc)', obras_txt='as obras da PG 11–17 listadas no cabeçalho do script')
