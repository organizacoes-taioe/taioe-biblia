"""Santo Isidoro de Sevilha, Quaestiones in Vetus Testamentum, «In Regum tertium» (PL 83, 413–418), por capítulo de 1 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-isidoro.py

Texto 21433 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT; o mesmo cache de 1–2 Sm). O «IN REGUM TERTIUM» tem 8 «caput» alegóricos curtos: I = Salomão, o «pacífico» (1 Rs 1; sucessão e título); II = o templo: pedras sem martelo,
nuvem, doze bois (1 Rs 6–8); III = «tria milia parabolas» e o cedro ao hissopo (1 Rs 5, = hebr. 5,12-13); IV = o julgamento das duas mulheres (3); V = a rainha do Sul (10); VI = as mulheres estrangeiras e a queda de Salomão (11); VII = a divisão das dez tribos (12);
VIII = Elias: corvos, viúva de Sarepta, a nuvem (17–18). Corte exato pelos «CAPUT»; cada «caput» vai inteiro a cada capítulo que lhe diz respeito.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
GRUPO = 'lat-isidoro'
L = C.cc_linhas(21433)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN REGUM TERTIUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN REGUM QUARTUM', l))
capi = [i for i in range(a0, a1) if re.match(r'^\s+CAPUT ', L[i])]
assert len(capi) == 8, len(capi)
fim = capi[1:] + [a1]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(capi, fim), 1)}
seg[1] = (a0, seg[1][1])
por = {1: [seg[1]], 6: [seg[2]], 7: [seg[2]], 8: [seg[2]], 5: [seg[3]], 3: [seg[4]], 10: [seg[5]], 11: [seg[6]], 12: [seg[7]], 17: [seg[8]], 18: [seg[8]]}
rom = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']
rot = {i: f'caput {r}' for i, r in zip(capi, rom)}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Isidoro, Quaestiones in Vetus Testamentum, In Regum tertium: nenhum trecho próprio sobre 1 Rs {cap} (só 8 caput: 1, 3, 5–8, 10–12, 17–18).')
        continue
    segs = por[cap]
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b in segs)
    rots = [t for a, b in segs for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Quaestiones in Vetus Testamentum, In Regum tertium (8 caput)',
        'Passagem': f'1 Rs {cap}; ' + (rots[0] if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(83, corpo),
        'Fonte': URL,
        'Cobre': 'o «CAPUT» inteiro' + ('; vale para 1 Rs 6, 7 e 8 (o templo)' if cap in (6, 7, 8) else '; vale para 1 Rs 17 e 18 (Elias)' if cap in (17, 18) else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'isidoro-quaestiones-in-regum-tertium', 'Santo Isidoro, Quaestiones in Vetus Testamentum, In Regum tertium', campos, corpo,
             'Os poucos «caput» de Isidoro seguem episódios (Salomão, templo, parábolas, julgamento, rainha de Sabá, queda, divisão, Elias). Atribuição a capítulos por leitura do conteúdo. Texto da PL revisto no Corpus Corporum, com numerações de parágrafo e notas de Migne.')
    print('1 Rs', cap, segs, rots[:1])
C.gravar_extras(GRUPO)
C.finalizar()
