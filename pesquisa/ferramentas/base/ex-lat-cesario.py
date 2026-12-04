"""São Cesário de Arles (pseudo-Agostinho), sermões sobre o Êxodo na PL 39 (Appendix, «Sermones suppositii de Scripturis» XVI–XXVII), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-cesario.py

Texto 7338 do Corpus Corporum (o mesmo de js-lat-cesario.py; cópia em cache/exodo/cc_7338.txt). Doze sermões seguidos da Appendix (XVI a XXVII)
tratam do Êxodo; o XXVIII em diante é Números. Por serem doze, a correspondência provável com Cesário (Morin, CCSL 103) é 95–106 na ordem
(App. XVI = Cesário 95 … XXVII = 106), NÃO conferida no CCSL (edição com direito). Mapa (sermão → Êx NV):
XVI (Êx 1,6: morto José, Israel cresceu) → 1; XVII (Páscoa, o Faraó oprime com barro e tijolos) → 1 (e 5: aproximado); XVIII (Moisés, a filha do Faraó) → 2;
XIX (a sarça e a chama) → 3; XX (as dez pragas) → 7–12; XXI (as dez pragas e os dez preceitos) → 7–12 e 20; XXII (o endurecimento do coração do Faraó)
→ 9 (e 4, 7, 10: aproximado); XXIII (a crueldade do Faraó e o naufrágio; Êx 2,5; 7,3) → 14; XXIV (o caminho de três dias; Êx 14,15-16, mar Vermelho) → 8 e 14;
XXV (águas amargas e maná: Êx 15–16) → 15 e 16; XXVI (Rafidim, a rocha ferida, Amalec) → 17; XXVII (Êx 32,10: «deixa-me, e farei de ti uma grande nação») → 32.
Os sermões alegóricos citam o capítulo todo; onde um sermão cobre mais de um capítulo, o arquivo traz o sermão inteiro (aproximado).
"""
import os, re, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

IDNO = 7338
URL = 'https://mlat.uzh.ch/browser/cps_2.AuInAuH.SeSuDeS'
src = os.path.join(C.RAIZ, 'cache', 'josue', 'cc_7338.txt')
if not os.path.exists(C.caminho('cc_7338.txt')) and os.path.exists(src):
    os.makedirs(C.CACHE, exist_ok=True)
    shutil.copy(src, C.caminho('cc_7338.txt'))
L = C.cc_linhas(IDNO)
HEAD = {}
for i, l in enumerate(L):
    m = re.match(r'^\s*SERMO ([IVXL]+)\.', l)
    if m:
        HEAD[C.romano(m.group(1))] = i
FIM = HEAD[28]
SERMOES = {  # n.º PL: (caps, título curto, exato?)
    16: ([1], 'Mortuus est Joseph, e os filhos de Israel cresceram (Êx 1,6)', True),
    17: ([1], 'a luta dos egípcios e dos israelitas; o Faraó oprime com barro e tijolos', False),
    18: ([2], 'Moisés (I): Cristo figurado em Moisés; a Igreja na filha do Faraó', True),
    19: ([3], 'Moisés (II): a chama é o Espírito Santo, a sarça os judeus', True),
    20: ([7, 8, 9, 10, 11, 12], 'as dez pragas do Egito (Êx 7–12)', False),
    21: ([7, 8, 9, 10, 11, 12, 20], 'as dez pragas e os dez preceitos (Êx 7–12 e 20)', False),
    22: ([9], 'o endurecimento do coração do Faraó (Êx 9,12; cf. 4,21; 7,3)', False),
    23: ([14], 'a crueldade do Faraó e a submersão no mar (Êx 14; cf. 2,5; 7,3)', False),
    24: ([8, 14], 'o caminho de três dias; a travessia do mar Vermelho, figura do batismo (Êx 8,27; 14)', False),
    25: ([15, 16], 'a água amarga e o maná (Êx 15–16)', True),
    26: ([17], 'Rafidim, a rocha ferida e Amalec (Êx 17)', True),
    27: ([32], '«Deixa-me, e farei de ti uma grande nação» (Êx 32,10)', False),
}
CESARIO = {n: 79 + n for n in SERMOES}  # App. XVI = Cesário 95 ... XXVII = 106 (provável)
caps = {}
for n, (cs, tit, exato) in SERMOES.items():
    for c in cs:
        caps.setdefault(c, []).append(n)
tab = []
for c in sorted(caps):
    ns = caps[c]
    txts, rots = [], []
    for n in ns:
        a = HEAD[n]
        b = HEAD[n + 1] if n + 1 in HEAD else FIM
        _, tit, _ = SERMOES[n]
        rot = f'Sermo {n} da Appendix (Cesário {CESARIO[n]}?): {tit}'
        txts.append(f'**[pseudo-Agostinho / Cesário de Arles (PL 39, Appendix), {rot}]**\n\n' + C.cortar(L, a, b))
        rots.append(f'Serm. {n}')
    corpo = '\n\n'.join(txts)
    aprox = any(not SERMOES[n][2] or len(SERMOES[n][0]) > 1 for n in ns)
    campos = {
        'Autor': 'pseudo-Agostinho (PL 39, Appendix, «suppositii»); provável São Cesário de Arles (c. 470–542), atribuição a conferir em Morin',
        'Obra': 'Sermones (Appendix Sermonum, PL 39): sobre o Êxodo (Cesário 95–106?)',
        'Passagem': f'Êx {c}; ' + '; '.join(rots),
        'Edição': C.edicao_pl(39, corpo) + ' (Migne, Patrologia Latina 39, Appendix; texto do Corpus Corporum)',
        'Fonte': URL,
        'Cobre': ('Êx %d' % c) + (' (aproximado: o sermão inteiro, que trata também de outros capítulos)' if aprox else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Texto do Corpus Corporum (idno 7338); [col. NNNN] são as colunas da PL 39 e as notas de Migne [N] ficam no texto. '
            'A Appendix de Migne atribuía estes sermões a Agostinho; a atribuição a Cesário (Morin, CCSL 103, 95–106) é provável e não foi conferida. '
            'Corte por sermão (alegórico, sem lema por versículo).')
    C.gravar(c, 'cesario-sermones-in-exodum', 'Sermões sobre o Êxodo (PL 39, Appendix, XVI–XXVII; provável Cesário de Arles 95–106)', campos, corpo, nota)
    tab.append((c, ns))
    print(f'Êx {c:2d}: sermões {ns}  {len(corpo)//1024} KB')
for c in C.CAPS:
    if c not in caps:
        C.ausente(c, 'latinos-cesario', f'Sermões PL 39 App. XVI–XXVII (provável Cesário 95–106): nada sobre Êx {c}')
C.pista(1, 'latinos-cesario', 'Cesário de Arles, Sermões 95–106 (CCSL 103, Morin 1953): edição crítica com direito, não baixada; conferir se os sermões XVI–XXVII da Appendix coincidem com 95–106.')
C.gravar_extras('latinos-cesario')
C.finalizar()
print(len(tab), 'arquivos')
