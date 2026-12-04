"""Santo Agostinho, Quaestiones in Heptateuchum II (In Exodum, 177 questões) e Locutiones in Heptateuchum II (PL 34), por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-agostinho.py

Baixa UMA vez os textos 7312 (Quaestiones) e 7311 (Locutiones) do Corpus Corporum (os mesmos de Josué) e grava, em
exodo/<ccc>/base/, agostinho-quaestiones-in-heptateuchum-2.md e agostinho-locutiones-in-heptateuchum-2.md.
Como corta: cada questão do livro II vem com um numeral romano (I…CLXXVI) e uma ou mais referências «[Ib. XXVIII, 4.]» no começo;
a Quaest. CLXXVII (De tabernaculo, texto contínuo sobre Êx 25–40) tem seções «1.…23.» e referências próprias, e é cortada por referência.
Numeração: as referências são da Vulgata/Vetus Latina; converte-se para a NV: Vulg. 8,1-4 → NV 7,26-29; Vulg. 8,5-32 → NV 8,1-28;
Vulg. 22,1 → NV 21,37; Vulg. 22,2-31 → NV 22,1-30. As referências de Êx 35–40 conferem com a NV (conferido pelo lema nas Quaestiones);
nas Locutiones, as entradas «XXXVI, 8» (as vestes do sumo sacerdote) → 39; «XXXVI, 37» (Eliab, filho de Aquisamec) → 38; «XXXIX, 31» → 39 e «XL, 14» → 40
(numeração da LXX/VL, corrigida à mão). Uma questão com mais de uma referência vai para todos os capítulos citados.
Nas Locutiones, «[Ib. 21.]» sem capítulo continua no último citado. Erro de OCR: «[Ib. XXV, 1.]» da Quaest. CLXVII é Êx 35,1.
Aviso: a Quaest. XXII (Êx 7,22/8,7) e a XXIII têm a mesma frase («fecerunt similiter incantatores») em capítulos diferentes (NV 7 e 8).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URLQ = 'https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe'
URLL = 'https://mlat.uzh.ch/browser/cps_2.AugHip.LoInHe'
GRUPO = 'latinos-agostinho'
REF = re.compile(r'^\[(?:EXOD\. cap\. |Ib\. )?(?:([IVXLC]+)[,.]\s*(?:V\\\s*)?)?(\d+)')
NUM = re.compile(r'^\s+([IVXLC]+)\.\s*$')


def nv(c, v):
    if c == 8:
        return (7, 25 + v) if v <= 4 else (8, v - 4)
    if c == 22:
        return (21, 37) if v == 1 else (22, v - 1)
    return (c, v)


def lemas(L, a, b, cap0=None, over=None):
    """[(linha, cap NV, ref)] de todas as referências «[Ib. …]» entre a e b."""
    out, cap = [], cap0
    for i in range(a, b):
        s = L[i].strip()
        if s.startswith('QUAEST. I. ['):
            s = s[10:].strip()
        if not (s.startswith('[Ib') or s.startswith('[EXOD')):
            continue
        m = REF.match(s)
        if s.startswith('[EXOD. cap. I, V'):  # Quaest. I: «[EXOD. cap. I, V\ V\. 19, 20.]» (OCR de «vv.»)
            cap, v = 1, 19
        elif not m:
            continue
        else:
            if m.group(1):
                cap = C.romano(m.group(1))
            v = int(m.group(2))
        if cap is None:
            continue
        c2, _ = nv(cap, v)
        if over and i in over:
            c2 = over[i]
        out.append((i, c2, s[:s.find(']') + 1] if ']' in s else s[:14] + ')'))
    return out


def quest():
    L = C.cc_linhas(7312)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SECUNDUS\. Quaestiones in Exodum', l))
    a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER TERTIUS\.', l))
    q177 = next(i for i in range(a0, a1) if re.match(r'^\s+QUAEST\. CLXXVII\.', L[i]))
    ini = [(a0 + 4, 1)]  # a Quaest. I começa com «QUAEST. I. [EXOD. cap. I…»
    assert L[a0 + 4].startswith('QUAEST. I.')
    ini = [(a0 + 4, 1)] + [(i, C.romano(NUM.match(L[i]).group(1))) for i in range(a0, q177) if NUM.match(L[i])]
    ini = [(i, n) for i, n in ini]
    ns = [n for i, n in ini]
    assert ns == list(range(1, 177)), (len(ns), [x for x in zip(ns, range(1, 177)) if x[0] != x[1]][:3])
    por = {c: [] for c in C.CAPS}
    fins = [i for i, n in ini[1:]] + [q177]
    for (i, n), fim in zip(ini, fins):
        ls = lemas(L, i, fim)
        assert ls, (n, i)
        caps = []
        for _, c, _r in ls:
            if c not in caps:
                caps.append(c)
        ref = ' + '.join(r for _, _c, r in ls)
        txt = C.cortar(L, i, fim)
        # a Quaest. CLXVII traz «XXV, 1» por erro de OCR (é Êx 35,1)
        if n == 167:
            caps = [35]
        for c in caps:
            if c in por:
                por[c].append((f'{n}', ref, txt, len(caps) > 1))
    # Quaest. CLXXVII: por referência (a introdução, §1, vai com a primeira)
    ls = lemas(L, q177, a1)
    assert len(ls) >= 10
    for k, (i, c, r) in enumerate(ls):
        ini_k = q177 if k == 0 else i
        fim_k = ls[k + 1][0] if k + 1 < len(ls) else a1
        # recua até o numeral «N.» que abre a seção
        j = ini_k
        if k:
            while j > q177 and not re.match(r'^\s+\d+\.\s*$', L[j]):
                j -= 1
        num = re.match(r'^\s+(\d+)\.\s*$', L[j])
        sec = 'a partir do §1 (introdução)' if k == 0 else (f'§ {num.group(1)}' if num else 'seção')
        por[c].append((f'177 (De Tabernaculo, {sec})', r, C.cortar(L, j, fim_k), False))
    return por


def locut():
    L = C.cc_linhas(7311)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SECUNDUS\. Locutiones de Exodo', l))
    a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER TERTIUS\.', l))
    over = {}
    for i in range(a0, a1):
        s = L[i].strip()
        if s.startswith('[Ib. XXXVI, 8.]'):
            over[i] = 39
        elif s.startswith('[Ib. XXXVI, 37.]'):
            over[i] = 38
        elif s.startswith('[Ib. XXXIX, 31.]'):
            over[i] = 39
        elif s.startswith('[Ib. XL, 14.]'):
            over[i] = 40
    ls = lemas(L, a0, a1, over=over)
    blocos = {}
    fins = [x[0] for x in ls[1:]] + [a1]
    for (i, c, r), fim in zip(ls, fins):
        if c in C.CAPS:
            blocos.setdefault(c, []).append((r, C.cortar(L, i, fim)))
    return blocos


Q = quest()
LL = locut()
nq = nl = 0
for cap in C.CAPS:
    if Q[cap]:
        corpo = '\n\n'.join(f'**[Quaestiones in Heptateuchum II, q. {k}: {ref}]**\n\n{t}' for k, ref, t, multi in Q[cap])
        ks = [k for k, r, t, m in Q[cap]]
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Quaestiones in Heptateuchum, livro II (Quaestiones in Exodum)',
            'Passagem': f'Êx {cap}; Quaest. in Hept. II, ' + (f'q. {ks[0]}' if len(ks) == 1 else f'qq. {ks[0]}…{ks[-1]} ({len(ks)} trechos)'),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/2 (Zycha, 1895)',
            'Fonte': URLQ,
            'Cobre': 'todas as questões de Agostinho cuja referência cai neste capítulo (convertida da Vulgata para a Nova Vulgata); questão com referências em dois capítulos aparece nos dois',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('Questões curtas e literais (176 + a 177, «De tabernaculo»), cada uma com a referência da Vulgata entre colchetes. '
                'As referências foram convertidas à NV (Êx 7–8 e 21–22). Texto da PL revisto no Corpus Corporum, com as colunas «[col. …]» e as notas de Migne. '
                'Em Êx 26 a Quaest. 177 (trecho sobre o tabernáculo) vem em seções; a introdução (§ 1) fica com a primeira. '
                'Versão italiana: augustinus.it (latino/questioni_ettateuco/quest_ettateuco_2_libro.htm).')
        C.gravar(cap, 'agostinho-quaestiones-in-heptateuchum-2', 'Santo Agostinho, Quaestiones in Heptateuchum II (Êxodo)', campos, corpo, nota)
        nq += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Quaestiones in Heptateuchum II: nenhuma questão sobre Êx {cap} (conferido nas 177 questões do livro II).')
    if cap in LL:
        es = LL[cap]
        corpo = '\n\n'.join(f'**[Locutiones in Heptateuchum II: {r}]**\n\n{t}' for r, t in es)
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Locutiones in Heptateuchum, livro II (Locutiones de Exodo)',
            'Passagem': f'Êx {cap}; Locutiones in Hept. II, {len(es)} entrada' + ('s' if len(es) > 1 else ''),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/1 (Zycha, 1895)',
            'Fonte': URLL,
            'Cobre': 'todas as entradas deste capítulo (só gramática e idiomatismos da Vetus Latina)',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('As «Locutiones» são notas de gramática sobre as expressões estranhas da versão latina que Agostinho tinha (a Vetus Latina); '
                'só servem para ver como ele lia o versículo. Cada entrada começa com a referência da Vulgata entre colchetes (convertida à NV no capítulo); '
                'as «[Ib. 9.]» sem capítulo continuam no último citado. Texto da PL no Corpus Corporum, com as colunas «[col. …]».')
        C.gravar(cap, 'agostinho-locutiones-in-heptateuchum-2', 'Santo Agostinho, Locutiones in Heptateuchum II (Êxodo)', campos, corpo, nota)
        nl += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Locutiones in Heptateuchum II: nenhuma entrada sobre Êx {cap}.')
# pistas de Agostinho em outras obras (não conferidas no texto: só onde procurar)
C.pista(2, GRUPO, 'Agostinho, Contra Faustum XXII, 60 ss. (PL 42): Moisés mata o egípcio (Êx 2,12); a Quaest. II do livro II remete a ele. https://mlat.uzh.ch/browser?text=7432')
C.pista(1, GRUPO, 'Agostinho, Contra mendacium e Contra Faustum XXII: o «mendacium» das parteiras (Êx 1,19-20); a Quaest. I do livro II diz que volta ao tema. Não conferido: buscar «obstetric» em PL 40, 517 ss.')
C.pista(3, GRUPO, 'Agostinho, De doctrina christiana II, 40, 60 (PL 34, 63): os vasos de ouro e prata dos egípcios (Êx 3,22; 12,35), imagem do uso da cultura pagã. Não conferido no Corpus.')
C.pista(12, GRUPO, 'Agostinho, Epist. 55 (ad Ianuarium) e Contra Faustum (a Páscoa, Êx 12): não conferido; buscar «Pascha» no Corpus Corporum.')
C.pista(20, GRUPO, 'Agostinho, Sermones 8 e 9 (PL 38, 67 ss.) sobre as dez pragas e os dez mandamentos (Êx 7–12 e 20); Sermo 33 e Enarr. in Ps. 32, s. 2 (dez cordas). Não conferidos no Corpus.')
for cap in (7, 8, 9, 10, 11, 12):
    C.pista(cap, GRUPO, 'Agostinho, Sermones 8 e 9 (PL 38, 67 ss.): as dez pragas do Egito como os dez mandamentos violados. Não conferidos no Corpus.')
print(nq, 'arquivos Quaestiones;', nl, 'arquivos Locutiones')
for cap in C.CAPS:
    print(f'Êx {cap:2d}: Q {[k for k, r, t, m in Q[cap]]}  L {len(LL[cap]) if cap in LL else 0}')
C.gravar_extras(GRUPO)
C.finalizar()
