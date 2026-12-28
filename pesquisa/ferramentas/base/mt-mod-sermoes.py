"""Sermões e tratados latinos inteiros sobre perícopes de Mateus (Corpus Corporum em cache), no capítulo da perícope.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-mod-sermoes.py"""
import os, re, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
M = importlib.import_module('mt-mod-comum')

HDR = re.compile(r'^\s*(?:\[col\. \w+\]\s*)?(?:\d+ )?(?:SERMO(?:NIS)?|Sermo|HOMILIA)\s+(PRIM[AU]S?|[IVXLC]+)(?![A-Za-z])')


def sermoes(idno):
    ls = C.cc_linhas(idno)
    ix = []
    for i, l in enumerate(ls):
        m = HDR.match(l)
        if m:
            s = m.group(1)
            ix.append((i, 1 if s.startswith('PRIM') else C.romano(s)))
    out = {}
    for k, (i, n) in enumerate(ix):
        j = ix[k + 1][0] if k + 1 < len(ix) else len(ls)
        out.setdefault(n, (i, j))  # o primeiro com o número
    return ls, out, ix


def seq(idno):
    """por ordem no arquivo (1, 2, 3...), para coleções sem número confiável"""
    ls, _, ix = sermoes(idno)
    return ls, {k + 1: (i, ix[k + 1][0] if k + 1 < len(ix) else len(ls)) for k, (i, _) in enumerate(ix)}


def titulo(ls, i):
    t = ' '.join(x.strip() for x in ls[i:i + 4] if x.strip() and not x.startswith('[') and not x.startswith('___'))
    t = re.sub(r'\s+', ' ', t.split('ADMONITIO')[0]).strip()
    return t[:170]


def cont(mapa_txt):
    """'cap:n,n-m;cap:n' -> {cap: [n]}"""
    d = {}
    for p in mapa_txt.split(';'):
        c, ns = p.split(':')
        for x in ns.split(','):
            a, _, b = x.partition('-')
            d.setdefault(int(c), []).extend(range(int(a), int(b or a) + 1))
    return d


caps_por_arq = {}


def grava(arq, autor, obra, ed, idnos_mapa, nota=None):
    """idnos_mapa: [(idno, ls, faixas, mapa {cap:[n]}, rotulo)]"""
    por_cap = {}
    for idno, ls, fx, mapa, rot in idnos_mapa:
        for cap, ns in mapa.items():
            for n in ns:
                if n not in fx:
                    print('FALTA', arq, rot, n)
                    continue
                i, j = fx[n]
                por_cap.setdefault(cap, []).append((idno, rot, n, titulo(ls, i), C.cortar(ls, i, j)))
    for cap, L in sorted(por_cap.items()):
        corpo = '\n\n'.join(f'## {rot} {n}: {tit}\n\n{txt}' for _, rot, n, tit, txt in L)
        ids = sorted({x[0] for x in L})
        C.gravar(cap, arq, f'Mateus {cap}: {autor}, {obra}', {
            'Autor': autor, 'Obra': obra,
            'Passagem': f'Mt {cap}: ' + ', '.join(f'{r} {n}' for _, r, n, _, _ in L),
            'Edição': ed, 'Fonte': 'Corpus Corporum, ' + '; '.join(f'idno {x} ({C.cc_url(x)})' for x in ids),
            'Cobre': f'{len(L)} texto(s) inteiro(s) sobre perícope do capítulo', 'Oriental': 'não', 'Língua': 'latim'}, corpo, nota)
    caps_por_arq[arq] = sorted(por_cap)
    print(arq, len(por_cap), 'caps', sum(len(v) for v in por_cap.values()), 'textos')


# Agostinho, Sermones de Scripturis 51–94
ls, fx, _ = sermoes(7334)
grava('agostinho-sermoes', 'Agostinho', 'Sermones de Scripturis (sobre Mateus, 51–94)', 'PL 38', [(7334, ls, fx, cont(
    '1:51;3:52;5:53-55;6:56-60;7:61;8:62-63;10:64-65;11:66-70;12:71-72;13:73-74;14:75-76;15:77;17:78-80;18:81-83;19:84-86;20:87-88;21:89;22:90-92;25:93-94'), 'Sermo')],
    nota='O sermão 89 (figueira, Mt 21,19) comenta também Lc 24,28; o 51 trata as duas genealogias (Mt 1 e Lc 3).')

# Leão Magno
ls, fx, _ = sermoes(7631)
paix = {}
for n in range(52, 71):
    i, j = fx[n]
    p = C.cap_vg(' '.join(ls[i:j]), palavras=None)
    a, b = p.get(26, 0), p.get(27, 0)
    cs = [c for c, v in ((26, a), (27, b)) if v >= 2 and v * 2 >= max(a, b)] or [26 if a >= b else 27]
    for c in cs:
        paix.setdefault(c, []).append(n)
mapa = cont('2:31-38;5:95;17:51;28:71-72')
mapa.update(paix)
grava('leao-sermoes', 'Leão Magno', 'Sermones', 'PL 54', [(7631, ls, fx, mapa, 'Sermo')],
      nota='Os sermões da Paixão (52–70) harmonizam os Evangelhos; foram postos no capítulo (26 ou 27) que mais citam, medida automática.')

