"""Santo Agostinho, passagens longas sobre Rute: Quaestiones in Heptateuchum V, q. 35 (Dt 23,3: «como entrou Ruth, a moabita?») e q. 46 (Dt 25,5: o levirato, Booz e Ruth), e De bono viduitatis (cc. IV, VI, VII: Ruth «bis nupta»).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-agostinho.py

Textos do Corpus Corporum: 7312 (Quaestiones in Heptateuchum, PL 34, https://mlat.uzh.ch/browser?text=7312) e 7393 (De bono viduitatis, PL 40; https://mlat.uzh.ch/browser?text=7393).
Corte por questão / por parágrafo (§). Q. 35 → Rt 1 (Ruth moabita, Rt 1,22) e Rt 4 (a genealogia, Booz); q. 46 → Rt 4; De bono viduitatis (Ruth casada duas vezes) → Rt 1 e Rt 4 (os §§ citam Rute só de passagem como exemplo).
O grupo `modernos` (rt-mod-agostinho.py) tem só os Sermones de Scripturis; os arquivos daqui têm nomes distintos.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

GRUPO = 'lat-agostinho'
AUT = 'Santo Agostinho de Hipona (354–430)'
L = C.cc_linhas(7312)


def lin(L, rx, de=0):
    return next(i for i in range(de, len(L)) if re.search(rx, L[i]))


def grava(caps, arq, tit, obra, pas, corpo, ed, fonte, cobre, nota):
    for cap in caps:
        campos = {'Autor': AUT, 'Obra': obra, 'Passagem': pas.replace('Rt N', f'Rt {cap}'), 'Edição': ed, 'Fonte': fonte, 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}
        C.gravar(cap, arq, tit, campos, corpo, nota)


x = lin(L, r'^\s+XXXV\.\s*$', 11600)
y = lin(L, r'^\s+XXXVI\.\s*$', x)
c = C.cortar(L, x, y)
grava((1, 4), 'agostinho-q-heptateuchum-v-35-ruth', 'Santo Agostinho, Quaestiones in Heptateuchum V, q. 35 (Dt 23,3 e Ruth)', 'Quaestiones in Heptateuchum, livro V (Deuteronômio), q. 35',
      'Rt N (Ruth moabita; a genealogia Salmon–Booz–Ruth–Obed; Dt 23,3 «não entrará o moabita… até a décima geração»)', c, C.edicao_pl(34, c), 'https://mlat.uzh.ch/browser?text=7312 (Corpus Corporum, PL 34)',
      'a questão 35 inteira (a Ruth moabita e a lei de Dt 23,3)',
      'Agostinho: como entrou Ruth, se o moabita não entra na assembleia até a décima geração? Contagem das gerações até Salmon/Booz e a hipótese de Dt 23,3 valer só para os homens. A questão serve a Rt 1 (Ruth moabita) e Rt 4 (Booz).')

x = lin(L, r'^\s+XLVI\.\s*$', 11800)
y = lin(L, r'QUAESTIO DE DUOBUS PATRIBUS JOSEPH', x)
c = C.cortar(L, x, y)
grava((4,), 'agostinho-q-heptateuchum-v-46-ruth', 'Santo Agostinho, Quaestiones in Heptateuchum V, q. 46 (Dt 25,5 e Booz)', 'Quaestiones in Heptateuchum, livro V (Deuteronômio), q. 46',
      'Rt N (Dt 25,5-10: a lei do levirato; Booz ducendo Ruth, «Ruth IV, 13-17»)', c, C.edicao_pl(34, c), 'https://mlat.uzh.ch/browser?text=7312 (Corpus Corporum, PL 34)',
      'a questão 46 inteira; Rute só no fim («sicut fecit Booz ducendo Ruth»)',
      'Questão do levirato (Dt 25,5); Rute só como exemplo no fim (a criança nascida de Booz e Ruth conta como filho do defunto). A parte principal é sobre Mateus e Lucas (os dois pais de José).')

L2 = C.cc_linhas(7393)
SEC = re.compile(r'^\s+\d+\.\s*$')


def secao(L, i):
    a = i
    while a > 0 and not SEC.match(L[a]):
        a -= 1
    b = i + 1
    while b < len(L) and not SEC.match(L[b]) and not re.match(r'^\s+CAPUT', L[b]):
        b += 1
    return a, b


partes = []
for rx in (r'beatam esse Ruth, sed Annam', r'quam Ruth bis nupta', r'Nec quia dixi Ruth beatam', r'proinde sancta Ruth|Proinde sancta Ruth'):
    i = lin(L2, rx)
    a, b = secao(L2, i)
    partes.append((a, b))
vistos, cortes = set(), []
for a, b in partes:
    if (a, b) not in vistos:
        vistos.add((a, b))
        cortes.append(C.cortar(L2, a, b))
c = '\n\n[…]\n\n'.join(cortes)
grava((1, 4), 'agostinho-de-bono-viduitatis-ruth', 'Santo Agostinho, De bono viduitatis (Ruth casada duas vezes)', 'De bono viduitatis (carta a Juliana), cc. IV, VI e VII',
      'Rt N (Ruth, viúva de Maalon, casada de novo com Booz: «beatam esse Ruth, sed Annam beatiorem»)', c, C.edicao_pl(40, c), 'https://mlat.uzh.ch/browser?text=7393 (Corpus Corporum, PL 40)',
      'os quatro parágrafos (§§ 5, 8, 10 e o do cap. VII) em que Agostinho compara Ruth e Ana; cada § inteiro, unidos por […]',
      'Tratado sobre a viuvez: Ruth, que casou duas vezes e foi abençoada, é medida contra Ana, a viúva que não casou de novo. Rute só como exemplo, não comentário ao livro. Vale para Rt 1 (a viuvez) e Rt 4 (o novo casamento).')
for cap in (2, 3):
    C.ausente(cap, GRUPO, f'Agostinho, Quaestiones in Heptateuchum V e De bono viduitatis: nada específico sobre Rt {cap}. (Q. 44, Dt 24,19, o feixe esquecido, não cita Rute.)')
C.pista(2, GRUPO, 'Agostinho, Quaestiones in Heptateuchum V, q. 44 (Dt 24,19, o feixe esquecido no campo): a lei do respigo, base de Rt 2; não cita Rute (Corpus 7312, ~linha 11886)')
C.gravar_extras(GRUPO)
C.finalizar()
print('ok')
