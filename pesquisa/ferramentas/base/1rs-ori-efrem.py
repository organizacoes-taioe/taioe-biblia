"""Santo Efrém, o Sírio (atribuído), «In primum Regnorum, qui et tertius Regum, Explanatio» = I Reis (Assemani, Opera Syriaca et Latina, t. I, Roma 1737), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-ori-efrem.py

Mesmo OCR do archive.org dos scripts de 1 e 2 Samuel (assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1; cache efrem_djvu.txt, achado em cache/1samuel). A explicação a I Reis vai do título
«IN PRIMUM REGNORUM, QUI ET TERTIUS REGUM» (linha 83076 do OCR) até a linha ~97069 (antes de «IN SECUNDUM LIBRUM … QUARTUS REGUM» = II Reis). O OCR traz o siríaco (lixo, cortado: só entram linhas
com >= 90% de letras latinas) e o latim de Assemani, com o «s longo» («f» = «s»). Fronteiras: o lema de cada trecho (versículo citado no começo, casado por 3-gramas com a Nova Vulgata) dá o capítulo
por sequência crescente (maior subsequência não decrescente); nos vãos sem lema, as palavras-chave (C.atribuir_dp). APROXIMADO. Comentário por versículos (lema + sentido literal + «Allegoria»); «atribuído».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
import urllib.parse as up
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
L = C.ler(C.baixar(OCR, 'efrem_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(83000, 83100) if 'SANCTI PATRIS NOSTRI' in L[i]) + 1
A1 = next(i for i in range(96900, 97200) if 'SANCTI PATRIS NOSTRI' in L[i]) + 1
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
MAO = {6: 86378, 8: 87185, 7: 86770, 9: 87612, 10: 87658, 11: 88328, 12: 88652}  # acertos lidos à mão (capítulo: linha do OCR): 6 «Actum est ergo quadringentesimo» (6,1); 7 «Columnae duae» (7,15); 9 «Et apparuit Dominus secundo»; 10 «Regina Saba»; 11 «Rex Salomon adamavit mulieres»; 12 «Venit Roboam in Sichem»  # acertos lidos à mão (capítulo: linha do OCR): 7 = «Numquid tu aedificabis…» (Natã e o templo); 3 = «Natique sunt David in Hebron filii» (1 Rs 3,2); 16 = Mefiboset e Siba, Semei (1 Rs 16,4 ss.)


def chunks_entre(a, b):
    ks = [(ln, l) for ln, l in keep if a <= ln < b]
    return [ks[i:i + 14] for i in range(0, len(ks), 14)]


cs = sorted(INICIO)
fim_texto = A1
for k, c in enumerate(cs):
    c2 = cs[k + 1] if k + 1 < len(cs) else None
    if c2 is None and c < 22:
        c2 = 23  # vão final
    if c2 is not None and c2 - c > 1:
        a = INICIO[c]
        b = INICIO[c2] if c2 in INICIO else fim_texto
        ch = chunks_entre(a, b)
        sub = {x: C.KW_LAT[x] for x in range(c, min(c2 - 1, 22) + 1)}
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
        C.ausente(cap, 'ori-efrem', 'Efrém (atribuído), In primum Regnorum (III Reg.) Explanatio (Assemani): não achei trecho atribuível a este capítulo' + ' (a explicação pula do capítulo anterior ao seguinte)' + '.')
        continue
    a, b = FAIXAS[cap]
    corpo = '\n'.join(l for ln, l in keep if a <= ln < b)
    corpo = re.sub(r'\n{3,}', '\n\n', corpo).strip()
    campos = {'Autor': 'Santo Efrém, o Sírio (atribuído; †373)', 'Obra': 'In primum Regnorum (qui et tertius Regum) Explanatio, na tradução latina de Assemani', 'Passagem': f'1 Rs {cap}',
              'Edição': 'Assemani, Opera Syriaca et Latina I, Roma 1737 (páginas a conferir; o OCR traz o siríaco em colunas, aqui cortado)', 'Fonte': URL + ' (OCR: ' + OCR + ')',
              'Cobre': 'o trecho atribuído a este capítulo (fronteiras por lema da Vulgata e palavras-chave; aproximado, ± algumas dezenas de linhas)', 'Oriental': 'sim', 'Língua': 'la'}
    nota = ('OCR do archive.org: latim de Assemani com o s longo lido como «f» («fortitione»); o siríaco em colunas (lixo no OCR) foi cortado por filtro de letras latinas, e pode ter sobrado '
            'ruído ou faltado uma linha. O comentário (lema + sentido literal + «Allegoria») é atribuído a Efrém, não é seu em todos os trechos.')
    C.gravar(cap, 'efrem-in-regum-iii', 'Santo Efrém (atribuído), In primum Regnorum (III Reg.) Explanatio', campos, corpo, nota)
    n_arq += 1
    print(f'1 Rs {cap:2d}: linhas {a}-{b}  {len(corpo)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('ori-efrem')
C.finalizar()
