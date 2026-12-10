"""Pedro Comestor, Historia scholastica, Historia libri Ruth (cap. XXIII; PL 198, 1293–1295), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HiSc; já baixado para Juízes). «HISTORIA LIBRI RUTH» tem um só capítulo (CAP. XXIII, ~140 linhas):
recontagem da história com glosas de Josefo, Jerônimo etc. As notas de Migne «(Ruth. I)…(Ruth. IV)» (nºs 520–523, postas no texto como [520]…) marcam a passagem de um capítulo de Rute ao seguinte;
o corte é pela linha onde está a chamada [n] (aproximado ±2 linhas). O começo (Heli juiz e sacerdote) entra em Rt 1.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HiSc'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
a = next(i for i, l in enumerate(L) if 'HISTORIA LIBRI RUTH' in l)
b = next(i for i, l in enumerate(L) if i > a and re.match(r'^\s+HISTORIA LIBRI I REGUM', l))
ch = {}
for n, cap in ((521, 2), (522, 3), (523, 4)):
    ch[cap] = next(i for i in range(a, b) if re.search(rf'\[{n}\]', L[i]))
lim = {1: (a, ch[2] + 1), 2: (ch[2], ch[3] + 1), 3: (ch[3], ch[4] + 1), 4: (ch[4], b)}
for cap, (x, y) in lim.items():
    corpo = C.cortar(L, x, y)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, Historia libri Ruth (cap. XXIII)',
        'Passagem': f'Rt {cap}',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'a parte da recontagem que trata deste capítulo (aproximado ±2 linhas nas fronteiras; Rt 1 inclui a abertura sobre Heli)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Recontagem escolar, sem exegese alegórica, com glosas de Josefo (a polenta = «alphita», o rito do calçado). O capítulo XXIII é um só; as chamadas [520]–[523] de Migne '
            '(«Ruth. I» a «Ruth. IV») marcam os capítulos. Texto da PL revisto no Corpus Corporum, com colunas e notas de Migne.')
    C.gravar(cap, 'comestor-historia-scholastica-in-ruth', 'Pedro Comestor, Historia scholastica, Historia libri Ruth', campos, corpo, nota)
    print(f'Rt {cap}: linhas {x}-{y}')
C.pista(4, GRUPO, 'Comestor, Historia scholastica (CC 11575), linhas ~10639–10642 do texto: «propter Ruth Mohabitidem… Booz… genuit Obeth» (comentário a Dt 23,3 e à genealogia): não cortado')
C.gravar_extras(GRUPO)
C.finalizar()
