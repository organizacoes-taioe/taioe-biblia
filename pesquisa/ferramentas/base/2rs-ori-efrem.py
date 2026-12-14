"""Santo Efrém, o Sírio (atribuído), «In secundum librum Regnorum, qui et quartus Regum, Explanatio» = II Reis (Assemani, Opera Syriaca et Latina, t. I, Roma 1737), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2rs-ori-efrem.py

Mesmo OCR do archive.org dos scripts de 1 e 2 Samuel e 1 Reis (assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1; cache efrem_djvu.txt, achado em cache/1samuel). A explicação a IV Reg. vai do título
«IN SECUNDUM LIBRUM REGNORUM, QUI ET QUARTUS REGUM» (linha 97073 do OCR) até o fim do tomo (linha ~106232, «TOMI PRIMI SYRIACI»). O OCR traz o siríaco (lixo, cortado: só entram linhas
com >= 90% de letras latinas) e o latim de Assemani, com o «s longo» («f» = «s»). Fronteiras: o lema de cada trecho (versículo citado no começo, casado por 3-gramas com a Nova Vulgata) dá o capítulo
por sequência crescente (maior subsequência não decrescente); nos vãos sem lema, as palavras-chave (C.atribuir_dp). APROXIMADO. Comentário por versículos (lema + sentido literal + «Allegoria»); «atribuído».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_gregos as G, _2reis_comum as C

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
import urllib.parse as up
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
L = C.ler(G.garantir(OCR, 'efrem_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(97000, 97100) if 'SANCTI PATRIS NOSTRI' in L[i]) + 1
A1 = next(i for i in range(106100, len(L)) if 'TOMI PRIMI SYRIACI' in L[i]) + 1
print('explicação: linhas', A0 + 1, '-', A1)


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
        for i in range(len(w) - 2):
            idx.setdefault(tuple(w[i:i + 3]), set()).add((cap, v))
hits = []
for k in range(len(keep)):
    w = nrm(' '.join(l for _, l in keep[k:k + 4]))[:14]
    conta = {}
    for i in range(len(w) - 2):
        s = idx.get(tuple(w[i:i + 3]), ())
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
i = max(range(n), key=lambda x: best[x])
seq = []
while i >= 0:
    seq.append(hits[i])
    i = prv[i]
seq.reverse()
primeira = {}
for ln, (c, v), _ in seq:
    primeira.setdefault(c, (ln, v))
print('capítulos com lema:', sorted(primeira))
INICIO = {}
for c, (ln, v) in primeira.items():
    INICIO[c] = ln - (40 if v >= 3 else 0)
INICIO[1] = A0 + 2  # o título
MAO = {10: 101440, 12: 102100, 13: 102988, 14: 102996, 15: 103368, 19: 104486, 20: 105170, 22: 105800}  # acertos lidos à mão (capítulo: linha do OCR): 10 «Erant autem Achab septuaginta filii» (10,1); 12 antes de «Rex Joas Jojadam» (12,7); 13 «anno … Joas filii Ochoziae regnavit Joachaz» (13,1); 14 «regnavit Amasias» (14,1); 15 «anno vigesimo septimo Jeroboam … Azarias» (15,1); 19 «Quum audisset Ezechias» (19,1); 20 «In tempore illo aegrotavit Ezechias» (20,1); 22 «Holdam prophetidem» (22,14) e arredores


def chunks_entre(a, b):
    ks = [(ln, l) for ln, l in keep if a <= ln < b]
    return [ks[i:i + 14] for i in range(0, len(ks), 14)]


cs = sorted(INICIO)
fim_texto = A1
for k, c in enumerate(cs):
    c2 = cs[k + 1] if k + 1 < len(cs) else None
    if c2 is None and c < 25:
        c2 = 26  # vão final
    if c2 is not None and c2 - c > 1:
        a = INICIO[c]
        b = INICIO[c2] if c2 in INICIO else fim_texto
        ch = chunks_entre(a, b)
        sub = {x: C.KW_LAT[x] for x in range(c, min(c2 - 1, 25) + 1)}
        caps = C.atribuir_dp(['\n'.join(l for _, l in x) for x in ch], longo_s=True, kw=sub, primeiro=c)
        for x, cc in zip(ch, caps):
            if cc != c and cc not in INICIO and x[0][0] > INICIO[c]:
                INICIO[cc] = x[0][0]
INICIO.update(MAO)
cs = sorted(INICIO)
print('inícios (linha do OCR):', {c: INICIO[c] for c in cs})
FAIXAS = {}
for k, c in enumerate(cs):
    FAIXAS[c] = (INICIO[c], INICIO[cs[k + 1]] if k + 1 < len(cs) else fim_texto)

n_arq = 0
for cap in C.CAPS:
    if cap not in FAIXAS:
        C.ausente(cap, 'ori-efrem', 'Efrém (atribuído), In secundum librum Regnorum (IV Reg.) Explanatio (Assemani): não achei trecho atribuível a este capítulo' + ' (a explicação pula do capítulo anterior ao seguinte)' + '.')
        continue
    a, b = FAIXAS[cap]
    corpo = '\n'.join(l for ln, l in keep if a <= ln < b)
    corpo = re.sub(r'\n{3,}', '\n\n', corpo).strip()
    campos = {'Autor': 'Santo Efrém, o Sírio (atribuído; †373)', 'Obra': 'In secundum librum Regnorum (qui et quartus Regum) Explanatio, na tradução latina de Assemani', 'Passagem': f'2 Rs {cap}',
              'Edição': 'Assemani, Opera Syriaca et Latina I, Roma 1737 (páginas a conferir; o OCR traz o siríaco em colunas, aqui cortado)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'o trecho atribuído a este capítulo (fronteiras por lema da Vulgata e palavras-chave; aproximado, ± algumas dezenas de linhas)', 'Oriental': 'sim', 'Língua': 'la'}
    nota = ('OCR do archive.org: latim de Assemani com o s longo lido como «f» («fortitione»); o siríaco em colunas (lixo no OCR) foi cortado por filtro de letras latinas, e pode ter sobrado '
            'ruído ou faltado uma linha. O comentário (lema + sentido literal + «Allegoria») é atribuído a Efrém, não é seu em todos os trechos.')
    C.gravar(cap, 'efrem-in-regum-iv', 'Santo Efrém (atribuído), In secundum librum Regnorum (IV Reg.) Explanatio', campos, corpo, nota)
    n_arq += 1
    print(f'2 Rs {cap:2d}: linhas {a}-{b}  {len(corpo)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('ori-efrem')
C.finalizar()
