"""Rábano Mauro, as passagens sobre Rute fora do Commentarium in Ruth: Homiliae in Evangelia e Epistolas, Hom. CLXIII (Mt 1: Rute na genealogia), e Enarratio super Deuteronomium, cc. VII (Dt 23,3) e XX (Dt 25,5-10).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-rabano-outras.py

Textos do Corpus Corporum: 8913 (Homiliae, PL 110; https://mlat.uzh.ch/browser?text=8913) e 8897 (Enarratio super Deuteronomium, PL 108; https://mlat.uzh.ch/browser?text=8897).
Corte por JANELA de linhas em torno das menções de Ruth/Booz (não é o capítulo todo): Hom. CLXIII = 3 janelas (Rute entre as quatro mulheres da genealogia; a etimologia de Booz e Ruth; «Cur Ruth Moabita in genealogia»);
Deut. VII e XX = a questão da moabita e do levirato (cópia de Agostinho, Q. in Hept. V 35 e 46). Todas servem a Rt 1 (a moabita) e Rt 4 (Booz e a genealogia).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

GRUPO = 'lat-rabano-outras'
AUT = 'Rábano Mauro (c. 780–856)'


def janelas(L, buscas, j):
    cortes = []
    for b in buscas:
        i = next(k for k, l in enumerate(L) if b in l)
        cortes.append((max(0, i - j), i + j))
    cortes.sort()
    fund = []
    for a, b in cortes:
        if fund and a <= fund[-1][1]:
            fund[-1] = (fund[-1][0], max(b, fund[-1][1]))
        else:
            fund.append((a, b))
    return fund


def grava(caps, arq, tit, obra, pas, L, fund, ed_vol, fonte, nota):
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b in fund)
    for cap in caps:
        campos = {'Autor': AUT, 'Obra': obra, 'Passagem': pas.replace('Rt N', f'Rt {cap}'), 'Edição': C.edicao_pl(ed_vol, corpo), 'Fonte': fonte,
                  'Cobre': 'só as janelas de linhas em torno das menções de Ruth/Booz (aproximado), unidas por […]', 'Oriental': 'não', 'Língua': 'la'}
        C.gravar(cap, arq, tit, campos, corpo, nota)


L = C.cc_linhas(8913)
fund = janelas(L, ['Ruth, mortuo viro', 'qui fortitudinem visus est facere quando accepit Ruth', 'Cur Ruth Moabita in genealogia'], 9)
grava((1, 4), 'rabano-homiliae-clxiii-ruth', 'Rábano Mauro, Homiliae, Hom. CLXIII (Mt 1) sobre Rute', 'Homiliae in Evangelia et Epistolas, Hom. CLXIII (início do Evangelho de Mateus)',
      'Rt N (Rute entre as mulheres da genealogia; Booz e Ruth, etimologias; «Moabitae non intrabunt…» e Rute)', L, fund, 110, 'https://mlat.uzh.ch/browser?text=8913 (Corpus Corporum, PL 110)',
      'Compilação (Ambrósio, Jerônimo, Beda) sobre Mt 1; a janela mostra só o que diz de Rute. Parecido com Ambrósio, Exp. Luc. III §30 (Rt 1) e Agostinho; ver as pistas.')

L = C.cc_linhas(8897)
fund = janelas(L, ['Quaestio est quomodo intraverit Ruth'], 22)
grava((1,), 'rabano-enarratio-deut-vii-ruth', 'Rábano Mauro, Enarratio super Deuteronomium, cap. VII (a moabita)', 'Enarratio super Deuteronomium, cap. VII (Dt 23,3-4)',
      'Rt N (Ruth moabita; Dt 23,3: «não entrará o moabita… até a décima geração»)', L, fund, 108, 'https://mlat.uzh.ch/browser?text=8897 (Corpus Corporum, PL 108)',
      'Cópia de Agostinho, Quaestiones in Heptateuchum V, q. 35 (ver agostinho-q-heptateuchum-v-35-ruth.md).')
fund = janelas(L, ['sicut Booz'], 14)
grava((4,), 'rabano-enarratio-deut-xx-ruth', 'Rábano Mauro, Enarratio super Deuteronomium, cap. XX (o levirato e Booz)', 'Enarratio super Deuteronomium, cap. XX (Dt 25,5-10)',
      'Rt N (Dt 25,5-10: o levirato; Booz ducendo Ruth)', L, fund, 108, 'https://mlat.uzh.ch/browser?text=8897 (Corpus Corporum, PL 108)',
      'Cópia de Agostinho, Quaestiones in Heptateuchum V, q. 46 (ver agostinho-q-heptateuchum-v-46-ruth.md); a janela pega o fim da questão, onde entra Rute.')
for cap in (2, 3):
    C.ausente(cap, GRUPO, f'Rábano, Homiliae (Hom. CLXIII) e Enarratio super Deuteronomium: nada sobre Rt {cap}.')
C.pista(1, GRUPO, 'Rábano, De universo (CC 8922, PL 111), lib. 4, caput «De aliis quibusdam viris sive feminis»: etimologias de Booz, Ruth, Noemi (linhas ~2788–2797) e lista dos livros (Ruth ao lado de Juízes): não cortado')
C.pista(1, GRUPO, 'Rábano, Commentaria in Paralipomena (CC 8903, PL 109) caps. II, IV, XX e Commentaria in libros Regum (CC 8905) cap. XXI: Elimelech, Noemi, Booz nas genealogias e «Noemi et Ruth tempore ubertatis reversae sunt in Bethleem»: não cortado')
C.gravar_extras(GRUPO)
C.finalizar()
print('ok')
