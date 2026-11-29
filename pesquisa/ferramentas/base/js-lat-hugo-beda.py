"""Hugo de São Vítor e São Beda sobre Josué (PL 175, 176, 91–95; texto do Corpus Corporum).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-hugo-beda.py

Resultado da busca (grupo `hugobeda`, ver _ausentes/_pistas):
- Hugo de São Vítor não tem comentário a Josué: as *Adnotationes elucidatoriae* cobrem o Pentateuco (idno 11054, PL 175, 29–86), os Juízes (11059),
  Reis (6015) e Rute; só duas passagens de Josué aparecem em outras obras e estão cortadas aqui por palavra-chave (APROXIMADO): as Adnotationes in
  Pentateuchon, ao Dt 27 (o altar de Ebal, Js 8,30-32; idno 11054, col. 0086B) e o *De sacramentis* I (a segunda circuncisão com facas de pedra, Js 5; idno 11082,
  col. 0349C). Grava josue/<ccc>/base/hugo-passagens-sobre-josue.md.
- São Beda (autêntico) nunca comentou Josué (comentou o Gênesis, o Tabernáculo, Samuel, Esdras, Tobias): nenhum arquivo. O que se acha na PL 91 com o nome dele
  sobre o Pentateuco e os livros históricos é pseudo-Beda (outro grupo; não gravado).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

OBRAS = {11054: ('Adnotationes elucidatoriae in Pentateuchon', 175), 11082: ('De sacramentis christianae fidei', 176), 11059: ('Adnotatiunculae in librum Judicum', 175)}
TXT = {k: C.cc_linhas(k) for k in OBRAS}
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')


def chunk(L, i):
    a = i
    while a > 0 and L[a - 1].strip():
        a -= 1
    b = i
    while b + 1 < len(L) and L[b + 1].strip():
        b += 1
    j = b + 1
    while j < len(L) and not L[j].strip():
        j += 1
    if j < len(L) and NOTA_RE.match(L[j]):
        k = j
        while k + 1 < len(L) and L[k + 1].strip():
            k += 1
        b = k
    return a, b


PASSAGENS = [
    (11054, 2893, [8], 'Dt 27: como Josué pôde escrever o Deuteronômio no altar que erigiu (Js 8,30-32)'),
    (11082, 8754, [5], 'a circuncisão: Josué circuncidou de novo o povo com facas de pedra (Js 5,2-3)'),
]
por_cap = {c: [] for c in C.CAPS}
for idno, ancora, caps, desc in PASSAGENS:
    L = TXT[idno]
    a, b = chunk(L, ancora)
    nome, vol = OBRAS[idno]
    col = C.ultima_col(L, a)
    for c in caps:
        por_cap[c].append((idno, a, f'Hugo de São Vítor, {nome}, PL {vol}' + (f', col. {col}' if col else ''), desc, C.cortar(L, a, b + 1)))
n = 0
for cap in C.CAPS:
    ps = por_cap[cap]
    if not ps:
        continue
    corpo = '\n\n'.join(f'**[{r}: {d}]**\n\n{s}' for _, _, r, d, s in ps)
    campos = {
        'Autor': 'Hugo de São Vítor (c. 1096–1141), cônego regular (escritor, não canonizado)',
        'Obra': '; '.join(sorted({OBRAS[p[0]][0] for p in ps})) + ' (passagem sobre Josué)',
        'Passagem': f'Js {cap}; ' + '; '.join(p[2] for p in ps),
        'Edição': ' e '.join(f'PL {v}' for v in sorted({OBRAS[p[0]][1] for p in ps})) + ' (Migne, Patrologia Latina; texto revisto do Corpus Corporum)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({p[0] for p in ps})),
        'Cobre': 'só o parágrafo em que Hugo trata deste ponto de Josué (corte por palavra-chave)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = 'Corte APROXIMADO, por palavra-chave (o parágrafo inteiro, com as notas de Migne). Hugo não comentou o livro de Josué.'
    C.gravar(cap, 'hugo-passagens-sobre-josue', 'Hugo de São Vítor, passagens sobre Josué', campos, corpo, nota)
    n += 1
    print(f'Js {cap}: {len(corpo)//1024 or 1} KB')
for cap in range(1, 25):
    if cap not in (5, 8):
        C.ausente(cap, 'hugobeda', f'Hugo de São Vítor e São Beda: sem comentário nem passagem própria sobre Js {cap} (Hugo não comentou Josué; Beda também não)')
C.pista(24, 'hugobeda', 'Hugo de São Vítor, Adnotatiunculae in librum Judicum (PL 175, col. 0087–0088; idno 11059), sobre Jz 2,6 «Dimisit ergo Josue populum»: explica a retomada de Js 24,28-31 no começo dos Juízes')
C.pista(1, 'hugobeda', 'Hugo de São Vítor, Adnotationes in Pentateuchon (PL 175, col. 0069C e 0072D; idno 11054): Josué sobe com Moisés ao monte (Ex 24,13; 32,17); ver Js 1,1 («ministro de Moisés»)')
C.gravar_extras('hugobeda')
print(n, 'arquivos')
C.finalizar()
