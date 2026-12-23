"""Jó, grupo ori: Santo Efrém, o Sírio (atribuído), «In librum Iob Explanatio» (Assemani, Opera Syriaca et Latina, t. II, Roma 1740), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-ori-efrem.py

Fonte: OCR do archive.org (assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2; cache efrem2_djvu.txt), linhas ~6178-10489 (o comentário vai do título «IN LIBRUM JOB» até «IN ESAIAM PROPHETAM»).
O OCR traz o siríaco em colunas (lixo; cortado: só entram as linhas com >= 90% de letras latinas) e o latim de Assemani com o «s longo» lido como «f».
Fronteiras de capítulo: a lema de cada trecho (versículo citado, casado por 3-gramas com a Nova Vulgata, «f» = «s»), em sequência crescente (maior subsequência não decrescente); APROXIMADO.
Comentário literal, versículo a versículo, sobre o texto siríaco (Peshitta; que difere da LXX e do hebraico). Tratar como «atribuído»."""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2'
import urllib.parse as up
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 2_djvu.txt')
L = C.ler(C.baixar(OCR, 'efrem2_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(6100, 6250) if 'IN LIBRUM JOB' in L[i])
A1 = next(i for i in range(10300, 10600) if 'IN ESAIAM PROPHETAM' in L[i])


def latino(l):
    s = re.sub(r'\s', '', l)
    return bool(s) and sum(c.isascii() and c.isalpha() for c in s) / len(s) >= 0.9


keep = [(i + 1, L[i]) for i in range(A0, A1) if latino(L[i])]


def nrm(t):
    return [w.replace('f', 's') for w in C.norm(t)]


idx = {}
for cap, vs in C.vulgata().items():
    for v, t in vs.items():
        w = nrm(t)
        for i in range(len(w) - 1):
            idx.setdefault(tuple(w[i:i + 2]), set()).add((cap, v))
hits = []
for k in range(len(keep)):
    w = nrm(' '.join(l for _, l in keep[k:k + 3]))[:16]
    conta = {}
    for i in range(len(w) - 1):
        s = idx.get(tuple(w[i:i + 2]), ())
        if 0 < len(s) <= 3:
            for cv in s:
                conta[cv] = conta.get(cv, 0) + 1
    if conta:
        cv, n = max(conta.items(), key=lambda x: (x[1], -x[0][0]))
        if n >= 3:
            hits.append((keep[k][0], cv, n))
n = len(hits)
best, prv = [1] * n, [-1] * n
for i in range(n):
    for j in range(i):
        if hits[j][1] <= hits[i][1] and best[j] + 1 > best[i]:
            best[i], prv[i] = best[j] + 1, j
i = max(range(n), key=lambda x: best[x]) if n else -1
seq = []
while i >= 0:
    seq.append(hits[i]); i = prv[i]
seq.reverse()
primeira = {}
for ln, (c, v), _ in seq:
    primeira.setdefault(c, (ln, v))
print('hits', n, 'sequência', len(seq), 'capítulos com lema:', sorted(primeira))
# âncoras: capítulo -> linha do OCR (o lema abre o trecho; recua um pouco). Entre âncoras o trecho serve a todos os capítulos do intervalo.
ANC = {1: A0 + 2}
for c, (ln, v) in sorted(primeira.items()):
    if c > 1:
        ANC[c] = ln - 6
cs = sorted(ANC)
FAIXAS, COBRE = {}, {}
for k, c in enumerate(cs):
    a = ANC[c]
    b = ANC[cs[k + 1]] if k + 1 < len(cs) else A1 + 1
    ate = cs[k + 1] - 1 if k + 1 < len(cs) else 42
    for cap in range(c, ate + 1):
        FAIXAS[cap] = (a, b)
        COBRE[cap] = (c, ate)
n_arq = 0
for cap in C.CAPS:
    a, b = FAIXAS[cap]
    c0, c1 = COBRE[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(l for ln, l in keep if a <= ln < b)).strip()
    junto = f' Este trecho cobre juntos os caps. {c0}–{c1}: sem fronteira segura entre eles (só o começo do trecho foi ancorado em Jó {c0}).' if c1 > c0 else ''
    campos = {'Autor': 'Santo Efrém, o Sírio (atribuído; †373)', 'Obra': 'In librum Iob Explanatio, na tradução latina de Assemani', 'Passagem': f'Jó {cap}' + (f' (trecho dos caps. {c0}–{c1})' if c1 > c0 else ''),
              'Edição': 'Assemani, Opera Syriaca et Latina II, Roma 1740 (páginas a conferir; o OCR traz o siríaco em colunas, aqui cortado)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': ('o trecho que começa neste capítulo' + (f' e vai até o cap. {c1}' if c1 > c0 else '') + ' (fronteiras por lema da Vulgata; aproximado, ± algumas dezenas de linhas)'), 'Oriental': 'sim', 'Língua': 'la'}
    nota = ('OCR do archive.org: latim de Assemani com o s longo lido como «f» («fortitione»); o siríaco em colunas foi cortado por filtro de letras latinas, e pode ter sobrado ruído '
            'ou faltado uma linha. O comentário (literal, sobre o texto da Peshitta, que difere do hebraico e da LXX; o latim de Assemani raramente coincide com a Vulgata, por isso só '
            'poucos lemas foram achados) é atribuído a Efrém, não é seu em todos os trechos.' + junto)
    C.gravar(cap, 'efrem-in-iob', 'Santo Efrém (atribuído), In librum Iob Explanatio', campos, corpo, nota)
    n_arq += 1
print(n_arq, 'arquivos; âncoras', {c: ANC[c] for c in cs})
C.gravar_extras('ori-efrem')
C.finalizar()
G.registrar('jo-ori-efrem', 'Efrém (atribuído), In librum Iob Explanatio (Assemani 1740)', list(FAIXAS), n_arq, f'OCR; só {len(primeira)} lemas ancoram; trechos cobrem vários capítulos', grupo='ori')
