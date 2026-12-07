"""Procópio de Gaza, Commentarii in Octateuchum: Commentarii in Leviticum (PG 87/1, 691–794), por capítulo do Levítico (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-gregos-procopio.py

Mesmo OCR do Êxodo (archive.org «patrologiaecurs267unkngoog», _djvu.txt; cache/levitico/proc_lat_djvu.txt, copiado de cache/exodo/). O comentário ao Levítico vai da linha
«33 COMMENTARII IN LEVITICUM» (41945; antes dele, o fim do Êxodo, c. 691) à linha 47448 (antes de «COMMENTARII IN NUMEROS», 47449). Catena (Orígenes, Cirilo, Teodoreto, Dídimo…),
com o latim de Clauser e o grego dos escólios intercalados. As fronteiras de capítulo (BORDAS) foram LIDAS À MÃO nos lemas latinos de Clauser («[XI, 2.]», «Et locutus est…», «etc.»);
o capítulo de cada lema segue a numeração da Vulgata/LXX (Lv 6,1-7 = NV 5,20-26; 6,8-30 = NV 6,1-23), convertida aqui. Procópio comenta Lv 14 (a purificação do leproso) ANTES de
Lv 13,47-59 (a lepra das roupas) e depois volta a Lv 14,33 ss. (a lepra da casa): por isso o capítulo 13 aparece em dois trechos e o 14 em dois. APROXIMADO: as fronteiras podem errar por um parágrafo.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
a0 = next(i for i in range(41900, 42000) if re.search(r'COMMENTAR\S*\s+IN\s+LEVITICUM', L[i]))
a1 = next(i for i in range(47300, 47600) if re.match(r'^\s*COMMENTAR\S*\s+IN\s+NUMEROS\.\s*$', L[i]))
assert (a0, a1) == (41944, 47448), (a0, a1)  # índices; nas linhas do grep/sed: 41945 e 47449
print('Levítico: linhas', a0, a1)

# (linha do OCR, capítulo NV que começa nela), lido à mão nos lemas de Clauser
BORDAS = [(a0, 1), (42434, 2), (42641, 3), (42691, 4), (42894, 5), (43152, 6), (43192, 7), (43328, 8), (43412, 9), (43532, 10), (43820, 11), (44002, 12),
          (44093, 13), (44437, 14), (44601, 13), (44630, 14), (44735, 15), (44772, 16), (44862, 17), (45075, 18), (45190, 19), (45888, 20), (46158, 21),
          (46235, 22), (46432, 23), (46623, 24), (46789, 25), (47125, 26), (47180, 27)]


def snap(l):
    """Recua até o começo do parágrafo (linha em branco antes), no máximo 10 linhas."""
    for k in range(l, max(l - 10, 0), -1):
        if not L[k - 1].strip():
            return k
    return l


BORDAS = [(a0 if i == 0 else l - 1, c) for i, (l, c) in enumerate(BORDAS)]  # BORDAS lidas em números de linha (1-based)
blocos = [(l, l2, c) for (l, c), (l2, _) in zip(BORDAS, BORDAS[1:] + [(a1, 0)])]

# âncoras de coluna (cabeçalhos «NNN COMMENTARII… NNN»)
anc = []
for i in range(a0, a1):
    if len(L[i]) < 60 and re.search(r'COMMENTAR|PROCOP', L[i]):
        nums = [int(x) for x in re.findall(r'\b(\d{3})\b', L[i]) if 691 <= int(x) <= 794]
        if nums:
            anc.append((i, max(nums)))


def linear(linha):
    return 691 + (linha - a0) / (a1 - a0) * (794 - 691)


mono, ult = [], 0
for i, nn in anc:
    if nn >= ult and abs(nn - linear(i)) <= 6:
        mono.append((i, nn))
        ult = nn
anc = [(a0, 692)] + mono + [(a1, 794)]


def col(linha):
    for (i0, n0), (i1, n1) in zip(anc, anc[1:]):
        if i0 <= linha <= i1 and i1 > i0:
            return n0 + (n1 - n0) * (linha - i0) / (i1 - i0)
    return linear(linha)


por = {}
for a, b, cap in blocos:
    por.setdefault(cap, []).append((a, b))
for a, b, cap in blocos:
    print(f'  Lv {cap}: linhas {a}-{b} (c. ~{int(col(a))}): ' + re.sub(r'\s+', ' ', ' '.join(L[a:a + 3]))[:100])

n_arq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in Leviticum (PG 87/1, 691–794): sem trecho atribuído a este capítulo.')
        continue
    trechos = por[cap]
    if len(trechos) == 1:
        a, b = trechos[0]
        txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip())
    else:
        txt = '\n\n'.join(f'**[trecho {k}: c. ~{int(col(x))}–{int(col(y))}]**\n\n' + re.sub(r'\n{3,}', '\n\n', '\n'.join(L[x:y]).strip()) for k, (x, y) in enumerate(trechos, 1))
    a, b = trechos[0][0], trechos[-1][1]
    campos = {
        'Autor': 'Procópio de Gaza (c. 465–528)',
        'Obra': 'Commentarii in Octateuchum: Commentarii in Leviticum',
        'Passagem': f'Lv {cap}; {len(trechos)} trecho(s) do OCR (fronteiras lidas à mão, aproximadas, ver Nota)' + ('; o de Lv 1 abre com o prólogo do livro todo' if cap == 1 else ''),
        'Edição': f'PG 87/1, c. ~{int(col(a))}–{int(col(b))} (estimadas; o comentário ao Levítico ocupa c. 691–794)',
        'Fonte': URL,
        'Cobre': 'APROXIMADO: o trecho do comentário entre as fronteiras de capítulo lidas à mão nos lemas; pode faltar ou sobrar meia página nas pontas',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('OCR do archive.org (' + OCR + '): grego (escólios) e latim (Clauser) intercalados; o latim sai legível, o grego com acentos e letras trocados. '
            'Procópio é catena (Orígenes, Cirilo, Teodoreto, Dídimo…): citar o autor original quando o trecho for o mesmo. '
            'As referências «[XI, 2.]» de Clauser seguem a numeração da Vulgata/LXX (6,1-7 = NV 5,20-26; 6,8-30 = NV 6,1-23). '
            'Lv 13 e 14 estão em dois trechos cada, porque Procópio trata a purificação do leproso (14,1-32) antes da lepra das roupas (13,47-59) e só depois da lepra da casa (14,33 ss.). '
            'Procópio comenta lema a lema e de modo seletivo: lacunas entre lemas são dele. Para o grego, comparar com o OCR «patrologiae_cursus_completus_gr_vol_087_1».')
    C.gravar(cap, 'procopio-commentarii-in-leviticum', 'Procópio de Gaza, Commentarii in Leviticum', campos, txt, nota)
    n_arq += 1
    print(f'Lv {cap:2d}: {len(trechos)} trecho(s), linhas {a}-{b}, c. ~{int(col(a))}–{int(col(b))}, {len(txt)//1024} KB')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
