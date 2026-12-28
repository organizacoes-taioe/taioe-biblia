"""Sermões e tratados latinos inteiros sobre perícopes de João (Corpus Corporum em cache), no capítulo da perícope.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-mod-sermoes.py"""
import os, re, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
M = importlib.import_module('joao-mod-comum')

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
        C.gravar(cap, arq, f'João {cap}: {autor}, {obra}', {
            'Autor': autor, 'Obra': obra,
            'Passagem': f'Jo {cap}: ' + ', '.join(f'{r} {n}' for _, r, n, _, _ in L),
            'Edição': ed, 'Fonte': 'Corpus Corporum, ' + '; '.join(f'idno {x} ({C.cc_url(x)})' for x in ids),
            'Cobre': f'{len(L)} texto(s) inteiro(s) sobre perícope do capítulo', 'Oriental': 'não', 'Língua': 'latim'}, corpo, nota)
    caps_por_arq[arq] = sorted(por_cap)
    print(arq, len(por_cap), 'caps', sum(len(v) for v in por_cap.values()), 'textos')


# Agostinho, Sermones de Scripturis 117–147
ls, fx, _ = sermoes(7334)
grava('agostinho-sermoes', 'Agostinho', 'Sermones de Scripturis (sobre João, 117–147)', 'PL 38', [(7334, ls, fx, cont(
    '1:117-122;2:123;5:124-129;6:130-132;7:133;8:134;9:125,135-136;10:137-139;12:140;14:141-142;16:143-145;21:146-147'), 'Sermo')],
    nota='O sermão 130 traz «cap. V» no título, mas é a multiplicação dos pães (Jo 6); o 125 trata Jo 5 e 9.')

# Gregório Magno
ls, fx, _ = sermoes(8053)
grava('gregorio-homilias', 'Gregório Magno', 'Homiliae in Evangelia', 'PL 76', [(8053, ls, fx, cont('1:7;4:28;8:18;10:14;14:30;15:27;20:22,25,26;21:24'), 'Homilia')])

# Pedro Crisólogo
ls, fx, _ = sermoes(7597)
grava('crisologo-sermoes', 'Pedro Crisólogo', 'Sermones', 'PL 52', [(7597, ls, fx, cont('7:85;11:63-65;20:81,84;21:78'), 'Sermo')],
      nota='Só os de perícope de João.')

# Máximo de Turim
lb, fb = seq(7652)
grava('maximo-sermoes', 'Máximo de Turim', 'Homiliae', 'PL 57', [(7652, lb, fb, cont('4:97-98'), 'Homilia')],
      nota='Número = ordem no arquivo do Corpus Corporum. Homilias sobre a esmola e a Samaritana; autoria discutida.')

# Beda
ls, fx = seq(8509)
grava('beda-homilias', 'Beda', 'Homiliae', 'PL 94', [(8509, ls, fx, cont(
    '1:4,7,14,17,48-49,79;2:13,22,157;3:37;5:16;6:21;8:20;10:46;12:24;13:25;14:36;15:35;16:30,32;21:8,40'), 'Homilia')],
    nota='PL 94 mistura homilias autênticas (CCSL 122: edição moderna) e de outros; número = ordem no arquivo, não o da PL. Conferir a autenticidade antes de atribuir a Beda.')

# Bernardo
parts = []
ls, fx, _ = sermoes(11212)
parts.append((11212, ls, fx, {2: [1, 2]}, 'Dominica I post octavam Epiphaniae, sermo'))
ls = C.cc_linhas(11217)
parts.append((11217, ls, {1: (0, len(ls))}, {13: [1]}, 'In Coena Domini'))
grava('bernardo-sermoes', 'Bernardo de Claraval', 'Sermones', 'PL 183', parts, nota='Volume e colunas da PL: conferir.')


def um(arq, autor, obra, ed, idno, cap, a, b, cobre, nota=None):
    ls = C.cc_linhas(idno)
    C.gravar(cap, arq, f'João {cap}: {autor}, {obra}', {'Autor': autor, 'Obra': obra, 'Passagem': cobre, 'Edição': ed,
             'Fonte': f'Corpus Corporum, idno {idno} ({C.cc_url(idno)})', 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'latim'},
             C.cortar(ls, a, b if b else len(ls)), nota)
    caps_por_arq[arq] = [cap]


ls = C.cc_linhas(6976)
l3 = next(i for i, l in enumerate(ls) if 'LIBER TERTIUS' in l)
a = next(i for i, l in enumerate(ls) if i > l3 and 'CAPUT PRIMUM' in l)
b = next(i for i, l in enumerate(ls) if i > a and 'CAPUT II.' in l)
um('ambrosio-sacramentis', 'Ambrósio', 'De sacramentis III, 1', 'PL 16', 6976, 13, a, b, 'Jo 13,4-11 (o lava-pés)')
C.finalizar()
caps = [c for v in caps_por_arq.values() for c in v]
M.registrar('joao-mod-sermoes.py', 'sermões inteiros sobre perícopes de João', caps, 'corte pelos cabeçalhos; perícope pelo título/lema', len(caps))
