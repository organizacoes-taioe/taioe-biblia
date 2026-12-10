"""Beda, Quaestiones XXX in libros Regum (Epistola ad Nothelmum; PL 91, 713–), e Pseudo-Beda (?), Quaestiones super libros Regum (PL 93, 429–; ex Rábano/Beda), por capítulo de I Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-beda-quaestiones.py

Beda (Corpus 8467, https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR): 30 questões ao Livro dos Reis a pedido de Nothelmo; as seis primeiras são de 1 Sm (n.º 1 → 2,35; 2 → 3,19; 3 → 6,19; 4 → 7,2; 5 → 20,14; 6 → 25,29; lidas pelo lema na Nova Vulgata).
Pseudo-Beda (Corpus 8485, https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2): 19 «caput» sobre 1 Sm (sequência: 1–31), tipologia (Heli e o sacerdócio, Saul e Davi como Cristo etc.). Os «caput» I–XVI são cortados por programação dinâmica
com faixas de capítulo lidas nos títulos; o XVII (Amalec = 1 Sm 30), o XVIII (a pitonisa = 28) e o XIX (morte de Saul = 31) vão direto. Aproximado.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

GRUPO = 'lat-beda-quaestiones'
# ---------- Beda, Quaestiones in libros Regum
URL1 = 'https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR'
L = C.cc_linhas(8467)
its = [i for i, l in enumerate(L) if re.match(r'^\s+\d+\.\s*$', l)]
assert len(its) == 30, len(its)
CAPQ = {1: 2, 2: 3, 3: 6, 4: 7, 5: 20, 6: 25}
por = {}
for n, cap in CAPQ.items():
    a, b = its[n - 1], its[n]
    por.setdefault(cap, []).append((n, a, b))
caps_q = set(por)
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO + '-beda', f'Beda, Quaestiones XXX in libros Regum: sem questão sobre 1 Sm {cap} (só 1 Sm 2, 3, 6, 7, 20 e 25 têm questão).')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for n, a, b in por[cap])
    campos = {
        'Autor': 'Beda, o Venerável (672/3–735)',
        'Obra': 'Quaestiones XXX in libros Regum (Epistola ad Nothelmum)',
        'Passagem': f'1 Sm {cap} (questão' + ('ões ' if len(por[cap]) > 1 else ' ') + ', '.join(str(n) for n, a, b in por[cap]) + ' de 30)',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL1,
        'Cobre': 'só a questão (ou questões) de Beda a este capítulo, inteira(s)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'beda-quaestiones-in-libros-regum', 'Beda, Quaestiones XXX in libros Regum', campos, corpo,
             'Das 30 questões a Nothelmo, só seis tratam de 1 Sm; as demais, de 2 Sm e 1–2 Rs. Capítulo lido pelo lema da questão na Nova Vulgata. Texto da PL revisto no Corpus Corporum.')
    print('Beda quaest., 1 Sm', cap, [n for n, a, b in por[cap]])

# ---------- Pseudo-Beda, Quaestiones super libros Regum
URL2 = 'https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2'
L = C.cc_linhas(8485)
capi = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(capi) >= 19
capi = capi[:19]
fim1 = capi[18]
fim = next(i for i in range(capi[18] + 1, len(L)) if re.match(r'^\s+CAPUT PRIMUM', L[i]))
FX = [(1, 2), (2, 2), (4, 6), (7, 7), (9, 10), (14, 14), (15, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 19), (19, 21), (21, 22), (21, 24), (24, 26)]
lim = [(0, 1, 1)] + [(i, *FX[k]) for k, i in enumerate(capi[:16])]
cadeia, blocos, n_ref = G.cortar_por_lema(C, L, 0, capi[16], N=31, limites=lim, usar_kw=True)
porp = G.por_capitulo(blocos, cadeia)
porp[30] = (capi[16], capi[17])
porp[28] = (capi[17], capi[18])
porp[31] = (capi[18], fim)
rot = {i: f'caput {r}' for i, r in zip(capi, ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX'])}
for cap in C.CAPS:
    if cap not in porp:
        C.ausente(cap, GRUPO + '-pseudo', f'Pseudo-Beda, Quaestiones super libros Regum (caput I–XIX sobre 1 Sm): nenhum trecho próprio sobre 1 Sm {cap}.')
        continue
    a, b = porp[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Pseudo-Beda (obra tradicionalmente editada entre as de Beda; compilação de séc. VIII–IX)',
        'Obra': 'Quaestiones super libros Regum (caput I–XIX = 1 Sm)',
        'Passagem': f'1 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(93, corpo),
        'Fonte': URL2,
        'Cobre': 'a exposição tipológica ao capítulo; aproximado (conferir na fonte), ±6 linhas nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pseudo-beda-quaestiones-super-libros-regum', 'Pseudo-Beda, Quaestiones super libros Regum', campos, corpo,
             'Os «caput» da obra seguem a história, mas não coincidem com os capítulos bíblicos (os títulos às vezes não correspondem ao texto: o caput X, «David e Golias», trata de 1 Sm 18). Corte aproximado por 4-gramas da Nova Vulgata e palavras-chave. Texto da PL revisto no Corpus Corporum.')
    print('Pseudo-Beda, 1 Sm', cap, a, b, rots[:1], rots[-1:])
C.gravar_extras(GRUPO + '-beda')
C.gravar_extras(GRUPO + '-pseudo')
C.finalizar()
