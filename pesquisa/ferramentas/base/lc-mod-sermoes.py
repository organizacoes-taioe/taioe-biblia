"""Sermões e tratados latinos inteiros sobre perícopes de Lucas (Corpus Corporum em cache), no capítulo da perícope.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-mod-sermoes.py"""
import os, re, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
M = importlib.import_module('lc-mod-comum')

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
        C.gravar(cap, arq, f'Lucas {cap}: {autor}, {obra}', {
            'Autor': autor, 'Obra': obra,
            'Passagem': f'Lc {cap}: ' + ', '.join(f'{r} {n}' for _, r, n, _, _ in L),
            'Edição': ed, 'Fonte': 'Corpus Corporum, ' + '; '.join(f'idno {x} ({C.cc_url(x)})' for x in ids),
            'Cobre': f'{len(L)} texto(s) inteiro(s) sobre perícope do capítulo', 'Oriental': 'não', 'Língua': 'latim'}, corpo, nota)
    caps_por_arq[arq] = sorted(por_cap)
    print(arq, len(por_cap), 'caps', sum(len(v) for v in por_cap.values()), 'textos')


# Agostinho, Sermones de Scripturis 98–116
ls, fx, _ = sermoes(7334)
grava('agostinho-sermoes', 'Agostinho', 'Sermones de Scripturis (sobre Lucas, 98–116)', 'PL 38', [(7334, ls, fx, cont(
    '7:98-99;9:100;10:101-104;11:105-106;12:107-109;13:110-111;14:112;16:113;17:114;18:115;24:116'), 'Sermo')])
ls, fx, _ = sermoes(7335)
grava('agostinho-sermoes-natal', 'Agostinho', 'Sermones de Tempore (Natal)', 'PL 38', [(7335, ls, fx, {2: [190]}, 'Sermo')],
      nota='Só o sermão 190, o que mais cita Lc 2 (medida pela Vulgata); os outros sermões de Natal tratam sobretudo de Jo 1.')

# Leão Magno (Natal)
ls, fx, _ = sermoes(7631)
grava('leao-sermoes', 'Leão Magno', 'Sermones in Nativitate Domini (21–30)', 'PL 54', [(7631, ls, fx, cont('2:21-30'), 'Sermo')],
      nota='Sermões doutrinais sobre o Natal; não comentam Lc 2 versículo a versículo.')

# Gregório Magno
ls, fx, _ = sermoes(8053)
grava('gregorio-homilias', 'Gregório Magno', 'Homiliae in Evangelia', 'PL 76', [(8053, ls, fx, cont('2:8;3:20;7:33;8:15;9:32;10:17;13:12;14:36-37;15:34;16:40;18:2;19:39;21:1,35;24:23;13:31'), 'Homilia')])

# Pedro Crisólogo
ls, fx, _ = sermoes(7597)
grava('crisologo-sermoes', 'Pedro Crisólogo', 'Sermones', 'PL 52', [(7597, ls, fx, cont(
    '1:86-92,140-144;2:148-149;3:137,167;7:93-95,102-103;11:39;12:22-26,101,104,162-164;13:98-99,105-106;15:1-5,168-169;16:66,121-126;17:139,161'), 'Sermo')],
    nota='Só os de perícope de Lucas; escolha pelo título e pela medida do texto. 1–5: o filho pródigo.')

# Máximo de Turim
la, fa = seq(7653)
lb, fb = seq(7652)
grava('maximo-sermoes', 'Máximo de Turim', 'Sermones et Homiliae', 'PL 57', [
    (7653, la, fa, cont('1:57-61;5:95;19:99-100'), 'Sermo'),
    (7652, lb, fb, cont('1:65;3:66;6:116;7:67;13:109-111;17:2-3'), 'Homilia')],
    nota='Número = ordem no arquivo do Corpus Corporum (PL 57; a autoria de várias peças é discutida).')

# Beda
ls, fx = seq(8509)
grava('beda-homilias', 'Beda', 'Homiliae', 'PL 94', [(8509, ls, fx, cont('1:1,2,38,39,76;2:6,10,12,15,80,81;3:78;4:90,99;5:54,82,105;6:53,56,88,114,118;7:64,75,87;8:83,84;9:121,124;10:61,106,117,155;11:33,98,107,126,158;12:86,122,127;13:72,132;14:51,65,125;15:52,97,156;16:50,57,63;17:62,100;18:59,71,85;19:58,73,115,131;20:95,96;21:74,123;22:109;24:27,29,34,111'), 'Homilia')],
    nota='PL 94 mistura homilias autênticas (CCSL 122: edição moderna) e de outros; número = ordem no arquivo, não o da PL. Conferir a autenticidade antes de atribuir a Beda.')

# Aelredo
ls, fx = seq(11501)
ls2 = C.cc_linhas(11260)
grava('aelredo-sermoes', 'Aelredo de Rievaulx', 'Sermones e De Jesu puero duodenni', 'PL 184 e 195', [(11501, ls, fx, cont('1:8;2:2,4;10:17'), 'Sermo'),
      (11260, ls2, {1: (0, len(ls2))}, {2: [1]}, 'De Jesu puero duodenni (Lc 2,41-52), inteiro')], nota='Volumes da PL: conferir.')

# Bernardo
parts = []
for idno, cap, rot in ((11211, 1, 'De laudibus Virginis Matris (Super Missus est, as quatro homilias)'), (11223, 1, 'In Annuntiatione'), (11240, 1, 'In Nativitate S. Joannis Baptistae'),
                       (11220, 2, 'In Purificatione'), (11239, 2, 'In Nativitate Domini'), (11225, 10, 'In Assumptione (Lc 10,38-42)')):
    ls = C.cc_linhas(idno)
    parts.append((idno, ls, {1: (0, len(ls))}, {cap: [1]}, rot))
grava('bernardo-sermoes', 'Bernardo de Claraval', 'Sermones', 'PL 183', parts, nota='Cada item é a série inteira. Volume e colunas da PL: conferir.')


def um(arq, autor, obra, ed, idno, cap, a, b, cobre, nota=None):
    ls = C.cc_linhas(idno)
    C.gravar(cap, arq, f'Lucas {cap}: {autor}, {obra}', {'Autor': autor, 'Obra': obra, 'Passagem': cobre, 'Edição': ed,
             'Fonte': f'Corpus Corporum, idno {idno} ({C.cc_url(idno)})', 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'latim'},
             C.cortar(ls, a, b if b else len(ls)), nota)
    caps_por_arq[arq] = [cap]


C.finalizar()
caps = [c for v in caps_por_arq.values() for c in v]
M.registrar('lc-mod-sermoes.py', 'sermões inteiros sobre perícopes de Lucas', caps, 'corte pelos cabeçalhos; perícope pelo título/lema', len(caps))
