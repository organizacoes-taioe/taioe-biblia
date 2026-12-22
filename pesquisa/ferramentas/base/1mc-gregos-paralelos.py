"""Pistas de paralelos de I Macabeus para gregos/orientais (nada copiado): onde olhar em outros livros e passagens que tratam dos mesmos fatos.

    python3 -I -X utf8 1mc-gregos-paralelos.py

Grava base/_pistas-gregos-paralelos.md em cada capítulo. Daniel 8 e 11 (Antíoco Epifânio), Daniel 9,27 e 12,11 (abominação da desolação), 2 Macabeus (os mesmos fatos: Judas, Nicanor, a purificação do templo), Mt 24,15, Jo 10,22 (Encênias).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C

GR = 'gregos-paralelos'
P = {
 1: 'Dn 8,9-14.23-26 e 11,21-35 (Antíoco Epifânio, o «chifre pequeno»; a profanação do templo) e Dn 9,27; 11,31; 12,11 (βδέλυγμα ἐρημώσεως, 1 Mc 1,54): comentários de Hipólito (PG 10), Teodoreto (PG 81), Crisóstomo, Cirilo e Jerônimo (latim) a Daniel; Mt 24,15 e Mc 13,14 (Crisóstomo, In Matthaeum 76; Orígenes): Daniel e os Evangelhos SEM base nesta pasta.',
 2: '2 Mc 5-7 (os mesmos fatos em outra obra; os sete irmãos e Eleazar são de 2 Mc, não de I Macabeus): 2 Macabeus SEM base nesta pasta; Matatias e Fineias (Nm 25,6-13; 1 Mc 2,26.54): Números tem base própria.',
 3: '2 Mc 8 (a vitória de Judas sobre Nicanor e Górgias) e Dn 11,32-35: SEM base nesta pasta.',
 4: '2 Mc 10,1-8 (a purificação do templo e a festa) e Jo 10,22 (Encênias; Orígenes e Crisóstomo a Jo 10; Cirilo): o Evangelho de João SEM base nesta pasta.',
 6: '2 Mc 9 (a morte de Antíoco IV) e 2 Mc 13 (Antíoco V, Lísias, o cerco de Betsur): SEM base nesta pasta.',
 7: '2 Mc 14-15 (Nicanor, Alcimo e Razis; a mão e a língua de Nicanor): SEM base nesta pasta.',
 8: 'Dn 7-8 (os quatro reinos) e a aliança de Judas com Roma (1 Mc 8): Orígenes e Eusébio; Dn SEM base nesta pasta.',
 9: '2 Sm 1,19-27 (lamento de Davi, ecoado em 1 Mc 9,21): 2 Samuel tem base própria em pesquisa/2samuel.',
 14: 'Zc 3-6 e 9-14, Sl 79 (78): o sumo sacerdote e príncipe, o «profeta fiel» (1 Mc 14,41; 4,46): SEM base nesta pasta.',
 16: '2 Sm 1,19 e Josefo, Antiguidades XIII (os últimos Asmoneus): Josefo SEM base nesta pasta.',
}
for cap, tx in P.items():
    C.pista(cap, GR, tx + ' (indicação de memória, a conferir; nada foi copiado).')
C.gravar_extras(GR)
C.finalizar()
print(len(P), 'pistas')
