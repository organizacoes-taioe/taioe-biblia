"""Dois comentadores medievais que tratam de Rute em obras sobre outros livros: Haymo de Halberstadt, Commentaria in Isaiam cap. XVI (Is 16,1: «Emitte agnum… de petra deserti» = Ruth) e Godofredo de Admont, Homiliae festivales, Hom. LXXV (Ruth como figura de Maria).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-outros.py

Textos do Corpus Corporum: 9072 (Haymo, PL 116, 798–799; https://mlat.uzh.ch/browser?text=9072) e 11043 (Godofredo, PL 174, 1026; https://mlat.uzh.ch/browser?text=11043).
Corte por JANELA de linhas: Haymo, do começo da explicação de Is 16,1 («Unde est ergo missus iste agnus?») até «ibique plenissime inveniet» e a continuação sobre Judeus e gentios;
Godofredo, do «Sed et in Ruth aliquid invenire» ao fim da comparação Ruth/Maria (~30 linhas). Servem a Rt 1 (a moabita que segue Noemi) e Rt 4 (Booz, Obed, Jesse). Aproximado.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

GRUPO = 'lat-outros'


def lin(L, txt, de=0):
    return next(i for i in range(de, len(L)) if txt in L[i])


def grava(caps, arq, tit, aut, obra, pas, corpo, vol, fonte, cobre, nota):
    for cap in caps:
        campos = {'Autor': aut, 'Obra': obra, 'Passagem': pas.replace('Rt N', f'Rt {cap}'), 'Edição': C.edicao_pl(vol, corpo), 'Fonte': fonte, 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}
        C.gravar(cap, arq, tit, campos, corpo, nota)


L = C.cc_linhas(9072)
a = lin(L, 'tamen de tua progenie nascetur')
a = max(0, a - 3)
b = lin(L, 'originem', lin(L, 'ibique plenissime inveniet')) + 8
corpo = C.cortar(L, a, b)
grava((1, 4), 'haymo-isaias-xvi-ruth', 'Haymo de Halberstadt, Commentaria in Isaiam, cap. XVI (Ruth, «petra deserti»)', 'Haymo de Halberstadt (†853; atribuição tradicional)', 'Commentaria in Isaiam, cap. XVI (Is 16,1)',
      'Rt N (Ruth «petra deserti»; Booz, Obed, Jesse; Is 16,1)', corpo, 116, 'https://mlat.uzh.ch/browser?text=9072 (Corpus Corporum, PL 116)',
      'só a janela sobre Is 16,1 e Ruth (aproximado, ~30 linhas)', 'Não é comentário a Rute: Is 16,1 lido como a promessa cumprida em Ruth (a moabita), de quem vem Obed, Jessé, Davi e Maria. Uma leitura tradicional, a mesma de Jerônimo (Ep. 53, 54) e Ruperto. A atribuição a Haymo é discutida (pode ser de Remígio de Auxerre).')

L = C.cc_linhas(11043)
a = lin(L, 'Sed et in Ruth aliquid invenire')
b = a + 36
corpo = C.cortar(L, a, b)
grava((1, 4), 'godofredo-de-admont-hom-lxxv-ruth', 'Godofredo de Admont, Homiliae festivales, Hom. LXXV (Ruth figura de Maria)', 'Godofredo de Admont (c. 1100–1165)', 'Homiliae festivales, Hom. LXXV, In Nativitatem B. Mariae Virginis secunda',
      'Rt N (Ruth a moabita, o casamento com Booz, Obed; Ruth «festinans» como figura de Maria)', corpo, 174, 'https://mlat.uzh.ch/browser?text=11043 (Corpus Corporum, PL 174)',
      'só a janela sobre Ruth e Maria (aproximado, ~36 linhas)', 'Homilia mariana: Ruth, «festinans», figura da Virgem (a estrangeira de gente maldita que deixa pátria e pais; o casamento com Booz; Obed, pai do pai de Davi). A mesma homilia compara Maria a Tamar, Raab e Betsabé.')
C.pista(1, GRUPO, 'Gerhoh de Reichersberg, Liber de aedificio Dei (CC 11485, PL 194) cap. LI: o caso de Noemi, Ruth e Booz como exemplo contra os monges; Tomás Cisterciense, Commentaria in Cantica canticorum (CC 11703): Ruth e Booz usados no prólogo e em lib. III, VI e IX; Alexandre Nequam, Tractatus super (CC 14283): 1 menção a Booz')
C.pista(4, GRUPO, 'Genealogia de Mt 1 (Rute com Tamar, Raab, Betsabé): Bruno de Asti (Segni), Commentaria in Lucam (CC 10809, 4 menções de Booz) e Sententiae (CC 10815); Anselmo de Laon, Ennarrationes in Matthaeum (CC 10726, 8 menções); Pascásio Radberto, Expositio in Matthaeum (CC 9114, 6); Ruperto, Commentarius in Matthaeum (CC 10879, 7); Tomás de Aquino, Catena aurea (CC 11976; modernos); Alcuíno, Interpretationes nominum Hebraicorum (CC 8681): etimologias de Booz, Noemi, Ruth')
C.pista(1, GRUPO, 'Angelomo de Luxeuil, Enarrationes in libros Regum (CC 9034, PL 115) cap. XXI e Pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum et Paralipomenon (CC 7140): 1 passagem sobre «Noemi et Ruth tempore ubertatis reversae sunt in Bethlehem» (copiada de Rábano, Paralipomena); Hugo de S. Vítor, Adnotationes in libros Regum (CC 11055): 1 linha; Haymo, Historiae sacrae epitome (CC 9085): 1 linha. Sem comentário a Rute em nenhum')
C.pista(2, GRUPO, 'Haymo, Commentaria in Isaiam cap. LX (CC 9072, ~linha 17792): «Dominus vobiscum» de Booz aos ceifeiros (Rt 2,4) como exemplo; Pedro Damião, Collectanea in VT (CC 10066, PL 145) cap. V «In libro contra Judaeos» (Is 16,1 e Ruth): não cortado')
C.gravar_extras(GRUPO)
C.finalizar()
print('ok')
