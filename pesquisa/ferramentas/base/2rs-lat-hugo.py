"""Hugo de São Vítor, Adnotationes in libros Regum, «Adnotatiunculae in Regum quartum» (= 2 Reis; PL 175), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-hugo.py

Texto 11055 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiR). Notas curtas «[n]» (lema + glosa) até o fim do texto; a nota de Migne de cada uma («IV REG. N.») dá o capítulo.
Só os capítulos com nota têm texto; os demais ficam ausentes.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiR'
GRUPO = 'lat-hugo'
L = C.cc_linhas(11055)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+ADNOTATIUNCULAE IN REGUM QUARTUM', l))
a1 = len(L)
itens = [(i, int(m.group(1))) for i in range(a0, a1) for m in [re.match(r'^\[(\d+)\]', L[i])] if m]
notas = {}
for i in range(a0, a1):
    m = re.match(r'^\s+(\d+): \(IV REG\. ([IVXL]+)', L[i])
    if m:
        notas[int(m.group(1))] = C.romano(m.group(2))
print('itens', [n for i, n in itens], 'notas', notas)
assert all(n in notas for i, n in itens), [n for i, n in itens if n not in notas]
por = {}
bounds = [i for i, _ in itens] + [a1]
for (i, n), b in zip(itens, bounds[1:]):
    por.setdefault(notas[n], []).append((i, b, n))
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Hugo de São Vítor, Adnotatiunculae in Regum quartum: sem nota sobre 2 Rs {cap}.')
        continue
    pedacos = [C.cortar(L, a, b) for a, b, n in por[cap]]
    corpo = '\n\n[…]\n\n'.join(pedacos)
    campos = {
        'Autor': 'Hugo de São Vítor (c. 1096–1141)',
        'Obra': 'Adnotationes in libros Regum, «Adnotatiunculae in Regum quartum»',
        'Passagem': f'2 Rs {cap} (nota' + ('s ' if len(por[cap]) > 1 else ' ') + ', '.join(str(n) for a, b, n in por[cap]) + ' da série)',
        'Edição': C.edicao_pl(175, corpo),
        'Fonte': URL,
        'Cobre': 'só a(s) nota(s) de Hugo a este capítulo, inteira(s)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = 'Notas curtas, só sobre pontos escolhidos, de caráter literal e filológico (Hebraeo). Capítulo lido pela nota de Migne («IV REG. N.»). Texto da PL revisto no Corpus Corporum.'
    C.gravar(cap, 'hugo-adnotatiunculae-in-regum-quartum', 'Hugo de São Vítor, Adnotatiunculae in Regum quartum', campos, corpo, nota)
    print(f'2 Rs {cap}: notas', [n for a, b, n in por[cap]])
C.gravar_extras(GRUPO)
C.finalizar()
