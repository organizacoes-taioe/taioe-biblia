"""Hugo de São Vítor, Adnotationes in libros Regum, «Adnotatiunculae in Regum primum» (= I Samuel; PL 175, 95–), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-hugo.py

Texto 11055 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiR). Catorze notas curtas «[n]» (lema + glosa); a nota de Migne de cada uma («I REG. N.») dá o capítulo, que confere com o lema na Nova Vulgata,
salvo a n.º 14 («I REG. XXIV» na PL, mas o lema «Est apud me multis diebus vel annis» é 1 Sm 29,3: lido como 29). Só os capítulos com nota têm texto; os demais ficam ausentes.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiR'
GRUPO = 'lat-hugo'
L = C.cc_linhas(11055)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+ADNOTATIUNCULAE IN REGUM PRIMUM', l))
a1 = next(i for i, l in enumerate(L) if re.match(r'^\s+ADNOTATIUNCULAE IN REGUM SECUNDUM', l))
itens = [(i, int(m.group(1))) for i in range(a0, a1) for m in [re.match(r'^\[(\d+)\]', L[i])] if m]
assert len(itens) == 14, itens
notas = {}
for i in range(a0, a1 + 12):  # as notas 13–14 vêm logo depois do título do livro II (rodapé da última página)
    m = re.match(r'^\s+(\d+): \(I REG\. ([IVXL]+)', L[i])
    if m:
        notas[int(m.group(1))] = C.romano(m.group(2))
assert len(notas) == 14, notas
notas[14] = 29  # a PL traz XXIV; o lema é 1 Sm 29,3
por = {}
bounds = [i for i, _ in itens] + [a1]
for k, ((i, n), b) in enumerate(zip(itens, bounds[1:])):
    por.setdefault(notas[n], []).append((i, b, n))
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Hugo de São Vítor, Adnotatiunculae in Regum primum: sem nota sobre 1 Sm {cap}.')
        continue
    pedacos = [C.cortar(L, a, b) for a, b, n in por[cap]]
    corpo = '\n\n[…]\n\n'.join(pedacos)
    campos = {
        'Autor': 'Hugo de São Vítor (c. 1096–1141)',
        'Obra': 'Adnotationes in libros Regum, «Adnotatiunculae in Regum primum»',
        'Passagem': f'1 Sm {cap} (nota' + ('s ' if len(por[cap]) > 1 else ' ') + ', '.join(str(n) for a, b, n in por[cap]) + ' da série)',
        'Edição': C.edicao_pl(175, corpo),
        'Fonte': URL,
        'Cobre': 'só a(s) nota(s) de Hugo a este capítulo, inteira(s)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = 'Notas curtas, só sobre pontos escolhidos (14 em todo I Samuel). Capítulo lido pela nota de Migne («I REG. N.»), conferida com a Nova Vulgata. Texto da PL revisto no Corpus Corporum.'
    C.gravar(cap, 'hugo-adnotatiunculae-in-regum-primum', 'Hugo de São Vítor, Adnotatiunculae in Regum primum', campos, corpo, nota)
    print(f'1 Sm {cap}: notas', [n for a, b, n in por[cap]])
C.gravar_extras(GRUPO)
C.finalizar()
