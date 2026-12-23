"""Pistas de paralelos de II Macabeus para gregos/orientais (nada copiado): onde olhar em outros livros e passagens que tratam dos mesmos fatos.

    python3 -I -X utf8 2mc-gregos-paralelos.py

Grava base/_pistas-gregos-paralelos.md em cada capítulo. 1 Macabeus (os mesmos fatos), 4 Macabeus (pista), Hb 11,35, Daniel, Tobias 12,12, 1 Cor 15,29, Jo 10,22, Ap 5,8 e 6,9.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C

GR = 'gregos-paralelos'
P = {
 1: '1,10-2,18 (as duas cartas dos judeus de Jerusalém aos do Egito): Ne 1-2 e 2 Esdras (Neemias, a água espessa e o fogo do altar, 1,18-36), 1 Mc 4,36-59 e 2 Mc 10,1-8 (a festa da Purificação e a das Tendas de Casleu): Neemias e Esdras têm base própria em pesquisa/neemias e pesquisa/esdras; 1 Macabeus em pesquisa/1macabeus.',
 2: 'Jr 3,16 e 29,10 (a arca que não virá à memória); Jeremias esconde a tenda, a arca e o altar do incenso na gruta do monte Nebo (2,4-8): Ap 11,19, Baruque Siríaco 6,7-10, Paralipômenos de Jeremias 3 e Epifânio, De prophetarum vita et obitu (Jeremias, PG 43,393): SEM base nesta pasta; Neemias e a biblioteca (2,13): Ne 12,22-26; 2 Cr 35.',
 3: 'Heliodoro no Templo (3,24-40): Zc 9,8 e 2 Mc 3,25-26 (o cavaleiro e os dois jovens), 2 Rs 6,17 (os cavalos de fogo), Josefo, Antiguidades XII 3,3-4 (Seleuco IV): SEM base nesta pasta; 2 Rs 6 tem base própria em pesquisa/2reis6-10.',
 4: 'Jasão e Menelau compram o sumo sacerdócio (4,7-50): Dn 11,20-24 e 1 Mc 1,11-15 (os mesmos fatos); Josefo, Antiguidades XII 5,1 (Menelau/Onias); Onias III (Dn 9,26; 11,22): SEM base nesta pasta.',
 5: '5,1-27 (a profanação do Templo e os prodígios no ar): Dn 11,28-31 e 1 Mc 1,20-28 (os mesmos fatos); 5,19-20 («o Senhor não escolheu o povo por causa do lugar, mas o lugar por causa do povo»; Mt 12,6; Jo 4,21; 1 Rs 8,27): SEM base nesta pasta além de 1 Reis.',
 6: '6,18-31 (Eleazar) e 6,1-11: 4 Macabeus 5-7 (Pseudo-Josefo, «Sobre o domínio da razão»; Eusébio, HE III 10,6 e Jerônimo, De vir. ill. 13 o dão como de Josefo: só pista, fora do cânon católico); Hb 11,35-38 («foram torturados», ἐτυμπανίσθησαν: Crisóstomo, In Hebraeos 27; Teodoreto; Orígenes); Dn 1,8 e 3 (os jovens e as comidas); 1 Clem 45; Agostinho, Sermões 300-302 (latim): Hebreus e Daniel SEM base nesta pasta.',
 7: '7,1-42 (os sete irmãos e a mãe) e 7,28 (criação do nada, «ἐξ οὐκ ὄντων»): 4 Macabeus 8-17 (só pista); Hb 11,35 e 11,3; Rm 4,17; Gn 1,1; Hermas, Mand. I 1; Teófilo, Ad Autolycum II 4; Irineu, Adv. haer. II 10,4; Orígenes, De principiis II 1,5; Dn 12,2-3, Is 26,19 e Ez 37 (ressurreição); Ap 6,9-11; 1 Pd 4,13: SEM base nesta pasta além do que as obras inteiras (Gregório de Nazianzo, Or. 15; Crisóstomo, De Maccabaeis e De Eleazaro) e as varreduras já deram.',
 8: '8,1-36: 1 Mc 3,38-4,25 e 7,26-50 (Nicanor, Górgias, Lísias): os mesmos fatos em outro livro, com base em pesquisa/1macabeus; Dn 11,32-35 (os que conhecem o seu Deus): SEM base nesta pasta.',
 9: '9,1-29 (a morte de Antíoco IV): 1 Mc 6,1-16 (os mesmos fatos, com a notícia da derrota em Elimaida); At 12,23 (Herodes, comido por vermes); 2 Cr 21,18-19 (o intestino de Jorão); Is 14,11; Dn 8 e 11,40-45: Atos e Daniel SEM base nesta pasta; 1 Macabeus tem base.',
 10: '10,1-8 (a purificação do Templo, a festa da Dedicação) e 10,24-38 (Timóteo): 1 Mc 4,36-59 e 5,6-8; Jo 10,22 (as Encênias; Orígenes e Crisóstomo ao Evangelho; Cirilo): Evangelho de João SEM base nesta pasta.',
 11: '11,1-38 (Lísias em Betsur; as cartas de Lísias, do rei e dos romanos): 1 Mc 4,26-35; 6,28-63; Dn 11,34 («serão socorridos com um pequeno auxílio»): SEM base nesta pasta além de 1 Macabeus.',
 12: '12,38-46 (a oração pelos mortos): Tb 12,12; 1 Cor 15,29; 2 Tm 1,16-18; Mt 12,32; Agostinho, De cura pro mortuis gerenda (latim), Confissões IX 11-13; Cirilo de Jerusalém, Cat. Mist. 5,9 (PG 33,1116); Crisóstomo, In Philippenses 3 e In I Cor 41; Const. Apost. VIII 41-42; Damasceno, Oratio de his qui in fide dormierunt; Epifânio, Panarion 75,8; Concílio de Trento (sessão 25) e Catecismo 958 e 1032 (grupos latino e moderno): Tobias tem base própria em pesquisa/tobias; os demais SEM base nesta pasta.',
 13: '13,1-26 (morte de Menelau na torre de cinza; Lísias e Eupátor; Judas em Modin): 1 Mc 6,17-63; Josefo, Antiguidades XII 9,7 (Menelau/Onias) e Guerra Judaica I 1,1: SEM base nesta pasta além de 1 Macabeus.',
 14: '14,37-46 (Razis, o «pai dos judeus»): Jz 16,30 (Sansão), 1 Sm 31,4 e 2 Sm 17,23 (Saul, Aquitofel): Agostinho, Contra Gaudentium I 31,36-37 (latim; o suicídio de Razis); Suma, II-II q. 64 a. 5 (modernos); Eusébio, HE VIII 12 (as mulheres de Antioquia); Crisóstomo, De sanctis martyribus: 1 e 2 Samuel e Juízes têm base própria.',
 15: '15,12-16 (Onias e Jeremias intercedem pelo povo; a espada de ouro) e 15,1-36 (Nicanor): 1 Mc 7,26-50 (os mesmos fatos); Est 9,17-19 e 2 Mc 15,36 (o 13 de Adar, o «dia de Mardoqueu»; Ester tem base própria em pesquisa/ester); Ap 5,8 e 6,9-10 (intercessão dos santos); Orígenes, De oratione 11 e In Ioannem XIII 57; Jerônimo, Contra Vigilantium; Catecismo 956 (modernos): SEM base nesta pasta além de Ester e 1 Macabeus.',
}
for cap, tx in P.items():
    C.pista(cap, GR, tx + ' (indicação de memória, a conferir; nada foi copiado).')
C.gravar_extras(GR)
C.finalizar()
print(len(P), 'pistas')
