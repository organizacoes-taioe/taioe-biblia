"""Orígenes (PG 11-17; De oratione, Hom. in Jer., Ep. ad Africanum) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-origenes.py

Grava 2macabeus/<ccc>/base/origenes-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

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
# Exhortatio ad martyrium 22-27 (PG 11,586-596): o trecho contínuo que cita 2 Mc 6-7 (Eleazar no § 22, os sete irmãos e a mãe nos §§ 23-27)
import re
for pdf, tit in [('Exhortatio ad martyrium.pdf', 'Exhortatio ad martyrium')]:
    for tx, _a, _t, url in G.baixar_lista('Origenes_PG 11-17', [(pdf, tit)], 'Orígenes', 'orig', falhas):
        sn, ix = G.sa(tx)
        pos = {}
        for k, rx in (('mi', r'22 και τουτο δε προσ τα προκειμενα'), ('m7', r'23 και οι επτα δε εν τοισ μακ+αβαικοισ'), ('mf', r'28 οποιον')):
            m = re.search(rx, sn)
            pos[k] = ix[m.start()] if m else None
        mi, m7, mf = [type('P', (), {'start': (lambda self, v=pos[k]: v)})() if pos[k] is not None else None for k in ('mi', 'm7', 'mf')]
        print('Exhortatio 22-27:', bool(mi), bool(m7), bool(mf))
        if mi and m7 and mf:
            nota = 'Trecho contínuo, não recorte por palavra-chave: Orígenes, Exhortatio ad martyrium (PG 11,586-596), §§ 22-27, que cita e comenta 2 Mc 6,18-31 (Eleazar, § 22) e 7 (os sete irmãos e a mãe, §§ 23-27). Texto da «Ψηφιακή Πατρολογία» (a numeração dos parágrafos é a da edição de Koetschau).'
            G.obra_inteira('2mc-gregos-origenes-exh-22', 'origenes-exhortatio-22-27', AUT['Orígenes'], 'Exhortatio ad martyrium, §§ 22-27 (Eleazar)', '11,586-596', tx[mi.start():m7.start()], url, 'Orígenes, Exhortatio ad martyrium § 22 (Eleazar)', nota, caps_forcar=6, tipo='trecho (§§ 22-27)', sufixo='trecho')
            G.obra_inteira('2mc-gregos-origenes-exh-23', 'origenes-exhortatio-22-27', AUT['Orígenes'], 'Exhortatio ad martyrium, §§ 22-27 (os sete irmãos)', '11,586-596', tx[m7.start():mf.start()], url, 'Orígenes, Exhortatio ad martyrium §§ 23-27 (os sete irmãos e a mãe)', nota, caps_forcar=7, tipo='trecho (§§ 22-27)', sufixo='trecho')
PISTAS = [(1, 'Orígenes, Exhortatio ad martyrium 22-27 (PG 11,586-596: cita 2 Mc 6-7 longamente, os sete irmãos e a mãe; varrida acima, conferir o trecho inteiro na PG), 33 e 36-37; De principiis II 1,5 (7,28 «ἐξ οὐκ ὄντων»: o grego se perdeu, em Rufino, latim: grupo latino; no grego, a Philocalia 24 e o Comentário a João I 17), Contra Celsum VIII 27; Comentário a João X 35-36 (Encênias, Jo 10,22: 1 Mc 4 e 2 Mc 10, pista) e a Epistula ad Africanum 3-4; Eusébio, HE VI 25,2 (cânon de Orígenes, «Σαρβὴθ Σαβανὲ ἘΛ» = 1 Mc) (indicação de memória, a conferir). Hom. in Iudices e outras: latim (Rufino).')]
G.lote('2mc-gregos-origenes', 'gregos-origenes', 'origenes', AUT, VOL, fontes, falhas, PISTAS, descr='Orígenes por nome, frase e LXX (Afr., Orat., Cels., Princ., Jo, Mt, Jr, Philoc., Mart., Sel. Ps., Ez, Lc)', obras_txt='as obras da PG 11–17 listadas no cabeçalho do script')
