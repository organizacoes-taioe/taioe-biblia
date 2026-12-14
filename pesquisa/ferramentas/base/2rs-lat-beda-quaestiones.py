"""Beda, Quaestiones XXX in libros Regum (Epistola ad Nothelmum; PL 91, 713–), e Pseudo-Beda, Quaestiones super libros Regum (PL 93), por capítulo de 2 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-beda-quaestiones.py

Beda (Corpus 8467, https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR): das 30 questões a Nothelmo, treze são de 2 Rs (n.º 18 → 11,5 «tertia pars vestrum introeat sabbato»; 19 → 11,12 «diadema et testimonium»; 20 → 12,15 «non fiebat ratio»;
21 → 14,7 «percussit Edom in valle Salinarum»; 22 → 14,25 «terminos Israel ab introitu Emath»; 23 → 17,29 «unaquaeque gens fabricata est deum»; 24 → 18,34 «ubi est Deus Emath»; 25 → 20,10 «ascendat umbra decem lineis»;
26 → 22,14 «in secunda»; 27 → 23,10 «contaminavit Tophet»; 28 → 23,11 «equos quos dederant reges Iudae»; 29 → 23,13 «excelsa… montis Offensionis»; 30 → 24,14 «transtulit omnem Hierusalem… artificem et clusorem»). Corte pelo número da questão (exato).
Pseudo-Beda (Corpus 8485, https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2): «IN LIBRUM QUARTUM» tem 8 «caput» (os mesmos de Isidoro, de quem depende), seguidos de outros (IX em diante já são Esdras/Macabeus: fora): I = Elias e os quinquagenários (1);
II = águas de Jericó e III = os meninos (2); IV = o bastão e o morto (4); V = o ferro (6); VI = Ezequias doente e VII = os tesouros (20); VIII = a transmigração (24–25). Corte exato pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

GRUPO = 'lat-beda-quaestiones'
# ---------- Beda, Quaestiones in libros Regum
URL1 = 'https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR'
L = C.cc_linhas(8467)
its = [i for i, l in enumerate(L) if re.match(r'^\s+\d+\.\s*$', l)]
assert len(its) == 30, len(its)
fimq = its + [len(L)]
CAPQ = {18: 11, 19: 11, 20: 12, 21: 14, 22: 14, 23: 17, 24: 18, 25: 20, 26: 22, 27: 23, 28: 23, 29: 23, 30: 24}
por = {}
for n, cap in CAPQ.items():
    por.setdefault(cap, []).append((n, its[n - 1], fimq[n]))
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO + '-beda', f'Beda, Quaestiones XXX in libros Regum: sem questão sobre 2 Rs {cap} (só 2 Rs 11, 12, 14, 17, 18, 20, 22, 23 e 24 têm questão).')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for n, a, b in por[cap])
    campos = {
        'Autor': 'Beda, o Venerável (672/3–735)',
        'Obra': 'Quaestiones XXX in libros Regum (Epistola ad Nothelmum)',
        'Passagem': f'2 Rs {cap} (' + ('questões ' if len(por[cap]) > 1 else 'questão ') + ', '.join(str(n) for n, a, b in por[cap]) + ' de 30)',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL1,
        'Cobre': 'só a questão (ou questões) de Beda a este capítulo, inteira(s)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'beda-quaestiones-in-libros-regum', 'Beda, Quaestiones XXX in libros Regum', campos, corpo,
             'Das 30 questões a Nothelmo, treze tratam de 2 Rs (n.º 18–30); capítulo lido pelo versículo-lema da questão (conferido com o texto). Texto da PL revisto no Corpus Corporum.')
    print('Beda quaest., 2 Rs', cap, [n for n, a, b in por[cap]])

# ---------- Pseudo-Beda, Quaestiones super libros Regum
URL2 = 'https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2'
L = C.cc_linhas(8485)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM QUARTUM\.', l))
capi = [i for i in range(a0, len(L)) if re.match(r'^\s+CAPUT\.? ', L[i])][:9]
assert len(capi) == 9 and 'septuaginta annis' in L[capi[8]].lower(), capi
fim = capi[1:]
sg = {k: (a, b) for k, (a, b) in enumerate(zip(capi[:8], fim), 1)}
sg[1] = (a0, sg[1][1])
porp = {1: [sg[1]], 2: [sg[2], sg[3]], 4: [sg[4]], 6: [sg[5]], 20: [sg[6], sg[7]], 24: [sg[8]], 25: [sg[8]]}
rot = {i: 'caput ' + r for i, r in zip(capi, ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'])}
for cap in C.CAPS:
    if cap not in porp:
        C.ausente(cap, GRUPO + '-pseudo', f'Pseudo-Beda, Quaestiones super libros Regum (L. IV, 8 caput = 2 Rs): nenhum trecho próprio sobre 2 Rs {cap}.')
        continue
    segs = porp[cap]
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b in segs)
    rots = [t for a, b in segs for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Pseudo-Beda (obra tradicionalmente editada entre as de Beda; compilação de séc. VIII–IX)',
        'Obra': 'Quaestiones super libros Regum (L. IV, 8 caput = 2 Rs)',
        'Passagem': f'2 Rs {cap}; ' + ', '.join(rots),
        'Edição': C.edicao_pl(93, corpo),
        'Fonte': URL2,
        'Cobre': 'os «CAPUT» inteiros' + ('; o caput VIII trata da transmigração para a Babilônia em geral: vale para 2 Rs 24–25' if cap in (24, 25) else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pseudo-beda-quaestiones-super-libros-regum', 'Pseudo-Beda, Quaestiones super libros Regum', campos, corpo,
             'No Livro IV há 8 «caput» sobre 2 Rs (os mesmos de Isidoro, de quem depende); os seguintes (IX em diante) já são Esdras/Macabeus e ficaram de fora. Atribuição a capítulos por leitura do conteúdo. Texto da PL revisto no Corpus Corporum.')
    print('Pseudo-Beda, 2 Rs', cap, segs, rots)
C.gravar_extras(GRUPO + '-beda')
C.gravar_extras(GRUPO + '-pseudo')
C.finalizar()
