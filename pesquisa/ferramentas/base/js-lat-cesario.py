"""São Cesário de Arles (e «pseudo-Agostinho»), sermões sobre Josué na PL 39 (Appendix Sermonum, «Sermones suppositii de Scripturis»), por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-cesario.py

Baixa o texto 7338 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AuInAuH.SeSuDeS; PL 39, «Sermones suppositii de Scripturis», 120 mil palavras,
114 sermões numerados I–CXIV na Appendix de Migne, Abraão a Hebreus) e grava josue/<ccc>/base/cesario-sermo-in-iosue.md.
A Appendix de Migne (PL 39) atribui os sermões a Agostinho como «suppositii»; Dom Morin (CCSL 103–104, 1953) devolveu a Cesário de Arles
muitos desses sermões; a correspondência exata destes dois (Cesário 113 e 114?) NÃO foi conferida no CCSL (edição com direito, não baixada): conferir
antes de atribuir. Não há na PL sermão sobre Js 7–24 nesta série.
Só há DOIS sermões sobre Josué (PL 39, 1811–1815), e mais citações de passagem em outros sermões da mesma série (ver _pistas).
Mapa: S34 (a «justiça» de dar a terra aos filhos de Israel, expulsos os cananeus; Jesus assume o principado depois da morte de Moisés, Js 1) → Js 1;
S35 §1 («parati ad transeundum Iordanem», Js 1,11 e 3) → Js 1 e Js 3; §2 (os dois espiões em Jericó, Js 2) → Js 2; §3 (as doze pedras no Jordão e
as outras doze no acampamento, Js 4) → Js 4; §4 (o povo velho e o novo; a travessia do Jordão e o batismo, Js 3) → Js 3; §§5–6 (Jericó, a trombeta
sacerdotal, a queda dos muros, Js 6) → Js 6.
Atenção: o sermão que Morin dá a Cesário também depende de Orígenes (Hom. in Iesu Nave); está aqui como texto de um pregador latino do séc. VI,
não como Agostinho (a atribuir a Cesário só depois de conferir Morin; até lá, «pseudo-Agostinho, PL 39, App. Sermo 34–35»).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

IDNO = 7338
URL = 'https://mlat.uzh.ch/browser/cps_2.AuInAuH.SeSuDeS'
L = C.cc_linhas(IDNO)
i34 = next(i for i, l in enumerate(L) if re.match(r'^\s*SERMO XXXIV\.', l))
i35 = next(i for i, l in enumerate(L) if re.match(r'^\s*SERMO XXXV\.', l))
i36 = next(i for i, l in enumerate(L) if re.match(r'^\s*SERMO XXXVI\.', l))


def par(n, a=i35, b=i36):
    return next(i for i in range(a, b) if re.match(r'^\s+%d\.\s*$' % n, L[i]))


p1, p2, p3, p4, p5 = (par(n) for n in (1, 2, 3, 4, 5))
assert i34 < i35 < p1 < p2 < p3 < p4 < p5 < i36

PARTES = {
    'S34': (i34, i35, 'Sermo XXXIV da Appendix (Cesário 113?): a justiça de Deus em dar a terra aos filhos de Israel', 'PL 39, App. Serm. 34'),
    'S35a': (i35, p2, 'Sermo XXXV, §1 (Cesário 114?): «preparai-vos para atravessar o Jordão»', 'PL 39, App. Serm. 35'),
    'S35b': (p2, p3, 'Sermo XXXV, §2: os dois espiões em Jericó', 'PL 39, App. Serm. 35'),
    'S35c': (p3, p4, 'Sermo XXXV, §3: as doze pedras no Jordão e no acampamento', 'PL 39, App. Serm. 35'),
    'S35d': (p4, p5, 'Sermo XXXV, §4: o povo velho e o novo; a travessia do Jordão', 'PL 39, App. Serm. 35'),
    'S35e': (p5, i36, 'Sermo XXXV, §§5–6: Jericó, a trombeta e a queda dos muros', 'PL 39, App. Serm. 35'),
}
MAPA = {1: ['S34', 'S35a'], 2: ['S35b'], 3: ['S35a', 'S35d'], 4: ['S35c'], 6: ['S35e']}

n_arq = 0
for cap, chaves in MAPA.items():
    txts, rots = [], []
    for k in chaves:
        a, b, rot, _ = PARTES[k]
        txts.append(f'**[Cesário de Arles (PL 39, Appendix), {rot}]**\n\n' + C.cortar(L, a, b))
        rots.append(rot.split(':')[0])
    corpo = '\n\n'.join(txts)
    campos = {
        'Autor': 'pseudo-Agostinho (PL 39, Appendix, «suppositii»); provável São Cesário de Arles (c. 470–542), atribuição a conferir em Morin',
        'Obra': 'Sermones (Appendix Sermonum, PL 39, nos 34 e 35; Morin 113 e 114?): sobre Josué',
        'Passagem': f'Js {cap}; ' + '; '.join(rots),
        'Edição': C.edicao_pl(39, corpo) + ' (Migne, Patrologia Latina 39, Appendix; texto revisto do Corpus Corporum)',
        'Fonte': URL,
        'Cobre': 'o(s) trecho(s) do sermão que trata(m) deste capítulo (alegórico: Jesus = Cristo, o Jordão = o batismo, Jericó = o mundo)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Texto do Corpus Corporum (idno 7338); as marcas [col. NNNN] são as colunas da PL 39 e as notas de Migne ([N]) ficam no texto. '
            'A Appendix de Migne atribuía estes sermões a Agostinho; atribuição a Cesário (Morin, CCSL 103, 113 e 114?) a conferir. '
            'O texto de Morin tem direito moderno; este é o de Migne, sem direito.')
    C.gravar(cap, 'cesario-sermo-in-iosue', 'Sermões sobre Josué (PL 39, Appendix, 34–35; provável Cesário de Arles)', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {",".join(chaves)}  {len(corpo)//1024} KB  {campos["Edição"]}')
for cap in (5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24):
    C.ausente(cap, 'cesario', f'Sermões PL 39 App. 34–35 (provável Cesário): nada sobre Js {cap}')
for cap, t in ((6, 'Cesário 114 §§5–6 (Jericó) é o único trecho; ver o arquivo base'),):
    pass
C.gravar_extras('cesario')
print(n_arq, 'arquivos')
C.finalizar()
