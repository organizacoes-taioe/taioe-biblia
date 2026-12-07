"""Santo Agostinho, Quaestiones in Heptateuchum III (In Leviticum, 94 questões) e Locutiones in Heptateuchum III (de Levitico; PL 34), por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-agostinho.py

Baixa UMA vez os textos 7312 (Quaestiones, livros I–VII) e 7311 (Locutiones) do Corpus Corporum (os mesmos do Êxodo; já no cache) e grava, em
levitico/<ccc>/base/, agostinho-quaestiones-in-heptateuchum-3.md e agostinho-locutiones-in-heptateuchum-3.md.
Como corta: cada questão do livro III vem com um numeral romano (I…XCIV; a I é «QUAEST. I. [LEVIT. cap. V…]»; a XII sai sem ponto: «XII [Ib. VI, 12.]») e uma
ou mais referências «[Ib. V, 2-6.]» no começo; as referências são da Vulgata/Vetus Latina e convertem-se à NV (Vulg. 6,1-7 → NV 5,20-26; Vulg. 6,8-30 → NV 6,1-23);
uma referência com vários capítulos («[Ib. IV, 3-7, et VIII, …]») põe a questão em todos. «[Ib. 17-19.]» sem capítulo continua no último citado.
Erros de OCR: «[In. XXI, 12.]» = «Ib.»; nas Locutiones, «[Ib. XV, 16.]» (entre V,3 e VI,9) é Lv 5,15-16 e «[Ib. 32.]» depois de VI,17 é Lv 7,2.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URLQ = 'https://mlat.uzh.ch/browser/cps_2.AugHip.QuInHe'
URLL = 'https://mlat.uzh.ch/browser/cps_2.AugHip.LoInHe'
GRUPO = 'latinos-agostinho'
NUMQ = re.compile(r'^\s*([IVXLC]+)\.?\s*(\[(?:Ib|In|LEVIT)|$)')
TOK = re.compile(r'([IVXLC]+)(?=[,.\s])|(\d+)')


def nv_cap(c, v):
    if c == 6:
        if v <= 7:
            return 5
        if v <= 30:
            return 6
        return 7  # OCR: «VI, 32» etc.
    return c


def refs_de(txt, cap0):
    """caps NV citados num colchete «[Ib. IV, 3-7, et VIII, 14.]»; devolve (lista de caps, cap corrente Vulgata)."""
    b = txt[:txt.find(']') + 1] if ']' in txt else txt[:40]
    b = re.sub(r'^\[(Ib|In|LEVIT)\.?( cap\.)?', '', b).replace('V\\', ' ').strip('[] ')
    cap, caps = cap0, []
    for m in re.finditer(r'\b([IVXLC]{1,6})\b[,.\s]|\b(\d+)\b', b + ' '):
        if m.group(1):
            try:
                cap = C.romano(m.group(1))
            except KeyError:
                continue
            new = True
        else:
            v = int(m.group(2))
            if cap is None:
                continue
            c = nv_cap(cap, v)
            if c not in caps:
                caps.append(c)
    return caps, cap


def quest():
    L = C.cc_linhas(7312)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER TERTIUS\. Quaestiones in Leviticum', l))
    a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER QUARTUS\.', l))
    q1 = next(i for i in range(a0, a1) if L[i].startswith('QUAEST. I.'))
    ini = [(q1, 1)]
    for i in range(q1 + 1, a1):
        m = NUMQ.match(L[i])
        if m:
            ini.append((i, C.romano(m.group(1))))
    ns = [n for i, n in ini]
    assert ns == list(range(1, 95)), [x for x in zip(ns, range(1, 95)) if x[0] != x[1]][:3]
    fins = [i for i, n in ini[1:]] + [a1]
    por = {c: [] for c in C.CAPS}
    cap = 5
    for (i, n), fim in zip(ini, fins):
        t = ' '.join(x.strip() for x in L[i:i + 3])
        t = re.sub(r'^QUAEST\. I\. |^[IVXLC]+\.?\s*', '', t)
        t = re.sub(r'^\[In\b', '[Ib', t)
        caps, cap = refs_de(t, cap)
        assert caps, (n, i, t[:80])
        ref = t[:t.find(']') + 1]
        txt = C.cortar(L, i, fim)
        for c in caps:
            por[c].append((str(n), ref, txt, len(caps) > 1))
    return por


def locut():
    L = C.cc_linhas(7311)
    a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER TERTIUS\. Locutiones de Levitico', l))
    a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER QUARTUS\.', l))
    ls, cap = [], 1
    for i in range(a0, a1):
        s = L[i].strip()
        if not re.match(r'^\[(Ib|In|LEVIT)', s):
            continue
        if s.startswith('[Ib. XV, 16.]'):
            s = '[Ib. V, 15, 16.]' + s[13:]
        caps, cap = refs_de(s, cap)
        if s.startswith('[Ib. 32.]'):
            caps = [7]
        if caps:
            ls.append((i, caps[0], s[:s.find(']') + 1]))
    blocos = {}
    fins = [x[0] for x in ls[1:]] + [a1]
    for (i, c, r), fim in zip(ls, fins):
        blocos.setdefault(c, []).append((r, C.cortar(L, i, fim)))
    return blocos


Q = quest()
LL = locut()
nq = nl = 0
for cap in C.CAPS:
    if Q[cap]:
        corpo = '\n\n'.join(f'**[Quaestiones in Heptateuchum III, q. {k}: {ref}]**\n\n{t}' for k, ref, t, multi in Q[cap])
        ks = [k for k, r, t, m in Q[cap]]
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Quaestiones in Heptateuchum, livro III (Quaestiones in Leviticum)',
            'Passagem': f'Lv {cap}; Quaest. in Hept. III, ' + (f'q. {ks[0]}' if len(ks) == 1 else f'qq. {ks[0]}…{ks[-1]} ({len(ks)} trechos)'),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/2 (Zycha, 1895)',
            'Fonte': URLQ,
            'Cobre': 'todas as questões de Agostinho cuja referência cai neste capítulo (convertida da Vulgata para a Nova Vulgata); questão com referências em dois capítulos aparece nos dois',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('Questões curtas e literais (94 no livro III), cada uma com a referência da Vulgata entre colchetes. '
                'Referências convertidas à NV: Vulg. 6,1-7 = NV 5,20-26 e Vulg. 6,8-30 = NV 6,1-23. Texto da PL revisto no Corpus Corporum, com as colunas «[col. …]» e as notas de Migne. '
                'Versão italiana: augustinus.it (latino/questioni_ettateuco/quest_ettateuco_3_libro.htm).')
        C.gravar(cap, 'agostinho-quaestiones-in-heptateuchum-3', 'Santo Agostinho, Quaestiones in Heptateuchum III (Levítico)', campos, corpo, nota)
        nq += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Quaestiones in Heptateuchum III: nenhuma questão sobre Lv {cap} (conferido nas 94 questões do livro III).')
    if cap in LL:
        es = LL[cap]
        corpo = '\n\n'.join(f'**[Locutiones in Heptateuchum III: {r}]**\n\n{t}' for r, t in es)
        campos = {
            'Autor': 'Santo Agostinho (354–430)',
            'Obra': 'Locutiones in Heptateuchum, livro III (Locutiones de Levitico)',
            'Passagem': f'Lv {cap}; Locutiones in Hept. III, {len(es)} entrada' + ('s' if len(es) > 1 else ''),
            'Edição': C.edicao_pl(34, corpo) + '; CSEL 28/1 (Zycha, 1895)',
            'Fonte': URLL,
            'Cobre': 'todas as entradas deste capítulo (só gramática e idiomatismos da Vetus Latina)',
            'Oriental': 'não',
            'Língua': 'la',
        }
        nota = ('As «Locutiones» são notas de gramática sobre as expressões estranhas da versão latina que Agostinho tinha (a Vetus Latina); '
                'só servem para ver como ele lia o versículo. Cada entrada começa com a referência da Vulgata entre colchetes (convertida à NV no capítulo); '
                'as «[Ib. 9.]» sem capítulo continuam no último citado. Texto da PL no Corpus Corporum, com as colunas «[col. …]».')
        C.gravar(cap, 'agostinho-locutiones-in-heptateuchum-3', 'Santo Agostinho, Locutiones in Heptateuchum III (Levítico)', campos, corpo, nota)
        nl += 1
    else:
        C.ausente(cap, GRUPO, f'Agostinho, Locutiones in Heptateuchum III: nenhuma entrada sobre Lv {cap}.')
# pistas de Agostinho em outras obras (NÃO conferidas no texto: só onde procurar)
C.pista(11, GRUPO, 'Agostinho, Contra Faustum VI e XXXII (PL 42): alimentos puros e impuros, o porco e o ruminante, lidos em sentido espiritual (Lv 11). Não conferido no Corpus.')
C.pista(12, GRUPO, 'Agostinho, Contra Faustum XIX (PL 42) e Epist. 98 (a circuncisão ao oitavo dia, Lv 12,3; o sacrifício da purificação). Não conferidos no Corpus.')
C.pista(16, GRUPO, 'Agostinho, De civitate Dei X, 5–6 e Contra Faustum (o sacrifício, o bode emissário; Lv 16). Não conferidos no Corpus.')
C.pista(17, GRUPO, 'Agostinho, Contra Faustum XX (PL 42): o sangue e o sacrifício aos demônios (Lv 17,7,10-14). Não conferido no Corpus.')
C.pista(19, GRUPO, 'Agostinho, Sermo 90 e De moribus Ecclesiae catholicae (o amor ao próximo, Lv 19,18 «amarás o teu próximo»); Enarr. in Ps. 33. Não conferidos no Corpus.')
C.pista(25, GRUPO, 'Agostinho, Enarr. in Ps. 98 e Sermo 8 (o jubileu, o ano de remissão; Lv 25). Não conferidos no Corpus.')
print(nq, 'arquivos Quaestiones;', nl, 'arquivos Locutiones')
for cap in C.CAPS:
    print(f'Lv {cap:2d}: Q {[k for k, r, t, m in Q[cap]]}  L {len(LL[cap]) if cap in LL else 0}')
C.gravar_extras(GRUPO)
C.finalizar()
