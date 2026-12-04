"""Procópio de Gaza, Commentarii in Octateuchum: Commentarii in Exodum (PG 87/1, 509–692), por capítulo do Êxodo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-gregos-procopio.py

Mesmo OCR de Josué/Números (archive.org «patrologiaecurs267unkngoog», _djvu.txt; cache/exodo/proc_lat_djvu.txt, copiado de josue/). O comentário ao Êxodo vai da
linha «COMMENTARII IN EXODUM / CAP. I.» (c. 513, ~33363) ao fim, antes do «COMMENTARII IN LEVITICUM» (c. 693–694, ~41945). Catena (Orígenes, Cirilo, Teodoreto…),
grego e latim de Clauser intercalados. Sem título de capítulo: unidades de ~1500 caracteres, cada uma ao capítulo que mais bate, em ordem (o capítulo
FRONTEIRAS LIDAS À MÃO (BORDAS) nos lemas latinos de Clauser; as funções de pontuação abaixo ficaram só como apoio (numeração
convertida para a NV; Êx 35–40 da LXX em outra ordem), (c) as referências «[XXXIV, 33.]» que Clauser põe nos lemas latinos (LXX/Vulgata → NV; peso 25).
APROXIMADO: as fronteiras podem errar por uma unidade.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C
import _exodo_gregos as G

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
a0 = next(i for i in range(30000, 36000) if re.match(r'^\s*COMMENTAR\S*\s+IN\s+EXODUM', L[i]) and any('CAP. I' in L[j] for j in range(i, i + 6)))
a1 = next(i for i in range(a0 + 6000, a0 + 10000) if re.search(r'COMMENTAR\S*\s+IN\s+LEVITICUM', L[i]))
a1 = a1 - 1
assert (a0, a1) == (33362, 41943), (a0, a1)
print('Êxodo: linhas', a0, a1)

# Fronteiras de capítulo lidas à mão nos lemas de Clauser («[XXVI, 1.]», «Et facies altare…») e nos assuntos: (linha do OCR, capítulo NV que começa nela).
# Não é monotônico: Procópio comenta Êx 25 → 27 (altar) → 30 (incenso) → 26 (tenda) → 27 (óleo da lâmpada) → 28…; e Êx 35–39 não têm comentário próprio
# (a LXX os põe noutra ordem; o último lema, «Et consummavit Moyses», é Êx 40,33). Antes de Êx 9 não há referências «[N, v.]» nos lemas: lido pelos lemas latinos.
BORDAS = [(a0, 1), (33752, 2), (33916, 3), (34286, 4), (34745, 5), (34795, 6), (34895, 7), (35100, 8), (35587, 9), (35696, 10), (35722, 11), (35862, 12),
          (36508, 13), (36655, 14), (36755, 15), (36975, 16), (37168, 17), (37468, 18), (37591, 19), (37684, 20), (38147, 21), (38365, 22), (38462, 23),
          (38836, 24), (39050, 25), (39236, 27), (39265, 30), (39390, 26), (39836, 27), (39880, 28), (40090, 29), (40200, 30), (40480, 31), (40500, 32),
          (40770, 33), (41660, 34), (41925, 40)]
blocos, cap_de = [], []
for (l, c), (l2, _) in zip(BORDAS, BORDAS[1:] + [(a1, 0)]):
    blocos.append((l, l2))
    cap_de.append(c)
n = len(blocos)

# âncoras de coluna (cabeçalhos «513», «629 COMMENTARII… 630»)
anc = []
for i in range(a0, a1):
    if len(L[i]) < 45:
        nums = [int(x) for x in re.findall(r'\b(\d{3})\b', L[i]) if 513 <= int(x) <= 692]
        if nums:
            anc.append((i, max(nums)))


def linear(linha):
    return 513 + (linha - a0) / (a1 - a0) * (692 - 513)


mono, ult = [], 0
for i, nn in anc:
    if nn >= ult and abs(nn - linear(i)) <= 8:
        mono.append((i, nn))
        ult = nn
anc = [(a0, 513)] + mono + [(a1, 692)]


def col(linha):
    for (i0, n0), (i1, n1) in zip(anc, anc[1:]):
        if i0 <= linha <= i1 and i1 > i0:
            return n0 + (n1 - n0) * (linha - i0) / (i1 - i0)
    return linear(linha)


por = {}
for (a, b), cap in zip(blocos, cap_de):
    por.setdefault(cap, []).append((a, b))

# transições para conferência
ant = 0
for (a, b), cap in zip(blocos, cap_de):
    if cap != ant:
        print(f'  Êx {cap}: linha {a} (c. ~{int(col(a))}): ' + re.sub(r'\s+', ' ', ' '.join(L[a:a + 4]))[:110])
        ant = cap

n_arq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza, Commentarii in Exodum (PG 87/1, 513–692): sem unidade atribuída a este capítulo pela heurística (comentário seletivo).')
        continue
    trechos = por[cap]
    a, b = trechos[0][0], trechos[-1][1]
    if len(trechos) == 1:
        txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip())
    else:
        txt = '\n\n'.join(f'**[trecho {k}: c. ~{int(col(x))}–{int(col(y))}]**\n\n' + re.sub(r'\n{3,}', '\n\n', '\n'.join(L[x:y]).strip()) for k, (x, y) in enumerate(trechos, 1))
    campos = {
        'Autor': 'Procópio de Gaza (c. 465–528)',
        'Obra': 'Commentarii in Octateuchum: Commentarii in Exodum',
        'Passagem': f'Êx {cap}; {len(trechos)} trecho(s) do OCR (fronteiras lidas à mão, aproximadas, ver Nota)',
        'Edição': f'PG 87/1, c. ~{int(col(a))}–{int(col(b))} (estimadas; o comentário ao Êxodo ocupa c. 513–692)',
        'Fonte': URL,
        'Cobre': 'APROXIMADO: o trecho do comentário entre as fronteiras de capítulo lidas à mão nos lemas; pode faltar ou sobrar meia página nas pontas',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('OCR do archive.org (' + OCR + '): grego (escólios) e latim (Clauser) intercalados; o latim sai legível, o grego com acentos e letras '
            'trocados. Procópio é catena (Orígenes, Cirilo, Teodoreto, Nissa…): citar o autor original quando o trecho for o mesmo. Divisão por capítulo '
            'heurística (palavras-chave, 4-gramas da LXX e as referências «[XX, 15.]» de Clauser, em ordem): conferir os limites. '
            'As referências de Clauser seguem a numeração da Vulgata/LXX (7,26 = NV 7,26-29 como 8,1; 21,37 = NV 22,1…). Para ler o grego, comparar com o OCR '
            '«patrologiae_cursus_completus_gr_vol_087_1».')
    C.gravar(cap, 'procopio-commentarii-in-exodum', 'Procópio de Gaza, Commentarii in Exodum', campos, txt, nota)
    n_arq += 1
    print(f'Êx {cap:2d}: {len(trechos)} trecho(s), linhas {a}-{b}, c. ~{int(col(a))}–{int(col(b))}, {len(txt)//1024} KB')
print(n_arq, 'arquivos;', 'blocos:', n, 'linhas', a0, a1)
print('capítulos sem bloco:', [c for c in C.CAPS if c not in por])
C.gravar_extras('gregos-procopio')
C.finalizar()
