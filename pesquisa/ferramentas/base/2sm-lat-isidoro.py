"""Santo Isidoro de Sevilha, Quaestiones in Vetus Testamentum, «In Regum secundum» (PL 83, 409–), por capítulo de II Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-isidoro.py

Texto 21433 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT). O «IN REGUM SECUNDUM» tem só 6 «caput» alegóricos, fora da ordem da Bíblia: I = o templo que Davi não edifica (2 Sm 7); II = o pecado com Betsabeia (2 Sm 11–12);
III = Absalão (2 Sm 15–19); IV = a água da cisterna de Belém (2 Sm 23,13-17); V = o salmo 17 (= 2 Sm 22); VI = o catálogo dos valentes (2 Sm 23). Sem programação dinâmica (os caput são curtos): o II vai inteiro a 2 Sm 11 e 12; o III (fuga de Davi diante de Absalão e seu pranto pelo filho) a 2 Sm 15 e 18; o 2 Sm 23 reúne os caput IV e VI.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
GRUPO = 'lat-isidoro'
L = C.cc_linhas(21433)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN REGUM SECUNDUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN REGUM TERTIUM', l))
capi = [i for i in range(a0, a1) if re.match(r'^\s+CAPUT ', L[i])]
assert len(capi) == 6, len(capi)
fim = capi[1:] + [a1]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(capi, fim), 1)}
seg[1] = (a0, seg[1][1])
por = {11: [seg[2]], 12: [seg[2]], 15: [seg[3]], 18: [seg[3]]}
por[7] = [seg[1]]
por[22] = [seg[5]]
por[23] = [seg[4], seg[6]]
rom = ['I', 'II', 'III', 'IV', 'V', 'VI']
rot = {i: f'caput {r}' for i, r in zip(capi, rom)}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Isidoro, Quaestiones in Vetus Testamentum, In Regum secundum: nenhum trecho próprio sobre 2 Sm {cap} (só 6 caput: 7, 11–12, 15/18, 22, 23).')
        continue
    segs = por[cap] if isinstance(por[cap], list) else [por[cap]]
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b in segs)
    rots = [t for a, b in segs for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Quaestiones in Vetus Testamentum, In Regum secundum (6 caput)',
        'Passagem': f'2 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(83, corpo),
        'Fonte': URL,
        'Cobre': 'o «CAPUT» inteiro' + ('; vale para 2 Sm 11 e 12 juntos' if cap in (11, 12) else '; vale para 2 Sm 15 e 18 (fuga de Davi e pranto por Absalão)' if cap in (15, 18) else '') + ('; dois trechos (caput IV e VI), separados por […]' if cap == 23 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'isidoro-quaestiones-in-regum-secundum', 'Santo Isidoro, Quaestiones in Vetus Testamentum, In Regum secundum', campos, corpo,
             'Os poucos «caput» de Isidoro seguem episódios (templo, Betsabeia, Absalão, cisterna, salmo 17, valentes), fora da ordem bíblica. Texto da PL revisto no Corpus Corporum, com numerações internas de parágrafo e notas de Migne.')
    print('2 Sm', cap, segs, rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
