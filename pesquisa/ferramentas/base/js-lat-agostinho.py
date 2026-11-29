"""Santo Agostinho, Quaestiones in Heptateuchum VI (In Iesum Nave) e Locutiones in Heptateuchum VI (PL 34), por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-agostinho.py

Baixa UMA vez os textos 7312 (Quaestiones) e 7311 (Locutiones) do Corpus Corporum
(https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe e https://mlat.uzh.ch/browser/cps_2.AugHip.LoInHe) e grava, em
josue/<ccc>/base/, agostinho-quaestiones-in-heptateuchum-6.md e agostinho-locutiones-in-heptateuchum-6.md.
Como corta: cada uma das 30 questões do livro VI começa com «[Ib. VII, 15 et 25.]» (referência da Vulgata: capítulo em
romano, versículos; a 1.ª é «[Jos. cap. 1, v. 5.]»); a Quaest. XXVI traz o número na mesma linha da referência. O capítulo da
Vulgata é o da Nova Vulgata em Josué. Nas Locutiones, uma entrada «[Ib. 21.]» sem capítulo continua no último capítulo citado
(«[Ib. 25, et IV, 9.]» fica em Js 6).
A Quaest. 2 (Js 1,11; 3,7) discute também a cronologia da missão dos espias em Js 2: fica em Js 1 e entra como pista em Js 2 e 3.
Armadilha: a Quaest. XXI (Js 21,41-43) é longuíssima (tese: a terra «toda» dada e as nações deixadas para exercitar Israel).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URLQ = 'https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe'
URLL = 'https://mlat.uzh.ch/browser/cps_2.AugHip.LoInHe'
GRUPO = 'agostinho'


def quest():
    L = C.cc_linhas(7312)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SEXTUS\. Quaestiones in Jesum Nave', l))
    a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER SEPTIMUS\.', l))
    ini = []
    for i in range(a0, a1):
        if re.match(r'^QUAEST\. I\.\s*\[Jos\. cap\. (\d+)', L[i]):
            ini.append((i, int(re.match(r'^QUAEST\. I\.\s*\[Jos\. cap\. (\d+)', L[i]).group(1)), L[i].strip()[10:60]))
        else:
            m = re.match(r'^\s+(?:[IVXLC]+\s+)?\[Ib\. ([IVXLC]+)[,.]\s*([^\]]*)\]', L[i])
            if m:
                c = i
                if i > 0 and re.match(r'^\s+[IVXLC]+\.\s*$', L[i - 1]):
                    c = i - 1
                ini.append((c, C.romano(m.group(1)), m.group(1) + ', ' + m.group(2).strip()))
    assert len(ini) == 30, len(ini)
    por = {c: [] for c in C.CAPS}
    fins = [x[0] for x in ini[1:]] + [a1]
    for k, ((c, cv, ref), fim) in enumerate(zip(ini, fins), start=1):
        if cv in por:
            por[cv].append((k, ref, C.cortar(L, c, fim)))
    return por


REF = re.compile(r'\[(?:Jos\. cap\. |Ib\. )?(?:([IVXLC]+)[,.]\s*(?:V\\\s*)?)?(\d+)')


def locut():
    L = C.cc_linhas(7311)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SEXTUS\. Locutiones de Jesu Nave', l))
    a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER SEPTIMUS\.', l))
    ini, cap = [], None
    for i in range(a0, a1):
        s = L[i].strip()
        if s.startswith('[Jos. cap.') or s.startswith('[Ib. '):
            m = REF.match(s)
            if m:
                if m.group(1):
                    cap = C.romano(m.group(1))
                ini.append((i, cap))
    blocos = {}
    fins = [x[0] for x in ini[1:]] + [a1]
    for (i, cv), fim in zip(ini, fins):
        if cv in C.CAPS:
            b = blocos.setdefault(cv, [i, fim, 0])
            b[1] = fim
            b[2] += 1
    return {n: (C.cortar(L, a, b), k) for n, (a, b, k) in blocos.items()}


Q = quest()
LL = locut()
nq = nl = 0
for cap in C.CAPS:
    if Q[cap]:
        corpo = '\n\n'.join(f'**[Quaestiones in Heptateuchum VI, q. {k}: Jos. {ref}]**\n\n{t}' for k, ref, t in Q[cap])
        ks = [k for k, r, t in Q[cap]]
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Quaestiones in Heptateuchum, livro VI (Quaestiones in Iesum Nave)',
            'Passagem': f'Js {cap}; Quaest. in Hept. VI, ' + (f'q. {ks[0]}' if len(ks) == 1 else f'qq. {ks[0]}–{ks[-1]}'),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/2 (Zycha, 1895)',
            'Fonte': URLQ,
            'Cobre': 'todas as questões de Agostinho sobre este capítulo (as referências entre colchetes são da Vulgata, igual à Nova Vulgata em Josué)',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('Questões curtas e literais (30 no livro VI), cada uma com a referência da Vulgata entre colchetes. '
                'Texto da PL revisto no Corpus Corporum, com as colunas «[col. …]» e as notas de Migne (no fim de cada coluna). '
                'Versão italiana: augustinus.it (latino/questioni_ettateuco/quest_ettateuco_6_libro.htm).')
        C.gravar(cap, 'agostinho-quaestiones-in-heptateuchum-6', 'Santo Agostinho, Quaestiones in Heptateuchum VI (Josué)', campos, corpo, nota)
        nq += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Quaestiones in Heptateuchum VI: nenhuma questão sobre Js {cap} (conferido nas 30 questões do livro VI).')
    if cap in LL:
        corpo, k = LL[cap]
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Locutiones in Heptateuchum, livro VI (Locutiones de Iesu Nave)',
            'Passagem': f'Js {cap}; Locutiones in Hept. VI, {k} entrada' + ('s' if k > 1 else ''),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/1 (Zycha, 1895)',
            'Fonte': URLL,
            'Cobre': 'todas as entradas deste capítulo (só gramática e idiomatismos da Vetus Latina)',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('As «Locutiones» são notas de gramática sobre as expressões estranhas da versão latina que Agostinho tinha (a Vetus Latina); '
                'só servem para ver como ele lia o versículo. Cada entrada começa com a referência da Vulgata entre colchetes; as «[Ib. 9.]» '
                'sem capítulo continuam no último capítulo citado. Texto da PL no Corpus Corporum, com as colunas «[col. …]».')
        C.gravar(cap, 'agostinho-locutiones-in-heptateuchum-6', 'Santo Agostinho, Locutiones in Heptateuchum VI (Josué)', campos, corpo, nota)
        nl += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Locutiones in Heptateuchum VI: nenhuma entrada sobre Js {cap}.')
C.pista(2, GRUPO, 'Agostinho, Quaest. in Hept. VI, q. 2 (PL 34, 775-776; «[Ib. I, 11; III, 7.]»): a cronologia dos três dias entre a ordem de Josué e a travessia, com os espias escondidos por Raab (Js 2,16.22); cortada em Js 1. https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe')
C.pista(3, GRUPO, 'Agostinho, Quaest. in Hept. VI, q. 2 (PL 34, 775-776; «[Ib. I, 11; III, 7.]»): os «três dias» de Js 1,11 e 3,2 e a promessa «começarei a exaltar-te» (3,7); cortada em Js 1. https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe')
C.pista(4, GRUPO, 'Agostinho, Locutiones in Hept. VI, entrada «[Ib. 25, et IV, 9.]» (Raab; as doze pedras no meio do Jordão): cortada em Js 6, onde a referência abre. https://mlat.uzh.ch/browser/cps_2.AugHip.LoInHe')
print(nq, 'arquivos Quaestiones;', nl, 'arquivos Locutiones')
for cap in C.CAPS:
    print(f'Js {cap:2d}: Q {[k for k, r, t in Q[cap]]}  L {LL[cap][1] if cap in LL else 0}')
C.gravar_extras(GRUPO)
C.finalizar()
