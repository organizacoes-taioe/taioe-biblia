"""Santo Efrém, o Sírio, «Explanatio in Exodum» (Assemani, Opera Syriaca et Latina, t. I, Roma 1737; no volume, «IN EXODUM», pp. ~195–?), por capítulo do Êxodo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-orientais-efrem.py

Usa o OCR do archive.org «assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1» (mesmo volume de Gênesis, Números e Josué; cache efrem_djvu.txt, copiado de josue/):
https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1. O Êxodo vai da linha 37184 («IN EXODUM … CAP. I. Exodum dicimus, haec narrantur…»,
com um sumário do livro todo) até 44611 (antes do «IN LEVITICUM»). O OCR traz o siríaco em colunas (lixo; cortado aqui) e o latim com o «s longo» (ſ lido como «f»), que
o script normaliza só para achar as palavras-chave. Não há numeração de versículos no latim e as marcas «CAP. N.» vêm da coluna siríaca (não valem). Por isso: unidades de
~700 caracteres de latim; cada uma ao capítulo que mais bate pelas palavras-chave (KW_LAT + EXTRA, ordem do livro preservada, programação dinâmica) e, onde o latim
nomeia o episódio, por fronteiras lidas à mão (BORDAS): **aproximado**. Efrém é o autor do comentário ao Êxodo (autêntico, em siríaco, tradução latina de Assemani).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C
import urllib.parse as up

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
L = C.ler(C.baixar(OCR, 'efrem_djvu.txt', minimo=100000)).split('\n')
a0 = next(i for i in range(37000, 37400) if 'IN EXODUM' in L[i])
a1 = next(i for i in range(44000, 45000) if re.search(r'IN\s*LEVITICUM', L[i]))
print('Êxodo: linhas', a0, a1)

# Fronteiras (linha do OCR → capítulo que começa nela), lidas à mão no latim por palavras-chave de episódios (a cesta/Nilo 37791, a sarça 38405, «CAP. IV» e a vara 38688,
# a palha 39130, as rãs 39516, o granizo 39862, os gafanhotos 40135, o cordeiro 40311, o mar 41056, o maná 41491, a fonte 41741, Amalec 41759, Jetro 41881, as asas de águia 42123 …).
# O trecho final (a partir de 43325: «Altare de terra» = Êx 20,24, a arca, a tenda, as vestes, as ofertas, a bacia de bronze, o incenso, a nuvem sobre a tenda) é a legislação do
# santuário de Êx 25–31 e 40, que Efrém trata depois do bezerro e de Êx 33 (a ordem do livro recomeça): por isso o DP roda em dois trechos.
BORDAS = [(a0, 1), (37780, 2), (38400, 3), (38675, 4), (39085, 5), (39190, 6), (39395, 7), (39495, 8), (39825, 9), (40010, 10), (40270, 11), (40305, 12), (40655, 13), (40715, 14),
          (41058, 15), (41465, 16), (41720, 17), (41830, 18), (42118, 19), (42150, 20), (42175, 21), (42235, 22), (42268, 23), (42454, 24), (42536, 25), (42636, 32), (43205, 33),
          (43325, 20), (43344, 25), (43604, 26), (43654, 27), (43664, 28), (44003, 29), (44318, 30), (44415, 34), (44424, 40), (a1, 41)]
RESET = 43325  # a ordem do capítulo recomeça aqui
EXTRA = {}


def latim(l):
    letras = sum(c.isalpha() for c in l)
    return bool(letras) and sum(c.isascii() and c.isalpha() for c in l) / letras >= 0.8


# o sumário do início (até a linha onde acaba o «Argumentum») não é comentário: guardado à parte
linhas = [(i, l) for i, l in enumerate(L[a0:a1], start=a0) if (not l.strip()) or latim(l)]
cortes = {b for b, _ in BORDAS}
unid, ini, acum, buf = [], None, 0, []
for i, l in linhas:
    if i in cortes and buf:
        unid.append((ini, i, '\n'.join(buf)))
        ini, acum, buf = None, 0, []
    if ini is None:
        ini = i
    buf.append(l)
    acum += len(l) + 1
    if acum >= 700 and not l.strip():
        unid.append((ini, i + 1, '\n'.join(buf)))
        ini, acum, buf = None, 0, []
if buf:
    unid.append((ini if ini is not None else a1 - 1, a1, '\n'.join(buf)))

N = 40
nk = {c: [C.norm_lat(k, True) for k in C.KW_LAT.get(c, []) + EXTRA.get(c, [])] for c in range(1, N + 1)}
S = []
for a, b, t in unid:
    nt = C.norm_lat(t, True)
    S.append([sum(min(nt.count(k), 4) for k in nk.get(c, [])) for c in range(1, N + 1)])


def piso_teto(a):
    piso = max((c, l) for l, c in BORDAS if l <= a)[0] if False else [c for l, c in BORDAS if l <= a][-1]
    seg = [c for l, c in BORDAS if l > a]
    return piso, ((seg[0] - 1 if seg[0] > piso else piso) if seg else N)


NEG = -10 ** 9
for k, (a, b, t) in enumerate(unid):
    piso, teto = piso_teto(a)
    for c in range(N):
        if not (piso <= c + 1 <= teto):
            S[k][c] = NEG // 4
n = len(S)
cap_de = [0] * n


def dp_trecho(i0, i1):
    m = i1 - i0
    dp = [[NEG] * N for _ in range(m)]
    bp = [[0] * N for _ in range(m)]
    for c in range(N):
        dp[0][c] = S[i0][c]
    for b in range(1, m):
        melhor, arg = NEG, 0
        for c in range(N):
            if dp[b - 1][c] > melhor:
                melhor, arg = dp[b - 1][c], c
            dp[b][c] = melhor + S[i0 + b][c]
            bp[b][c] = arg
    c = max(range(N), key=lambda x: dp[m - 1][x])
    for b in range(m - 1, -1, -1):
        cap_de[i0 + b] = c + 1
        c = bp[b][c]


corte = next((k for k, (a, b, t) in enumerate(unid) if a >= RESET), n)
dp_trecho(0, corte)
if corte < n:
    dp_trecho(corte, n)

ant = 0
for (a, b, t), cap in zip(unid, cap_de):
    if cap != ant:
        print(f'  Êx {cap}: linha {a}: ' + re.sub(r'\s+', ' ', t)[:100])
        ant = cap

por = {}
for (a, b, t), cap in zip(unid, cap_de):
    por.setdefault(cap, []).append((a, b, t))


def pag(i):  # 195 na linha ~37260 (cabeçalho do volume); ~150 linhas por página, estimativa grosseira
    return int(195 + (i - 37260) / 150)


n_arq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, 'orientais-efrem', 'Efrém, Explanatio in Exodum (Assemani I): nenhuma unidade atribuída a este capítulo.')
        continue
    trechos = por[cap]
    a, b = min(x[0] for x in trechos), max(x[1] for x in trechos)
    trechos = sorted(trechos)
    txt = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(t.strip() for _, _, t in trechos))
    campos = {
        'Autor': 'Santo Efrém, o Sírio (c. 306–373)',
        'Obra': 'Explanatio in Exodum (comentário ao Êxodo, em siríaco, com tradução latina de Assemani)',
        'Passagem': f'Êx {cap}; {len(trechos)} unidade(s) de ~700 caracteres do OCR (atribuição aproximada, ver Nota); páginas ~{pag(a)}–{pag(b)}',
        'Edição': f'Assemani, Opera Syriaca et Latina I, Roma 1737, pp. ~{pag(a)}–{pag(b)} (estimadas)',
        'Fonte': URL,
        'Cobre': 'APROXIMADO: as unidades de texto latino atribuídas a este capítulo; o siríaco do OCR (ilegível) foi cortado',
        'Oriental': 'sim',
        'Língua': 'lat',
    }
    nota = ('OCR do archive.org com o «s longo» (f no lugar de s) e o siríaco em lixo, que o script cortou. O latim de Assemani resume o texto (sem numeração de versículos); '
            'capítulo atribuído por palavras-chave e fronteiras lidas à mão, em ordem (as marcas «CAP. N.» do OCR vêm da coluna siríaca e não valem): aproximado; '
            'conferir o limite na imagem da página (a mesma do volume usado em Gênesis e Números). O arquivo de Êx 1 abre com o sumário (argumentum) do livro inteiro, que serve a todos os capítulos. '
            'Efrém trata Êx 20–23 e 25–31 em dois lugares (leis dadas antes do bezerro, legislação do santuário depois de Êx 33): por isso alguns arquivos juntam trechos distantes.')
    C.gravar(cap, 'efrem-explanatio-in-exodum', 'Santo Efrém, Explanatio in Exodum', campos, txt, nota)
    n_arq += 1
    print(f'Êx {cap:2d}: {len(trechos)} unid., linhas {a}-{b}, pp. ~{pag(a)}–{pag(b)}, {len(txt)//1024 or 1} KB')
print(n_arq, 'arquivos;', 'unidades:', n)
C.gravar_extras('orientais-efrem')
C.finalizar()
