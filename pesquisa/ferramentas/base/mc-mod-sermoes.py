"""Sermões e tratados latinos inteiros sobre perícopes de Marcos (Corpus Corporum em cache), no capítulo da perícope.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-mod-sermoes.py"""
import os, re, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C
M = importlib.import_module('mc-mod-comum')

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
        C.gravar(cap, arq, f'Marcos {cap}: {autor}, {obra}', {
            'Autor': autor, 'Obra': obra,
            'Passagem': f'Mc {cap}: ' + ', '.join(f'{r} {n}' for _, r, n, _, _ in L),
            'Edição': ed, 'Fonte': 'Corpus Corporum, ' + '; '.join(f'idno {x} ({C.cc_url(x)})' for x in ids),
            'Cobre': f'{len(L)} texto(s) inteiro(s) sobre perícope do capítulo', 'Oriental': 'não', 'Língua': 'latim'}, corpo, nota)
    caps_por_arq[arq] = sorted(por_cap)
    print(arq, len(por_cap), 'caps', sum(len(v) for v in por_cap.values()), 'textos')


# Agostinho, Sermones de Scripturis 95–97
ls, fx, _ = sermoes(7334)
grava('agostinho-sermoes', 'Agostinho', 'Sermones de Scripturis (sobre Marcos, 95–97)', 'PL 38', [(7334, ls, fx, cont('8:95-96;13:97'), 'Sermo')])

# Gregório Magno
ls, fx, _ = sermoes(8053)
grava('gregorio-homilias', 'Gregório Magno', 'Homiliae in Evangelia', 'PL 76', [(8053, ls, fx, cont('16:21,29'), 'Homilia')])

# Pedro Crisólogo
ls, fx, _ = sermoes(7597)
grava('crisologo-sermoes', 'Pedro Crisólogo', 'Sermones', 'PL 52', [(7597, ls, fx, cont('3:32;5:17,33-36;6:49,170;7:100;9:51-52'), 'Sermo')], nota='Só os de perícope de Marcos.')

# Máximo de Turim
la, fa = seq(7653)
grava('maximo-sermoes', 'Máximo de Turim', 'Sermones', 'PL 57', [(7653, la, fa, cont('8:107'), 'Sermo')], nota='Número = ordem no arquivo do Corpus Corporum.')

# Beda
ls, fx = seq(8509)
grava('beda-homilias', 'Beda', 'Homiliae', 'PL 94', [(8509, ls, fx, cont('1:3,130;2:67;6:89;7:60,101;8:55,133;9:70,94,116;10:128;11:92;12:66;13:129;14:102;16:110,112'), 'Homilia')],
    nota='PL 94 mistura homilias autênticas (CCSL 122: edição moderna) e de outros; número = ordem no arquivo, não o da PL. Conferir a autenticidade antes de atribuir a Beda.')

# Bernardo
ls = C.cc_linhas(11214)
grava('bernardo-sermoes', 'Bernardo de Claraval', 'Sermones', 'PL 183', [(11214, ls, {1: (0, len(ls))}, {8: [1]}, 'Dominica VI post Pentecosten')], nota='Série inteira (a multiplicação dos pães, Mc 8). Volume da PL: conferir.')


def um(arq, autor, obra, ed, idno, cap, a, b, cobre, nota=None):
    ls = C.cc_linhas(idno)
    C.gravar(cap, arq, f'Marcos {cap}: {autor}, {obra}', {'Autor': autor, 'Obra': obra, 'Passagem': cobre, 'Edição': ed,
             'Fonte': f'Corpus Corporum, idno {idno} ({C.cc_url(idno)})', 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'latim'},
             C.cortar(ls, a, b if b else len(ls)), nota)
    caps_por_arq[arq] = [cap]


C.finalizar()
caps = [c for v in caps_por_arq.values() for c in v]
M.registrar('mc-mod-sermoes.py', 'sermões inteiros sobre perícopes de Marcos', caps, 'corte pelos cabeçalhos; perícope pelo título/lema', len(caps))
