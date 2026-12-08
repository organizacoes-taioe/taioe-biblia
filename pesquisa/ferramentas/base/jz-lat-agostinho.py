"""Santo Agostinho, Quaestiones in Heptateuchum VII (Quaestiones in Judices, 56 questões) e Locutiones in Heptateuchum VII (PL 34), por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-agostinho.py

Baixa UMA vez os textos 7312 (Quaestiones) e 7311 (Locutiones) do Corpus Corporum (os mesmos de Josué, Levítico etc.;
https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe e https://mlat.uzh.ch/browser/cps_2.AugHip.LoInHe) e grava, em juizes/<ccc>/base/,
agostinho-quaestiones-in-heptateuchum-7.md e agostinho-locutiones-in-heptateuchum-7.md.
Como corta: o livro VII começa em «LIBER SEPTIMUS. Quaestiones in Judices» e vai até o fim do texto; cada questão traz o número em romano numa linha e a
referência da Vulgata na seguinte («[Ib. I, 27.]»; a 1.ª é «QUAEST. I. [JUD. cap. I.]»). O capítulo da Vulgata é o da Nova Vulgata em Juízes. Uma referência
com dois capítulos («[Ib. II, 10 23, et III, 1, 4.]») entra nos dois. Nas Locutiones, uma entrada «[Ib. 21.]» sem capítulo continua no último capítulo citado.
Armadilha: a q. XLIX (Jz 11, Jefté e a filha) é longuíssima (~600 linhas, contra o sacrifício humano; Agostinho a retoma em Cidade de Deus I, 21 e Contra Faustum).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URLQ = 'https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe'
URLL = 'https://mlat.uzh.ch/browser/cps_2.AugHip.LoInHe'
GRUPO = 'agostinho'
NUM = re.compile(r'^\s+([IVXLC]+)\.\s*$')


def quest():
    L = C.cc_linhas(7312)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SEPTIMUS\. Quaestiones in Judices', l))
    a1 = len(L)
    ini = []
    for i in range(a0, a1):
        m1 = re.match(r'^QUAEST\. I\.\s*\[JUD\. cap\. ([IVXLC]+)', L[i])
        m2 = re.match(r'^\s+\[Ib\. ([IVXLC]+)[,.]\s*([^\]]*)\]', L[i])
        if m1:
            ini.append((i, 1, [C.romano(m1.group(1))], 'I, ' + 'cap. ' + m1.group(1)))
        elif m2:
            c = i
            k = None
            if i > 0 and NUM.match(L[i - 1]):
                c, k = i - 1, C.romano(NUM.match(L[i - 1]).group(1))
            caps = [C.romano(m2.group(1))] + [C.romano(x) for x in re.findall(r'et ([IVXLC]+)[,.]', m2.group(2))]
            ini.append((c, k, caps, m2.group(1) + ', ' + m2.group(2).strip()))
    assert len(ini) == 56, len(ini)
    # o fim do texto traz as notas de Migne do volume: a última questão termina na linha do separador «____»
    fim_txt = next((i for i in range(ini[-1][0], a1) if re.match(r'^_{20,}\s*$', L[i])), a1)
    por = {c: [] for c in C.CAPS}
    fins = [x[0] for x in ini[1:]] + [fim_txt]
    for (c, k, caps, ref), fim in zip(ini, fins):
        t = C.cortar(L, c, fim)
        for cv in caps:
            if cv in por:
                por[cv].append((k, ref, t))
    return por


REF = re.compile(r'\[(?:JUD\. cap\. |Ib\. )?(?:([IVXLC]+)[,.]\s*(?:V\\\s*)?)?(\d+)')


def locut():
    L = C.cc_linhas(7311)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SEPTIMUS\. Locutiones de Judicibus', l))
    a1 = len(L)
    ini, cap = [], None
    for i in range(a0, a1):
        s = L[i].strip()
        if s.startswith('[JUD. cap.') or s.startswith('[Ib. '):
            m = REF.match(s)
            if m:
                if m.group(1):
                    cap = C.romano(m.group(1))
                elif s.startswith('[JUD. cap.'):
                    cap = int(m.group(2))
                ini.append((i, cap))
    fim_txt = next((i for i in range(ini[-1][0], a1) if re.match(r'^_{20,}\s*$', L[i])), a1)
    blocos = {}
    fins = [x[0] for x in ini[1:]] + [fim_txt]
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
        corpo = '\n\n'.join(f'**[Quaestiones in Heptateuchum VII, q. {k}: Jud. {ref}]**\n\n{t}' for k, ref, t in Q[cap])
        ks = [k for k, r, t in Q[cap]]
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Quaestiones in Heptateuchum, livro VII (Quaestiones in Judices)',
            'Passagem': f'Jz {cap}; Quaest. in Hept. VII, ' + (f'q. {ks[0]}' if len(ks) == 1 else f'qq. {ks[0]}–{ks[-1]}'),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/2 (Zycha, 1895)',
            'Fonte': URLQ,
            'Cobre': 'todas as questões de Agostinho sobre este capítulo (as referências entre colchetes são da Vulgata, igual à Nova Vulgata em Juízes)',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('Questões curtas e literais (56 no livro VII), cada uma com a referência da Vulgata entre colchetes. '
                'Texto da PL revisto no Corpus Corporum, com as colunas «[col. …]» e as notas de Migne (no fim de cada coluna). '
                'Versão italiana: augustinus.it (latino/questioni_ettateuco/quest_ettateuco_7_libro.htm). '
                + ('A q. XLIX (Jefté) é longuíssima. ' if cap == 11 else ''))
        C.gravar(cap, 'agostinho-quaestiones-in-heptateuchum-7', 'Santo Agostinho, Quaestiones in Heptateuchum VII (Juízes)', campos, corpo, nota)
        nq += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Quaestiones in Heptateuchum VII: nenhuma questão sobre Jz {cap} (conferido nas 56 questões do livro VII).')
    if cap in LL:
        corpo, k = LL[cap]
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Locutiones in Heptateuchum, livro VII (Locutiones de Judicibus)',
            'Passagem': f'Jz {cap}; Locutiones in Hept. VII, {k} entrada' + ('s' if k > 1 else ''),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/1 (Zycha, 1895)',
            'Fonte': URLL,
            'Cobre': 'todas as entradas deste capítulo (só gramática e idiomatismos da Vetus Latina)',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('As «Locutiones» são notas de gramática sobre as expressões estranhas da versão latina que Agostinho tinha (a Vetus Latina); '
                'só servem para ver como ele lia o versículo. Cada entrada começa com a referência da Vulgata entre colchetes; as «[Ib. 9.]» '
                'sem capítulo continuam no último capítulo citado. Texto da PL no Corpus Corporum, com as colunas «[col. …]».')
        C.gravar(cap, 'agostinho-locutiones-in-heptateuchum-7', 'Santo Agostinho, Locutiones in Heptateuchum VII (Juízes)', campos, corpo, nota)
        nl += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Locutiones in Heptateuchum VII: nenhuma entrada sobre Jz {cap}.')
print(nq, 'arquivos Quaestiones;', nl, 'arquivos Locutiones')
for cap in C.CAPS:
    print(f'Jz {cap:2d}: Q {[k for k, r, t in Q[cap]]}  L {LL[cap][1] if cap in LL else 0}')
C.gravar_extras(GRUPO)
C.finalizar()
