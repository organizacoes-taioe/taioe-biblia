"""Hugo de São Vítor, Adnotationes in libros Regum, «Adnotatiunculae in Regum secundum» (= II Samuel; PL 175), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-hugo.py

Texto 11055 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiR). Dez notas curtas «[15]»–«[24]» (lema + glosa); a nota de Migne de cada uma («II REG. N.») dá o capítulo (1, 5, 7, 11, 14, 15, 17, 21, 23, 24).
Só os capítulos com nota têm texto; os demais ficam ausentes.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiR'
GRUPO = 'lat-hugo'
L = C.cc_linhas(11055)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+ADNOTATIUNCULAE IN REGUM SECUNDUM', l))
a1 = next(i for i, l in enumerate(L) if re.match(r'^\s+ADNOTATIUNCULAE IN REGUM TERTIUM', l))
itens = [(i, int(m.group(1))) for i in range(a0, a1) for m in [re.match(r'^\[(\d+)\]', L[i])] if m]
itens = [(i, n) for i, n in itens if n >= 15]
assert [n for i, n in itens] == list(range(15, 25)), itens
notas = {}
for i in range(a0, a1):
    m = re.match(r'^\s+(\d+): \(II REG\. ([IVXL]+)', L[i])
    if m:
        notas[int(m.group(1))] = C.romano(m.group(2))
assert len(notas) == 10, notas
por = {}
bounds = [i for i, _ in itens] + [a1]
for k, ((i, n), b) in enumerate(zip(itens, bounds[1:])):
    por.setdefault(notas[n], []).append((i, b, n))
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Hugo de São Vítor, Adnotatiunculae in Regum secundum: sem nota sobre 2 Sm {cap}.')
        continue
    pedacos = [C.cortar(L, a, b) for a, b, n in por[cap]]
    corpo = '\n\n[…]\n\n'.join(pedacos)
    campos = {
        'Autor': 'Hugo de São Vítor (c. 1096–1141)',
        'Obra': 'Adnotationes in libros Regum, «Adnotatiunculae in Regum secundum»',
        'Passagem': f'2 Sm {cap} (nota' + ('s ' if len(por[cap]) > 1 else ' ') + ', '.join(str(n) for a, b, n in por[cap]) + ' da série)',
        'Edição': C.edicao_pl(175, corpo),
        'Fonte': URL,
        'Cobre': 'só a(s) nota(s) de Hugo a este capítulo, inteira(s)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = 'Notas curtas, só sobre pontos escolhidos (10 em todo II Samuel). Capítulo lido pela nota de Migne («II REG. N.»), conferida com a Nova Vulgata. Texto da PL revisto no Corpus Corporum.'
    C.gravar(cap, 'hugo-adnotatiunculae-in-regum-secundum', 'Hugo de São Vítor, Adnotatiunculae in Regum secundum', campos, corpo, nota)
    print(f'2 Sm {cap}: notas', [n for a, b, n in por[cap]])
C.gravar_extras(GRUPO)
C.finalizar()
