"""Beda, Quaestiones XXX in libros Regum (Epistola ad Nothelmum; PL 91, 713–), e Pseudo-Beda (?), Quaestiones super libros Regum (PL 93, 429–; ex Rábano/Beda), por capítulo de II Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-beda-quaestiones.py

Beda (Corpus 8467, https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR): das 30 questões a Nothelmo, quatro são de 2 Sm (n.º 7 → 1,18 «docere filios Juda arcum»; 8 → 8,2 «mensus est eos funiculo»; 9 → 23,8 «tenerrimus ligni vermiculus»;
10 → 23,20 «Banaias e o leão na cisterna»; capítulo lido pelo lema na Nova Vulgata).
Pseudo-Beda (Corpus 8485, https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2): «IN LIBRUM SECUNDUM» tem 6 «caput», os mesmos de Isidoro (de quem depende): I = 2 Sm 7; II = 2 Sm 11–12 (vai aos dois); III = Absalão (vai a 2 Sm 15 e 18); IV = cisterna e VI = valentes (2 Sm 23); V = Ps 17 (2 Sm 22). Corte exato pelos «CAPUT».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

GRUPO = 'lat-beda-quaestiones'
# ---------- Beda, Quaestiones in libros Regum
URL1 = 'https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR'
L = C.cc_linhas(8467)
its = [i for i, l in enumerate(L) if re.match(r'^\s+\d+\.\s*$', l)]
assert len(its) == 30, len(its)
CAPQ = {7: 1, 8: 8, 9: 23, 10: 23}
por = {}
for n, cap in CAPQ.items():
    a, b = its[n - 1], its[n]
    por.setdefault(cap, []).append((n, a, b))
caps_q = set(por)
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO + '-beda', f'Beda, Quaestiones XXX in libros Regum: sem questão sobre 2 Sm {cap} (só 2 Sm 1, 8 e 23 têm questão).')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for n, a, b in por[cap])
    campos = {
        'Autor': 'Beda, o Venerável (672/3–735)',
        'Obra': 'Quaestiones XXX in libros Regum (Epistola ad Nothelmum)',
        'Passagem': f'2 Sm {cap} (questão' + ('ões ' if len(por[cap]) > 1 else ' ') + ', '.join(str(n) for n, a, b in por[cap]) + ' de 30)',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL1,
        'Cobre': 'só a questão (ou questões) de Beda a este capítulo, inteira(s)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'beda-quaestiones-in-libros-regum', 'Beda, Quaestiones XXX in libros Regum', campos, corpo,
             'Das 30 questões a Nothelmo, só seis tratam de 2 Sm; as demais, de 2 Sm e 1–2 Rs. Capítulo lido pelo lema da questão na Nova Vulgata. Texto da PL revisto no Corpus Corporum.')
    print('Beda quaest., 2 Sm', cap, [n for n, a, b in por[cap]])

# ---------- Pseudo-Beda, Quaestiones super libros Regum
URL2 = 'https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2'
L = C.cc_linhas(8485)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM SECUNDUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN LIBRUM TERTIUM', l))
capi = [i for i in range(a0, a1) if re.match(r'^\s+CAPUT\.? ', L[i])]
assert len(capi) == 6, capi
fim = capi[1:] + [a1]
sg = {k: (a, b) for k, (a, b) in enumerate(zip(capi, fim), 1)}
sg[1] = (a0, sg[1][1])
porp = {7: [sg[1]], 11: [sg[2]], 12: [sg[2]], 15: [sg[3]], 18: [sg[3]], 22: [sg[5]], 23: [sg[4], sg[6]]}
rot = {i: 'caput ' + r for i, r in zip(capi, ['I', 'II', 'III', 'IV', 'V', 'VI'])}
for cap in C.CAPS:
    if cap not in porp:
        C.ausente(cap, GRUPO + '-pseudo', f'Pseudo-Beda, Quaestiones super libros Regum (L. II, 6 caput): nenhum trecho próprio sobre 2 Sm {cap}.')
        continue
    segs = porp[cap]
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b in segs)
    rots = [t for a, b in segs for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Pseudo-Beda (obra tradicionalmente editada entre as de Beda; compilação de séc. VIII–IX)',
        'Obra': 'Quaestiones super libros Regum (L. II, 6 caput = 2 Sm)',
        'Passagem': f'2 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(93, corpo),
        'Fonte': URL2,
        'Cobre': 'o «CAPUT» inteiro' + ('; vale para 2 Sm 11 e 12 juntos' if cap in (11, 12) else '; vale para 2 Sm 15 e 18 (Absalão)' if cap in (15, 18) else '; dois trechos (caput IV e VI), separados por […]' if cap == 23 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pseudo-beda-quaestiones-super-libros-regum', 'Pseudo-Beda, Quaestiones super libros Regum', campos, corpo,
             'No Livro II há 6 «caput» (templo, Betsabeia, Absalão, cisterna, salmo 17, valentes), fora da ordem bíblica, como em Isidoro. Texto da PL revisto no Corpus Corporum.')
    print('Pseudo-Beda, 2 Sm', cap, segs, rots[:1], rots[-1:])
C.gravar_extras(GRUPO + '-beda')
C.gravar_extras(GRUPO + '-pseudo')
C.finalizar()
