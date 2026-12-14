"""Santo Isidoro de Sevilha, Quaestiones in Vetus Testamentum, «In Regum quartum» (PL 83, ~418–422), por capítulo de 2 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-isidoro.py

Texto 21433 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT; o mesmo de 1 Rs). O «IN REGUM QUARTUM» tem 8 «caput» alegóricos curtos: I = os dois quinquagenários queimados (2 Rs 1); II = Eliseu sana as águas de Jericó (2,19-22);
III = os meninos amaldiçoados (2,23-25); IV = o morto ressuscitado (o bastão de Giezi e Eliseu sobre o menino, 4); V = o ferro que sobe do rio (6,1-7); VI = os quinze anos de Ezequias (20); VII = os tesouros mostrados aos caldeus (20,12-19);
VIII = a transmigração para a Babilônia (24–25, lida em Jr 29). Corte exato pelos «CAPUT»; cada «caput» vai inteiro ao capítulo (ou capítulos) a que se refere. O trecho acaba em «IN ESDRAM».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
GRUPO = 'lat-isidoro'
L = C.cc_linhas(21433)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN REGUM QUARTUM', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN ESDRAM', l))
capi = [i for i in range(a0, a1) if re.match(r'^\s+CAPUT ', L[i])]
assert len(capi) == 8, len(capi)
fim = capi[1:] + [a1]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(capi, fim), 1)}
seg[1] = (a0, seg[1][1])
por = {1: [seg[1]], 2: [seg[2], seg[3]], 4: [seg[4]], 6: [seg[5]], 20: [seg[6], seg[7]], 24: [seg[8]], 25: [seg[8]]}
rom = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']
rot = {i: f'caput {r}' for i, r in zip(capi, rom)}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Isidoro, Quaestiones in Vetus Testamentum, In Regum quartum: nenhum trecho próprio sobre 2 Rs {cap} (só 8 caput: 1, 2, 4, 6, 20 e a transmigração, 24–25).')
        continue
    segs = por[cap]
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b in segs)
    rots = [t for a, b in segs for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Quaestiones in Vetus Testamentum, In Regum quartum (8 caput)',
        'Passagem': f'2 Rs {cap}; ' + ', '.join(rots),
        'Edição': C.edicao_pl(83, corpo),
        'Fonte': URL,
        'Cobre': 'os «CAPUT» inteiros' + ('; o caput VIII trata da transmigração para a Babilônia em geral (lê Jr 29): vale para 2 Rs 24–25' if cap in (24, 25) else '') + ('; o caput VI e o VII tratam de 2 Rs 20 (os quinze anos e os tesouros mostrados)' if cap == 20 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'isidoro-quaestiones-in-regum-quartum', 'Santo Isidoro, Quaestiones in Vetus Testamentum, In Regum quartum', campos, corpo,
             'Os poucos «caput» de Isidoro seguem episódios (Elias e o fogo, Eliseu, o morto, o ferro, Ezequias, a transmigração). Atribuição a capítulos por leitura do conteúdo. Texto da PL revisto no Corpus Corporum, com numerações de parágrafo e notas de Migne.')
    print('2 Rs', cap, segs, rots)
C.gravar_extras(GRUPO)
C.finalizar()
