"""Pistas do grupo lat para 2 Reis (obras que não deu para baixar e cortar na pré-pesquisa).

    python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-pistas.py

Só grava base/_pistas-lat-extras.md nos capítulos citados (não baixa nada).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

G = 'lat-extras'
NL = 'Nicolau de Lira, Postilla litteralis super Biblia (IV Regum): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», edições do séc. XV–XVII, OCR ruim) ou na edição de Roma (1471–72, Sweynheym e Pannartz). Também a «Postilla moralis» e as «Additiones» de Paulo de Burgos e Mateus Doring.'
for cap in C.CAPS:
    C.pista(cap, G, NL)
for cap in (1, 2):
    C.pista(cap, G, 'São Pedro Damião (1007–1072), sermões e opúsculos sobre Elias (p. ex. sermão da festa de Santo Elias, PL 144) e as passagens sobre a vida eremítica de Elias e Eliseu (carmelitas e eremitas): ainda não achado texto limpo; conferir PL 144–145 no Corpus Corporum ou na Documenta Catholica Omnia.')
    C.pista(cap, G, 'Ricardo de São Vítor, Liber exceptionum (Excerptiones) e In Apocalypsim (as «duas testemunhas» Elias e Enoque): conferir PL 177 e 196; nada baixado nesta rodada.')
C.pista(2, G, 'Beda, Homiliae (a Ascensão: o carro de fogo e Elias) e Isidoro, Etymologiae/De ortu et obitu patrum (Elias e Eliseu): conferir PL 94 e 83; não seguidos. Para o manto e o duplo espírito, ver também os Padres gregos (Orígenes, Crisóstomo) e Ambrósio, De Elia et ieiunio.')
C.pista(5, G, 'Naamã e a lepra: Agostinho, Ambrósio (De sacramentis, De mysteriis: o batismo e o Jordão) e Beda (Homiliae sobre Lc 4,27): ver os grupos mod e gregos; não seguidos aqui.')
for cap in (12, 16, 25):
    C.pista(cap, G, 'Beda, De templo Salomonis (PL 91; já em base/ de 1 Rs 5–7) e De tabernaculo (Corpus 8463): não tratam de 2 Rs, mas servem de fundo ao reparo do templo (12), ao altar de Acaz (16) e à destruição e aos utensílios levados (25). Ricardo de São Vítor e Hugo (De arca) idem, só como pista.')
for cap in (20, 22, 23):
    C.pista(cap, G, 'Pedro Comestor (Historia scholastica, IV Reg.) já em base/: para Ezequias (20), Josias e a inventio da Lei (22–23) vale conferir também a leitura de Josefo (Antiquitates X) citada pelos latinos; o texto latino de Josefo (Rufino) está fora desta pré-pesquisa.')
C.pista(19, G, 'Isaías 36–39 paralelo a 2 Rs 18–20: comentários latinos a Isaías (Jerônimo, Haimo de Auxerre, Rábano) tratam o cerco de Senaqueribe; ver o grupo mod (Jerônimo) e a pré-pesquisa de Isaías, se existir.')
C.gravar_extras(G)