# Gregório Magno
ls, fx, _ = sermoes(8053)
grava('gregorio-homilias', 'Gregório Magno', 'Homiliae in Evangelia', 'PL 76', [(8053, ls, fx, cont('2:10;4:5,16;10:4;11:6;12:3;13:11;20:19;22:38;25:9,12'), 'Homilia')])

# Pedro Crisólogo
ls, fx, _ = sermoes(7597)
grava('crisologo-sermoes', 'Pedro Crisólogo', 'Sermones', 'PL 52', [(7597, ls, fx, cont(
    '1:145-146;2:150-153,156-159;3:160,167;4:11-13;5:38,53;6:7-9,67-72;8:15-16,18-21;9:28-31,34,50;12:37;13:47-48,96-97;14:127,173-174;15:171;28:74-77,80'), 'Sermo')],
    nota='Só os de perícope de Mateus. Os de Marcos e Lucas (mesmos milagres e parábolas: 1–6, 17, 22–26, 32–33, 36, 51–52, 98–102 etc.) ficam para esses livros. 67–72 explicam o Pai-Nosso.')

# Máximo de Turim
la, fa = seq(7653)
lb, fb = seq(7652)
grava('maximo-sermoes', 'Máximo de Turim', 'Sermones et Homiliae', 'PL 57', [
    (7653, la, fa, cont('4:15-16;8:112;10:105;11:113;14:106;15:108;18:114'), 'Sermo'),
    (7652, lb, fb, cont('4:37;8:115;9:108;13:111,118;18:85;19:117;22:114'), 'Homilia')],
    nota='Número = ordem no arquivo do Corpus Corporum (edição de Bruni, PL 57; a autoria de várias peças é discutida). Edição crítica moderna: CCSL 23.')

# Beda
ls, fx = seq(8509)
grava('beda-homilias', 'Beda', 'Homiliae', 'PL 94', [(8509, ls, fx, cont(
    '1:5,104;2:9;3:11;7:56;8:103;9:47,69;12:93;14:45;15:19;16:41;17:18;19:42;20:43,113;21:23,91;22:68;28:26,28'), 'Homilia')],
    nota='PL 94 mistura homilias autênticas (50, CCSL 122: edição moderna) e de outros (homiliário): número = ordem no arquivo, não o da PL. Conferir a autenticidade antes de atribuir a Beda.')

# Bernardo
parts = []
for idno, mp, rot in ((11236, {5: [1]}, 'In festo omnium sanctorum, sermo'), (11219, {2: [2, 3]}, 'In Epiphania, sermo')):
    ls, fx, _ = sermoes(idno)
    parts.append((idno, ls, fx, mp, rot))
for idno, cap, rot in ((11241, 2, 'In nativitate SS. Innocentium'), (11312, 19, 'In verba Evangelii (Ecce nos reliquimus omnia)')):
    ls = C.cc_linhas(idno)
    parts.append((idno, ls, {1: (0, len(ls))}, {cap: [1]}, rot))
grava('bernardo-sermoes', 'Bernardo de Claraval', 'Sermones', 'PL 183–184', parts,
      nota='PL: conferir volume e coluna. O sermão «In verba Evangelii» é atribuído também a Godofredo de Auxerre (de memória: conferir).')


def um(arq, autor, obra, ed, idno, cap, a, b, cobre, nota=None):
    ls = C.cc_linhas(idno)
    C.gravar(cap, arq, f'Mateus {cap}: {autor}, {obra}', {'Autor': autor, 'Obra': obra, 'Passagem': cobre, 'Edição': ed,
             'Fonte': f'Corpus Corporum, idno {idno} ({C.cc_url(idno)})', 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'latim'},
             C.cortar(ls, a, b if b else len(ls)), nota)
    caps_por_arq[arq] = [cap]


um('cipriano-pai-nosso', 'Cipriano', 'De dominica oratione', 'PL 4', 125, 6, 0, None, 'Mt 6,9-13: tratado inteiro')
ls = C.cc_linhas(47)
a = next(i for i, l in enumerate(ls) if 'CAPUT PRIMUM' in l)
b = next(i for i, l in enumerate(ls) if re.match(r'^\s*CAPUT X\.', l))
um('tertuliano-oratione', 'Tertuliano', 'De oratione, caps. 1–9', 'PL 1', 47, 6, a, b, 'Mt 6,9-13 (o Pai-Nosso, caps. 1–9; o resto trata da oração em geral)')
ls = C.cc_linhas(6976)
caps5 = [i for i, l in enumerate(ls) if 'LIBER QUINTUS' in l][0]
a = [i for i, l in enumerate(ls) if i > caps5 and 'CAPUT IV.' in l][0]
b = next(i for i, l in enumerate(ls) if i > a and 'LIBER SEXTUS' in l)
um('ambrosio-sacramentis', 'Ambrósio', 'De sacramentis V, 4', 'PL 16', 6976, 6, a, b, 'Mt 6,9-13 (o Pai-Nosso)')
ls, fx = seq(7852)
grava('cesario-homilia', 'Cesário de Arles', 'Homiliae', 'PL 67', [(7852, ls, fx, {25: [14]}, 'Homilia')], nota='Autoria das homilias deste apêndice é discutida.')

C.finalizar()
caps = [c for v in caps_por_arq.values() for c in v]
M.registrar('mt-mod-sermoes.py', 'sermões e tratados inteiros sobre perícopes (12 autores)', caps, 'corte pelos cabeçalhos; perícope pelo título/lema', len(caps))
