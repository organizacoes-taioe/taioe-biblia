"""São João Crisóstomo: obras maiores que tocam em Neemias 1–13 (o muro de Jerusalém, Neemias e Sanabalat, a leitura da Lei por Esdras, as dívidas e a usura, o sábado, as mulheres estrangeiras, as setenta semanas): Adversus Judaeos (PG 48),
Contra Judaeos gentiles et haereticos (Demonstratio, PG 48), In Isaiam, Interpretatio in Danielem, In oraculum Zachariae, Fragmenta in Jeremiam, In epistulam ad Hebraeos, In Genesim, Expositiones in Psalmos,
Prooemia in Psalmos, De paenitentia, In Matthaeum, In Joannem (PDFs da PG do khazarzar, pelo Wayback; PDF apagado depois de extraído). Palavra-chave e citação da LXX de Neemias (2 Esdr 11–23) (REGRAS_NE).
NÃO há comentário de Crisóstomo a Neemias. As 29 obras pequenas já varridas estão em ne-gregos-padres.py.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ne-gregos-crisostomo.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

PASTA = 'John Chrysostom_PG 47-64'
OBRAS = [('Adversus Judaeos.pdf', 'Adversus Judaeos (orationes)'), ('Contra Judaeos gentiles et haereticos.pdf', 'Contra Judaeos, gentiles et haereticos (Demonstratio quod Christus sit Deus)'),
         ('In Isaiam.pdf', 'In Isaiam'), ('Interpretatio in Danielem prophetam.pdf', 'Interpretatio in Danielem prophetam'), ('In oraculum Zacharia.pdf', 'In oraculum Zachariae'),
         ('Fragmenta in Jeremiam.pdf', 'Fragmenta in Jeremiam'), ('In epistulam ad Hebraeos.pdf', 'In epistulam ad Hebraeos'), ('In Genesim sermones.pdf', 'In Genesim sermones'),
         ('Expositiones in Psalmos.pdf', 'Expositiones in Psalmos'), ('Prooemia in Psalmos.pdf', 'Prooemia in Psalmos'), ('De paenitentia.pdf', 'De paenitentia'),
         ('In Matthaeum.pdf', 'In Matthaeum'), ('In Joannem.pdf', 'In Joannem')]
AUT = {'Crisóstomo': 'São João Crisóstomo (c. 349–407; obras atribuídas: conferir)'}
VOL = {'Crisóstomo': '47–64'}
falhas = []
fontes = G.baixar_lista(PASTA, OBRAS, 'Crisóstomo', 'crisx', falhas)
print(len(fontes), 'obras;', falhas)
GR = 'gregos-crisostomo'
arquivos, tem, A_HITS = G.varrer(fontes, GR, 'obras', AUT, VOL)
for cap in C.CAPS:
    if 'Crisóstomo' not in tem.get(cap, set()):
        C.ausente(cap, GR, 'Crisóstomo, obras maiores varridas por palavra-chave e citação da LXX (' + ', '.join(t for _, _, t, _ in fontes) + '): sem trecho que trate deste capítulo; não há comentário seu a Neemias.')
for f in falhas:
    for cap in (1,):
        C.pista(cap, GR, 'Crisóstomo, obra não varrida (' + f + '); tentar de novo ou ler direto na PG.')
C.pista(5, GR, 'Crisóstomo, homilias sobre a esmola e a usura (Ne 5,1-13; PG 48-64: In Matthaeum, De eleemosyna): obras pequenas varridas em ne-gregos-padres; In Psalmos 14 e Ex 22,24 (juros): indicação de memória, a conferir.')
C.pista(13, GR, 'Crisóstomo, In Matthaeum e Adv. Judaeos (o sábado e o descanso, Ne 13,15-22; Jr 17,21-27): ver os trechos acima se houver; indicação de memória, a conferir.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('ne-gregos-crisostomo', 'Crisóstomo, obras maiores por palavra-chave e LXX (Adv. Judaeos, In Isaiam, In Danielem, In Zachariam, In Hebr., In Gen., In Ps., In Mt., In Joh.)',
            sorted(c for c in tem), arquivos, ('não baixado: ' + '; '.join(falhas) + '; ' if falhas else '') + 'janelas aproximadas')
