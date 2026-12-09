"""Hugo de São Vítor, Adnotatiunculae in librum Judicum (PL 175, 87–96), cortadas por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-hugo.py

Baixa UMA vez o texto 11059 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiJ; o mesmo cache de Josué) e grava
juizes/<ccc>/base/hugo-adnotatiunculae-in-librum-iudicum.md.
Como corta: são notas curtas, versículo a versículo, de cada uma com o número de nota de Migne «[n]» no começo do parágrafo; a nota de rodapé «n: (JUD. XII.)» diz o capítulo
de Juízes. O capítulo vai da primeira «[n]» com referência «JUD. N» até a seguinte; as notas com outras referências («Hebr. XI», «Gen. XXII») ficam no capítulo em curso.
O prefácio sobre o livro (antes da nota [1]) entra em Jz 1. Hugo não tem nota sobre Jz 7, 8, 10 e 21 (aqui o corte vai de uma referência à próxima, então a nota
sobre Jz 9 abre depois do trecho de Jz 6).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiJ'
GRUPO = 'hugo'
L = C.cc_linhas(11059)
TXT = '\n'.join(L)
NOTAS = {int(a): C.romano(b) for a, b in re.findall(r'^\s+(\d+): \(JUD\. ([IVXL]+)\.?\)', TXT, flags=re.M)}
assert len(NOTAS) == 17, NOTAS
anc = {}   # capítulo -> linha da primeira «[n]» desse capítulo
for i, l in enumerate(L):
    for m in re.finditer(r'(?:^|\s)\[(\d+)\]', l):
        n = int(m.group(1))
        if n in NOTAS and NOTAS[n] not in anc and not re.match(r'^\s+\d+:', l):
            anc[NOTAS[n]] = i
caps = sorted(anc)
assert caps == [1, 2, 3, 4, 5, 6, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], caps
# o fim do texto: antes da lista de notas de Migne («____») que fecha o arquivo
FIM = next(i for i in range(max(anc.values()), len(L)) if re.match(r'^_{20,}\s*$', L[i]))
ini = dict(anc)
ini[1] = 0
n_arq = 0
for k, cap in enumerate(caps):
    a = ini[cap]
    b = ini[caps[k + 1]] if k + 1 < len(caps) else FIM
    # a nota de rodapé que fecha a coluna anterior fica de fora: recuar até antes de «____» se houver
    corpo = C.cortar(L, a, b)
    col = C.ultima_col(L, a)
    campos = {
        'Autor': 'Hugo de São Vítor (c. 1096–1141), cônego regular (escritor, não canonizado)',
        'Obra': 'Adnotatiunculae in librum Judicum',
        'Passagem': f'Jz {cap}; nota «[{[n for n, c in NOTAS.items() if c == cap][0]}]» de Migne em diante' + (f', col. {col}' if col else ''),
        'Edição': C.edicao_pl(175, corpo) + ' (Migne, Patrologia Latina; texto revisto do Corpus Corporum)',
        'Fonte': URL,
        'Cobre': 'as notas de Hugo desde a que cita este capítulo até a do capítulo seguinte',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Notas curtas, literais, sobre palavras e dificuldades do texto (Hugo não faz leitura alegórica aqui). O corte vai da nota que cita este capítulo até a que cita o seguinte; '
            'notas de outros livros (Hebr., Gen., Ex.) ficam onde estão no texto. As notas de rodapé de Migne vêm entre as colunas. '
            + ('Antes da nota [1] vem o prefácio sobre o livro, que entra aqui. ' if cap == 1 else '')
            + ('Aproximado: a nota [7] (Jz 6,11, Joás) e a [8] (Jz 9) são as únicas entre Jz 6 e 11; nada sobre Jz 7–8 e 10. ' if cap in (6, 9) else ''))
    C.gravar(cap, 'hugo-adnotatiunculae-in-librum-iudicum', 'Hugo de São Vítor, Adnotatiunculae in librum Judicum', campos, corpo, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: {len(corpo)//1024 or 1} KB')
for cap in C.CAPS:
    if cap not in anc:
        C.ausente(cap, GRUPO, f'Hugo de São Vítor, Adnotatiunculae in librum Judicum: nenhuma nota sobre Jz {cap}.')
C.gravar_extras(GRUPO)
print(n_arq, 'arquivos')
C.finalizar()
