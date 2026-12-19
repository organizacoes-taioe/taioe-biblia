"""Orígenes: obras da PG que podem tocar em Neemias 1–13 (Comm. in Joannem, De principiis, In Jeremiam, Philocalia, Epistula ad Africanum, Comm. in Matthaeum, Homiliae in Ezechielem e in Lucam, Exhortatio ad martyrium, De oratione), por palavra-chave e LXX. Hipólito: nada na pasta do khazarzar (só o ANF em inglês), ver os ausentes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ne-gregos-origenes.py

Obras (PDFs da «Ψηφιακή Πατρολογία», PG; khazarzar fora do ar: cópias do Wayback Machine; o PDF é apagado depois de extraído; capturas truncadas em 1 MiB são recusadas e anotadas): Commentarii in evangelium Joannis; De principiis; In Jeremiam (homilias); In Jeremiam (homilias, 2.ª captura); Philocalia; Epistula ad Africanum; Commentariorum series in evangelium Matthaei; Commentarium in evangelium Matthaei; Homiliae in Ezechielem; Homiliae in Lucam; Exhortatio ad martyrium; De oratione; Contra Celsum; Selecta in Psalmos; Fragmenta in Lamentationes.
Palavra-chave e citação da LXX de Neemias (2 Esdr 11–23) (REGRAS_NE em _neemias_gregos.py). Orígenes não tem comentário a Neemias conservado; o que há de Esdras-Neemias em Orígenes é a lista do cânon (Eusébio, HE VI 25: «Ἔσδρας αʹ βʹ ἐν ἑνί»), citada nas obras de Eusébio.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

PASTA = 'Origenes_PG 11-17'
OBRAS = [('Commentarii in evangelium Joannis.pdf', 'Commentarii in evangelium Joannis'), ('De principiis.pdf', 'De principiis'), ('In Jeremiam.pdf', 'In Jeremiam (homilias)'), ('In Jeremiam_.pdf', 'In Jeremiam (homilias, 2.ª captura)'), ('Philocalia.pdf', 'Philocalia'), ('Epistula ad Africanum.pdf', 'Epistula ad Africanum'), ('Commentariorum series in evangelium Matthaei.pdf', 'Commentariorum series in evangelium Matthaei'), ('Commentarium in evangelium Matthaei.pdf', 'Commentarium in evangelium Matthaei'), ('Homiliae in Ezechielem.pdf', 'Homiliae in Ezechielem'), ('Homiliae in Lucam.pdf', 'Homiliae in Lucam'), ('Exhortatio ad martyrium.pdf', 'Exhortatio ad martyrium'), ('De oratione.pdf', 'De oratione'), ('Contra Celsum.pdf', 'Contra Celsum'), ('Selecta in Psalmos.pdf', 'Selecta in Psalmos'), ('Fragmenta in Lamentationes.pdf', 'Fragmenta in Lamentationes')]
AUT = {'Orígenes': 'Orígenes de Alexandria (c. 185–253)'}
VOL = {'Orígenes': '11–17'}
falhas = []
fontes = G.baixar_lista(PASTA, OBRAS, 'Orígenes', 'orig', falhas)
print(len(fontes), 'obras;', falhas)
GR = 'gregos-origenes'
arquivos, tem, A_HITS = G.varrer(fontes, GR, 'obras', AUT, VOL)
for cap in C.CAPS:
    if 'Orígenes' not in tem.get(cap, set()):
        C.ausente(cap, GR, 'Orígenes, obras varridas por palavra-chave e citação da LXX (' + ', '.join(t for _, _, t, _ in fontes) + '): sem trecho que trate deste capítulo.')
for f in falhas:
    C.pista(1, GR, 'Orígenes' + ', obra não varrida (' + f + '); tentar de novo ou ler direto na PG.')
C.pista(1, GR, 'Hipólito de Roma (PG 10): a pasta do khazarzar traz só o ANF em inglês (sem PDF grego); o comentário a Daniel de Hipólito (setenta semanas, Ciro) é de edição moderna (SC 14): não varrido; indicação de memória, a conferir.')
C.pista(8, GR, 'Orígenes, comentário ao Sl 1 (a lista do cânon, que Eusébio transmite em HE VI 25, com «Esdras 1 e 2 em um só», isto é, Esdras-Neemias num só livro) e a lenda de 4 Esd 14: o Selecta in Psalmos só foi varrido se não veio truncado (1 MiB). Indicação de memória, a conferir.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('ne-gregos-origenes', 'Orígenes por palavra-chave e LXX (Jo, Princ., Jr, Philoc., Afr., Mt, Ez, Lc, Mart., Orat.); Hipólito sem fonte', sorted(tem), arquivos, ('não baixado: ' + '; '.join(falhas) + '; ' if falhas else '') + f'janelas aproximadas')
