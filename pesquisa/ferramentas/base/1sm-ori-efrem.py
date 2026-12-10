"""Santo Efrém, o Sírio (atribuído), «In Samuelem (qui et primus liber Regnorum) Explanatio» (Assemani, Opera Syriaca et Latina, t. I, Roma 1737), por capítulo de I Samuel (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-ori-efrem.py

OCR do archive.org «assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1» (o mesmo de Juízes: cache efrem_djvu.txt, 2 MB, copiado de cache/juizes; fica):
https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 . A explicação a I Samuel vai do título «IN SAMUELEM … EXPLANATIO» (linha ~63000 do OCR) até a
linha ~74126 (antes de «IN SECUNDUM … REGUM»). O OCR traz o siríaco (lixo, cortado aqui: só entram linhas com ≥ 90% de letras latinas) e o latim de Assemani, com o «s longo» (ſ lido como «f»).
Fronteiras de capítulo: a LEMA de cada trecho (versículo citado no começo, casado por 3-gramas com a Nova Vulgata, «f» = «s» dos dois lados) dá o capítulo por sequência crescente
(maior subsequência não decrescente); nos capítulos sem lema achado (11, 13, 19, 20, 27) as fronteiras vêm das palavras-chave (C.atribuir_dp) dentro do vão entre dois capítulos
datados. APROXIMADO: as pontas podem errar algumas dezenas de linhas (o capítulo começa até ~40 linhas antes da primeira lema achada).
O comentário termina em 1 Sm 28 (a pitonisa); a conclusão (linha ~73735 em diante) fala da morte de Saul e de seus filhos e vai ao cap. 31; 1 Sm 29 e 30 não têm comentário. Acertos à mão: 11, 12, 20, 21, 31. É um comentário por versículos (lema + explicação literal + «Allegoria»: Cristo e a Igreja). Efrém não escreveu este comentário autêntico em todo o texto: tratar como «atribuído».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
import urllib.parse as up
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
L = C.ler(C.baixar(OCR, 'efrem_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(62900, 63100) if 'SANCTI PATRIS NOSTRI' in L[i]) + 1
A1 = next(i for i in range(73000, 74400) if 'SANCTI PATRIS NOSTRI' in L[i]) + 1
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


def chunks_entre(a, b):
    ks = [(ln, l) for ln, l in keep if a <= ln < b]
    return [ks[i:i + 14] for i in range(0, len(ks), 14)]


cs = sorted(INICIO)
fim_texto = A1
for k, c in enumerate(cs):
    c2 = cs[k + 1] if k + 1 < len(cs) else None
    if c2 is None and c < 31:
        c2 = 32  # vão final
    if c2 is not None and c2 - c > 1:
        a = INICIO[c]
        b = INICIO[c2] if c2 in INICIO else fim_texto
        ch = chunks_entre(a, b)
        sub = {x: C.KW_LAT[x] for x in range(c, min(c2, 32))}
        # chunks do capítulo c até c2 (exclusive): no vão final (c2=32), até 31
        sub = {x: C.KW_LAT[x] for x in range(c, min(c2 - 1, 31) + 1)} if c2 != 32 else {x: C.KW_LAT[x] for x in range(c, 32)}
        caps = C.atribuir_dp(['\n'.join(l for _, l in x) for x in ch], longo_s=True, kw=sub, primeiro=c)
        for x, cc in zip(ch, caps):
            if cc != c and cc not in INICIO and x[0][0] > INICIO[c]:
                INICIO[cc] = x[0][0]
# acertos lidos à mão no latim (lemas ausentes no OCR): 11 = Naás/Amonitas, 12 = Samuel renuncia, 20 = Jônatas e Davi, 21 = Nobe/Aimelec; 31 = a conclusão do comentário (a morte de Saul e dos filhos)
INICIO.update({11: 67245, 12: 67330, 20: 70900, 21: 70945, 31: 73735})
for c in (29, 30):
    INICIO.pop(c, None)
cs = sorted(INICIO)
print('inícios (linha do OCR):', {c: INICIO[c] for c in cs})
FAIXAS = {}
for k, c in enumerate(cs):
    FAIXAS[c] = (INICIO[c], INICIO[cs[k + 1]] if k + 1 < len(cs) else fim_texto)

n_arq = 0
for cap in C.CAPS:
    if cap not in FAIXAS:
        C.ausente(cap, 'ori-efrem', 'Efrém (atribuído), In Samuelem Explanatio (Assemani): não achei trecho atribuível a este capítulo' + (' (o comentário termina em 1 Sm 28, com a conclusão sobre a morte de Saul)' if cap in (29, 30) else ' (a explicação pula do capítulo anterior ao seguinte)') + '.')
        continue
    a, b = FAIXAS[cap]
    corpo = '\n'.join(l for ln, l in keep if a <= ln < b)
    corpo = re.sub(r'\n{3,}', '\n\n', corpo).strip()
    campos = {'Autor': 'Santo Efrém, o Sírio (atribuído; †373)', 'Obra': 'In Samuelem (qui et primus liber Regnorum) Explanatio, na tradução latina de Assemani', 'Passagem': f'1 Sm {cap}',
              'Edição': 'Assemani, Opera Syriaca et Latina I, Roma 1737 (páginas a conferir; o OCR traz o siríaco em colunas, aqui cortado)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'o trecho atribuído a este capítulo (fronteiras por lema da Vulgata e palavras-chave; aproximado, ± algumas dezenas de linhas)', 'Oriental': 'sim', 'Língua': 'la'}
    nota = ('OCR do archive.org: latim de Assemani com o s longo lido como «f» («fortitione»); o siríaco em colunas (lixo no OCR) foi cortado por filtro de letras latinas, e pode ter sobrado '
            'ruído ou faltado uma linha. O comentário (lema + sentido literal + «Allegoria») é atribuído a Efrém, não é seu em todos os trechos.')
    if cap == 31:
        campos['Cobre'] = 'só a conclusão do comentário (a morte de Saul e dos filhos, 1 Sm 31); o comentário a I Samuel termina em 1 Sm 28'
    C.gravar(cap, 'efrem-in-samuelem', 'Santo Efrém (atribuído), In Samuelem Explanatio', campos, corpo, nota)
    n_arq += 1
    print(f'1 Sm {cap:2d}: linhas {a}-{b}  {len(corpo)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('ori-efrem')
C.finalizar()
