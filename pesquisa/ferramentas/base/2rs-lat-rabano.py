"""Rábano Mauro, Commentaria in libros Regum (= «Commentariorum in libros IV Regum», PL 109, 9–280), Livro IV (= 2 Reis), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-rabano.py

Texto 8905 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3). O «IN LIBRUM IV.» tem 25 «CAPUT» que seguem a Vulgata (IV Regum) = NV (só hebr. 12,1 = Vg 11,21).
Corte exato pelos «CAPUT», mas a numeração de Rábano diverge da Vulgata em 6–11 (fica sem caput o 8 = Hazael; o VIII «fames in Samaria» cobre 6,24–7; o IX, Jehu, cobre 9–10;
o X e o XI, Atalia e Joiada, são ambos 11): MAPA põe cada caput nos capítulos a que o título (e a pontuação por 4-gramas da NV) o refere; caput que trata de dois capítulos vai inteiro aos dois. Rábano é compilação (Beda, Isidoro, Agostinho, Jerônimo, Josefo; marcas «(Ex Isidoro.)» ficam no texto).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3'
GRUPO = 'lat-rabano'
L = C.cc_linhas(8905)
ini = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM IV\.', l))
caps = [i for i in range(ini, len(L)) if re.match(r'^\s+CAPUT ', L[i])]
assert len(caps) == 25, len(caps)
bounds = caps + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
seg[1] = (ini, seg[1][1])
MAPA = {c: [c] for c in C.CAPS}
MAPA.update({6: [6, 7, 8], 7: [8], 9: [9], 10: [9], 11: [10, 11], 12: [12], 13: [13], 14: [14], 15: [15], 16: [15, 16], 17: [16, 17], 18: [18], 19: [19], 20: [20], 21: [21], 22: [22], 23: [22, 23], 24: [24], 25: [25]})
del MAPA[8]
rom = lambda k: re.match(r'\s*(CAPUT \w+)', L[caps[k - 1]]).group(1)
for cap in C.CAPS:
    if cap not in MAPA:
        C.ausente(cap, GRUPO, f'Rábano Mauro, In libros Regum (L. IV): nenhum caput próprio sobre 2 Rs {cap} (o caput IX, Jehu, e o VIII passam direto por ele).')
        continue
    ks = MAPA[cap]
    a, b = seg[ks[0]][0], seg[ks[-1]][1]
    corpo = C.cortar(L, a, b)
    rot = ' a '.join([rom(ks[0])] + ([rom(ks[-1])] if len(ks) > 1 else []))
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in libros Regum (Commentariorum in libros IV Regum), Livro IV',
        'Passagem': f'2 Rs {cap} (Rábano, L. IV, {rot})',
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (corte exato pelo «CAPUT»)' + ('; a numeração de Rábano não coincide com a da Vulgata neste ponto: o caput pode tratar também do capítulo vizinho (conferir)' if cap in (6, 7, 9, 10, 11, 16, 17, 23) else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação alegórica de Rábano (marcas «(Ex Isidoro.)», «(Ex Beda.)» e notas «(CAP. N.)» de Migne ficam no texto). '
            'Rábano segue Beda e Isidoro de perto; por isso este texto repete o que está nos outros. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentaria-in-libros-regum-l4', 'Rábano Mauro, Commentaria in libros Regum (Livro IV)', campos, corpo, nota)
    print(f'2 Rs {cap:2d}: linhas {a}-{b} ({b - a})', rot)
C.gravar_extras(GRUPO)
C.finalizar()
