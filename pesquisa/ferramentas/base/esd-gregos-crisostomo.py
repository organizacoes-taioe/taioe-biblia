"""São João Crisóstomo: obras maiores que tocam em Esdras 1–10 (Ciro e o edito, o retorno e o segundo templo, Zorobabel, Esdras e a Lei, as mulheres estrangeiras, as setenta semanas): Adversus Judaeos (PG 48),
Contra Judaeos gentiles et haereticos (Demonstratio, PG 48), In Isaiam, Interpretatio in Danielem, In oraculum Zachariae, Fragmenta in Jeremiam, In epistulam ad Hebraeos, In Genesim, Expositiones in Psalmos,
Prooemia in Psalmos, De paenitentia, In Matthaeum, In Joannem (PDFs da PG do khazarzar, pelo Wayback; PDF apagado depois de extraído). Palavra-chave e citação da LXX de Esdras B (REGRAS_ESD).
NÃO há comentário de Crisóstomo a Esdras. As 29 obras pequenas já varridas estão em esd-gregos-padres.py.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 esd-gregos-crisostomo.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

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
nA = G.pistas_esdras_a(GR, A_HITS, cap_alvo=2)
for cap in C.CAPS:
    if 'Crisóstomo' not in tem.get(cap, set()):
        C.ausente(cap, GR, 'Crisóstomo, obras maiores varridas por palavra-chave e citação da LXX (' + ', '.join(t for _, _, t, _ in fontes) + '): sem trecho que trate deste capítulo; não há comentário seu a Esdras.')
for f in falhas:
    for cap in (1,):
        C.pista(cap, GR, 'Crisóstomo, obra não varrida (' + f + '); tentar de novo ou ler direto na PG.')
C.pista(1, GR, 'Crisóstomo, Hom. in Ps. e In Isaiam: Ciro «ungido» e a volta do exílio (Is 44,28–45,13; Esd 1); ver também Contra Judaeos (o templo reconstruído sob Ciro e destruído de novo, Demonstratio 3?).')
C.gravar_extras(GR)
C.finalizar()
G.registrar('esd-gregos-crisostomo', 'Crisóstomo, obras maiores por palavra-chave e LXX (Adv. Judaeos, In Isaiam, In Danielem, In Zachariam, In Hebr., In Gen., In Ps., In Mt., In Joh.)',
            sorted(c for c in tem), arquivos, ('não baixado: ' + '; '.join(falhas) if falhas else '') + f'; Esdras A só como pista ({nA} obras); janelas aproximadas')
