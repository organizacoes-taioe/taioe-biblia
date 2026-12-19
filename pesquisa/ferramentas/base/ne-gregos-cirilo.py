"""São Cirilo de Alexandria: obras da PG que tocam em Neemias 1–13 por palavra-chave e LXX (Commentarius in Isaiam, In XII prophetas minores — Ageu e Zacarias: Zorobabel e Josué —, Fragmenta in Danielem e in Jeremiam, Collectio dictorum veteris testamenti, De adoratione, Glaphyra, Expositio in Psalmos, Contra Julianum, Fragmenta in libros Regum). Cirilo não tem comentário a Neemias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ne-gregos-cirilo.py

Obras (PDFs da «Ψηφιακή Πατρολογία», PG; khazarzar fora do ar: cópias do Wayback Machine; o PDF é apagado depois de extraído; capturas truncadas em 1 MiB são recusadas e anotadas): Commentarius in Isaiam prophetam; Commentarius in XII prophetas minores; Fragmenta in Danielem; Fragmenta in Jeremiam; Collectio dictorum veteris testamenti; De adoratione et cultu in spiritu et veritate; Glaphyra in Pentateuchum; Expositio in Psalmos; Contra Julianum; Fragmenta in libros Regum; Fragmenta in Ezechielem.
Palavra-chave e citação da LXX de Neemias (2 Esdr 11–23) (REGRAS_NE em _neemias_gregos.py). Cirilo não tem comentário a Neemias; os trechos achados são de obras que citam o livro (o muro, Sanabalat, a leitura da Lei) ou paralelos.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

PASTA = 'Cyril of Alexandria_PG 68-77'
OBRAS = [('Commentarius in Isaiam prophetam.pdf', 'Commentarius in Isaiam prophetam'), ('Commentarius in xii prophetas minores.pdf', 'Commentarius in XII prophetas minores'), ('Fragmenta in Danielem.pdf', 'Fragmenta in Danielem'), ('Fragmenta in Jeremiam.pdf', 'Fragmenta in Jeremiam'), ('Collectio dictorum veteris testamenti.pdf', 'Collectio dictorum veteris testamenti'), ('De adoratione et cultu in spiritu et veritate.pdf', 'De adoratione et cultu in spiritu et veritate'), ('Glaphyra in Pentateuchum.pdf', 'Glaphyra in Pentateuchum'), ('Expositio in Psalmos.pdf', 'Expositio in Psalmos'), ('Contra Julianum.pdf', 'Contra Julianum'), ('Fragmenta in libros Regum.pdf', 'Fragmenta in libros Regum'), ('Fragmenta in Ezechielem.pdf', 'Fragmenta in Ezechielem')]
AUT = {'Cirilo': 'São Cirilo de Alexandria (c. 376–444)'}
VOL = {'Cirilo': '68–77'}
falhas = []
fontes = G.baixar_lista(PASTA, OBRAS, 'Cirilo', 'cir', falhas)
print(len(fontes), 'obras;', falhas)
GR = 'gregos-cirilo'
arquivos, tem, A_HITS = G.varrer(fontes, GR, 'obras', AUT, VOL)
for cap in C.CAPS:
    if 'Cirilo' not in tem.get(cap, set()):
        C.ausente(cap, GR, 'Cirilo de Alexandria, obras varridas por palavra-chave e citação da LXX (' + ', '.join(t for _, _, t, _ in fontes) + '): sem trecho que trate deste capítulo.')
for f in falhas:
    C.pista(1, GR, 'Cirilo' + ', obra não varrida (' + f + '); tentar de novo ou ler direto na PG.')
C.pista(2, GR, 'Cirilo, In Isaiam (PG 70; Is 58,12 «edificador de muros», Is 60,10 «estrangeiros edificarão teus muros») e In Zachariam (PG 72; Zc 2,4-5 Jerusalém sem muros): paralelos do muro de Neemias; ver os trechos se a obra foi varrida (indicação de memória, a conferir).')
C.pista(8, GR, 'Cirilo, Contra Iulianum e De adoratione (PG 68–76): a leitura pública da Lei por Esdras (Ne 8) e a restauração dos livros (4 Esd 14): só se aparecer acima; indicação de memória, a conferir.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('ne-gregos-cirilo', 'Cirilo de Alexandria por palavra-chave e LXX (In Is., In XII proph., Fragm. Dan./Jer., Collectio, De adoratione, Glaphyra, In Ps., Contra Iul., Fragm. Reg.)', sorted(tem), arquivos, ('não baixado: ' + '; '.join(falhas) + '; ' if falhas else '') + f'janelas aproximadas')
