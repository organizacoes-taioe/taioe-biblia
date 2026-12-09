"""São Cesário de Arles (pseudo-Agostinho), Sermo XXXVI «De Gedeon» (PL 39, Appendix, «Sermones suppositii de Scripturis»), por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-cesario.py

Texto 7338 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AuInAuH.SeSuDeS; os mesmos 114 sermões da Appendix de Migne usados no Josué; cache copiado de
pesquisa/cache/josue/). Só há UM sermão sobre Juízes nessa série: o XXXVI «De Gedeon», 6 parágrafos (PL 39, 1815–1818): §§1–3 o chamado de Gedeão sob o carvalho, o altar e a petra,
o sacrifício do cabrito e do bezerro (Jz 6,11-27); §§4–5 o orvalho no velo e na eira (Jz 6,36-40); §6 recapitulação. Tudo em Jz 6. Os sermões sobre Sansão, Débora etc. NÃO existem aqui
(a busca por Gedeon, Sansão, Débora, Jefté, Jael, Abimelec, Dalila no texto inteiro só acha o sermão XXXVI). A atribuição a Cesário (Morin, CCSL 103–104) NÃO foi conferida (edição com direito).
Grava juizes/006/base/cesario-sermo-de-gedeon.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

IDNO = 7338
URL = 'https://mlat.uzh.ch/browser/cps_2.AuInAuH.SeSuDeS'
L = C.cc_linhas(IDNO)
i36 = next(i for i, l in enumerate(L) if re.match(r'^\s*SERMO XXXVI\.', l))
i37 = next(i for i, l in enumerate(L) if re.match(r'^\s*SERMO XXXVII\.', l))
corpo = C.cortar(L, i36, i37)
campos = {
    'Autor': 'pseudo-Agostinho (PL 39, Appendix, «suppositii»); provável São Cesário de Arles (c. 470–542), atribuição a conferir em Morin',
    'Obra': 'Sermones (Appendix Sermonum, PL 39, nº 36): De Gedeon',
    'Passagem': 'Jz 6; Sermo XXXVI, §§1–6',
    'Edição': C.edicao_pl(39, corpo) + ' (Migne, Patrologia Latina 39, Appendix; texto revisto do Corpus Corporum)',
    'Fonte': URL,
    'Cobre': 'o sermão inteiro (alegórico: Gedeão = Cristo, o velo = a Judeia e as nações, a petra = Cristo, o orvalho = a graça)',
    'Oriental': 'não',
    'Língua': 'la',
}
nota = ('Texto do Corpus Corporum (idno 7338); as marcas [col. NNNN] são as colunas da PL 39 e as notas de Migne ([N]) ficam no texto. '
        'A Appendix de Migne atribuía estes sermões a Agostinho; atribuição a Cesário (Morin, CCSL 103) a conferir. O texto de Morin tem direito moderno; este é o de Migne, sem direito.')
C.gravar(6, 'cesario-sermo-de-gedeon', 'Sermão sobre Gedeão (PL 39, Appendix, 36; provável Cesário de Arles)', campos, corpo, nota)
print('Jz 6:', len(corpo) // 1024, 'KB', campos['Edição'])
for cap in C.CAPS:
    if cap != 6:
        C.ausente(cap, 'cesario', f'Sermões PL 39 App. (provável Cesário): nada sobre Jz {cap}; o único sermão sobre Juízes é o XXXVI (Gedeão, Jz 6)')
C.pista(7, 'cesario', 'Sermo XXXVI (De Gedeon) da Appendix, PL 39, NÃO trata dos trezentos (Jz 7): termina no velo; ver o arquivo de Jz 6')
C.gravar_extras('cesario')
C.finalizar()
