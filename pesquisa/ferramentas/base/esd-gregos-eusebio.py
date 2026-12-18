"""Eusébio de Cesareia: Demonstratio evangelica, Praeparatio evangelica, Eclogae/Generalis elementaria introductio, De theophania, Fragmenta in Danielem, Commentarius in Isaiam, Quaestiones evangelicae e Comentário aos Salmos, por capítulo de Esdras 1–10 (Ciro e o edito, Dario, Artaxerxes, as setenta semanas de Dn 9 e a volta do exílio, Zorobabel e a genealogia de Cristo, Esdras e a Lei).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 esd-gregos-eusebio.py

Obras (PDFs da «Ψηφιακή Πατρολογία», PG; khazarzar fora do ar: cópias do Wayback Machine; o PDF é apagado depois de extraído; capturas truncadas em 1 MiB são recusadas e anotadas): Demonstratio evangelica; Praeparatio evangelica; Generalis elementaria introductio (Eclogae propheticae); De theophania; Fragmenta in Danielem; Commentarius in Isaiam; Quaestiones evangelicae ad Stephanum (genealogia de Cristo); Quaestiones evangelicae ad Marinum; Commentaria in Psalmos; Historia ecclesiastica (Esdras e o cânon, HE IV 26 e VI 25).
Palavra-chave e citação da LXX de Esdras B (REGRAS_ESD em _esdras_gregos.py); o Esdras A (três pajens) só vai como pista. O Chronicon grego está perdido (Jerônimo e o armênio são outros grupos).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

PASTA = 'Eusebius Caesariensis_PG 19-24'
OBRAS = [('Demonstratio evangelica.pdf', 'Demonstratio evangelica'), ('Praeparatio evangelica__.pdf', 'Praeparatio evangelica'), ('Generalis elementaria introductio.pdf', 'Generalis elementaria introductio (Eclogae propheticae)'), ('De theophania.pdf', 'De theophania'), ('Fragmenta in Danielem.pdf', 'Fragmenta in Danielem'), ('Commentarius in Isaiam.pdf', 'Commentarius in Isaiam'), ('Quaestiones evangelicae ad Stephanum.pdf', 'Quaestiones evangelicae ad Stephanum (genealogia de Cristo)'), ('Quaestiones evangelicae ad Marinum.pdf', 'Quaestiones evangelicae ad Marinum'), ('Commentaria in Psalmos.pdf', 'Commentaria in Psalmos'), ('Historia ecclesiastica.pdf', 'Historia ecclesiastica (Esdras e o cânon, HE IV 26 e VI 25)')]
AUT = {'Eusébio': 'Eusébio de Cesareia (c. 265–339)'}
VOL = {'Eusébio': '19–24'}
falhas = []
fontes = G.baixar_lista(PASTA, OBRAS, 'Eusébio', 'euseb', falhas)
print(len(fontes), 'obras;', falhas)
GR = 'gregos-eusebio'
arquivos, tem, A_HITS = G.varrer(fontes, GR, 'obras', AUT, VOL)
nA = G.pistas_esdras_a(GR, A_HITS, cap_alvo=2)
for cap in C.CAPS:
    if 'Eusébio' not in tem.get(cap, set()):
        C.ausente(cap, GR, 'Eusébio, obras varridas por palavra-chave e citação da LXX (' + ', '.join(t for _, _, t, _ in fontes) + '): sem trecho que trate deste capítulo.')
for f in falhas:
    C.pista(1, GR, 'Eusébio' + ', obra não varrida (' + f + '); tentar de novo ou ler direto na PG.')
C.pista(1, GR, 'Eusébio, Chronicon (grego perdido; sobrevive em Jerônimo, em armênio e em Sincelo/Jorge Sincelo): datação de Ciro, Dario e Artaxerxes e a volta do exílio; ver os grupos latino (Jerônimo, Chronicon) e oriental; não varrido aqui.')
C.pista(7, GR, 'Eusébio, Demonstratio evangelica VIII (Dn 9,24-27, as setenta semanas contadas desde Ciro ou desde Artaxerxes, e a ordem de Esd 7): ver o trecho achado, se houver; o ponto de partida das semanas (Ciro, Dario ou Artaxerxes) é o que importa (indicação de memória, a conferir).')
C.gravar_extras(GR)
C.finalizar()
G.registrar('esd-gregos-eusebio', 'Eusébio de Cesareia por palavra-chave e LXX (Demonstratio, Praeparatio, Eclogae, Theophania, Fragmenta in Danielem, In Isaiam, Quaestiones evangelicae, In Ps., HE)', sorted(tem), arquivos, ('não baixado: ' + '; '.join(falhas) + '; ' if falhas else '') + f'Esdras A só como pista ({nA} obras); janelas aproximadas')
