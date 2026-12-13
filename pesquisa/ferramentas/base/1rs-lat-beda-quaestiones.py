"""Beda, Quaestiones XXX in libros Regum (Epistola ad Nothelmum; PL 91, 713–), e Pseudo-Beda, Quaestiones super libros Regum (PL 93), por capítulo de 1 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-beda-quaestiones.py

Beda (Corpus 8467, https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR): das 30 questões a Nothelmo, sete são de 1 Rs (n.º 11 → 6,2 «triginta cubitos» × 2 Cr 3,4; 12 → 6,8 «ostium lateris medii»; 13 → 6,9 «laquearibus cedrinis»;
14 → 8,8 «vectes eminerent»; 15 → 8,65 «festivitatem celebrem… Emath»; 16 → 16,34 «Ahiel de Bethel Jericho»; 17 → 20,10 «Haec faciant mihi dii», Ben-Hadad).
Pseudo-Beda (Corpus 8485, https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2): «IN LIBRUM TERTIUM» tem 8 «caput», os mesmos de Isidoro (de quem depende): I = Salomão (1 Rs 1); II = templo (6–8); III = parábolas e cedro/hissopo (5); IV = julgamento (3);
V = rainha do Sul (10); VI = queda de Salomão (11); VII = divisão das tribos (12); VIII = Elias (17–18). Corte exato pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

GRUPO = 'lat-beda-quaestiones'
# ---------- Beda, Quaestiones in libros Regum
URL1 = 'https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR'
L = C.cc_linhas(8467)
its = [i for i, l in enumerate(L) if re.match(r'^\s+\d+\.\s*$', l)]
assert len(its) == 30, len(its)
CAPQ = {11: 6, 12: 6, 13: 6, 14: 8, 15: 8, 16: 16, 17: 20}
por = {}
for n, cap in CAPQ.items():
    a, b = its[n - 1], its[n]
    por.setdefault(cap, []).append((n, a, b))
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO + '-beda', f'Beda, Quaestiones XXX in libros Regum: sem questão sobre 1 Rs {cap} (só 1 Rs 6, 8, 16 e 20 têm questão).')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for n, a, b in por[cap])
    campos = {
        'Autor': 'Beda, o Venerável (672/3–735)',
        'Obra': 'Quaestiones XXX in libros Regum (Epistola ad Nothelmum)',
        'Passagem': f'1 Rs {cap} (' + ('questões ' if len(por[cap]) > 1 else 'questão ') + ', '.join(str(n) for n, a, b in por[cap]) + ' de 30)',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL1,
        'Cobre': 'só a questão (ou questões) de Beda a este capítulo, inteira(s)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'beda-quaestiones-in-libros-regum', 'Beda, Quaestiones XXX in libros Regum', campos, corpo,
             'Das 30 questões a Nothelmo, sete tratam de 1 Rs (n.º 11–17); capítulo lido pelo lema da questão. Texto da PL revisto no Corpus Corporum.')
    print('Beda quaest., 1 Rs', cap, [n for n, a, b in por[cap]])

# ---------- Pseudo-Beda, Quaestiones super libros Regum
URL2 = 'https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiR2'
L = C.cc_linhas(8485)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM TERTIUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN LIBRUM QUARTUM', l))
capi = [i for i in range(a0, a1) if re.match(r'^\s+CAPUT\.? ', L[i])]
assert len(capi) == 8, capi
fim = capi[1:] + [a1]
sg = {k: (a, b) for k, (a, b) in enumerate(zip(capi, fim), 1)}
sg[1] = (a0, sg[1][1])
porp = {1: [sg[1]], 6: [sg[2]], 7: [sg[2]], 8: [sg[2]], 5: [sg[3]], 3: [sg[4]], 10: [sg[5]], 11: [sg[6]], 12: [sg[7]], 17: [sg[8]], 18: [sg[8]]}
rot = {i: 'caput ' + r for i, r in zip(capi, ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'])}
for cap in C.CAPS:
    if cap not in porp:
        C.ausente(cap, GRUPO + '-pseudo', f'Pseudo-Beda, Quaestiones super libros Regum (L. III, 8 caput): nenhum trecho próprio sobre 1 Rs {cap}.')
        continue
    segs = porp[cap]
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b in segs)
    rots = [t for a, b in segs for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Pseudo-Beda (obra tradicionalmente editada entre as de Beda; compilação de séc. VIII–IX)',
        'Obra': 'Quaestiones super libros Regum (L. III, 8 caput = 1 Rs)',
        'Passagem': f'1 Rs {cap}; ' + (rots[0] if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(93, corpo),
        'Fonte': URL2,
        'Cobre': 'o «CAPUT» inteiro' + ('; vale para 1 Rs 6, 7 e 8 (o templo)' if cap in (6, 7, 8) else '; vale para 1 Rs 17 e 18 (Elias)' if cap in (17, 18) else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pseudo-beda-quaestiones-super-libros-regum', 'Pseudo-Beda, Quaestiones super libros Regum', campos, corpo,
             'No Livro III há 8 «caput» (Salomão, templo, parábolas, julgamento, rainha, queda, divisão, Elias), como em Isidoro (de quem depende). Atribuição a capítulos por leitura do conteúdo. Texto da PL revisto no Corpus Corporum.')
    print('Pseudo-Beda, 1 Rs', cap, segs, rots[:1])
C.gravar_extras(GRUPO + '-beda')
C.gravar_extras(GRUPO + '-pseudo')
C.finalizar()
