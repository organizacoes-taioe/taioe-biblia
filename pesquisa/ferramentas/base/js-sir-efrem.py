"""Santo Efrém, o Sírio (atribuído), «In librum Josue Explanatio» (Assemani, Opera Syriaca et Latina, t. I, Roma 1737, pp. ~290–310), por capítulo de Josué (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-sir-efrem.py

Baixa UMA vez (e deixa em cache, 2 MB) o OCR do archive.org «assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1» (o mesmo volume de Números; só o _djvu.txt):
https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 e grava josue/<ccc>/base/efrem-in-iosue.md.
O volume traz o siríaco em colunas (o OCR do siríaco é lixo e é cortado aqui) e o latim, com o «s longo» (ſ lido como «f»: «fortitione»), que o script
normaliza só para achar as palavras-chave, deixando o texto como saiu. A explicação a Josué vai de «CAP. I.» (linha ~55224 do OCR; vem logo depois do fim de
Deuteronômio, cujo OCR traz «IN DEUTERONOMIUM» até ~54296) até a linha ~58262, onde vem o título «IN LIBRUM JUDICUM» (58279). O texto é por versículos
(«V. 28.»); as marcas «CAP. N.» do OCR vêm da coluna siríaca e ficam até uma página fora do latim (não servem para fixar o capítulo). De Js 6 em diante a atribuição segue fronteiras lidas à mão no latim (BORDAS: nomes e lemas); entre elas e em Js 1–5, por
palavras-chave (KW_LAT + EXTRA, `C.norm_lat(..., longo_s=True)`), em unidades de ~700 caracteres, com a ordem do livro preservada (programação dinâmica): **aproximado**.
É uma cadeia (comentário sem autor certo, em siríaco, com tradução latina de Assemani): Efrém não escreveu comentário autêntico a Josué: tratar como «atribuído».
Páginas impressas estimadas pelos cabeçalhos «296» (linha 56112) e «300» (56728): ~154 linhas por página.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C
import urllib.parse as up

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
p = C.baixar(OCR, 'efrem_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0, a1 = 55224, 58262
assert 'IN LIBRUM JUDICUM' in L[58279]
# As marcas «CAP. N.» do OCR (linhas 55224 I, 55531 II, 56096 IV, 56105 V, 56318 VI, 56331 VII, 56696 VIII, 56721 IX, 56895 X, 57847 XIX, 57863 XXI, 58251 XXIV) vêm da coluna
# siríaca e ficam até uma página fora do latim (a «CAP. V.» está depois da circuncisão de Js 5,2): não fixam o capítulo; servem só de conferência.
# Fronteiras de capítulo (linha do OCR → capítulo que começa nela), lidas à mão no latim (nomes e lemas: Raab 55505, a arca 56051, as pedras 56063, as facas de
# pedra 56083, «Circuite urbem Jericho» 56342, Acã 56397, «Hai» 56632, o altar do Ebal 56684, Gabaon 56763, o sol 56887, Hasor 57124, Caleb 57435, Silo 57822,
# as cidades de refúgio 57891, os levitas 57916, Rúben e Gad 58145, Siquém e a pedra 58205). Entre duas fronteiras o capítulo fica na faixa permitida e a escolha é por palavras-chave.
BORDAS = [(55224, 1), (55465, 2), (55685, 3), (56060, 4), (56080, 5), (56338, 6), (56390, 7), (56630, 8), (56705, 9), (56880, 10), (57434, 14), (57783, 18), (57829, 20),
          (57905, 21), (58140, 22), (58201, 24)]
EXTRA = {3: ['arca', 'sacerdotes, qui portabant'], 4: ['lapides de medio', 'aggerem', 'decimo die'], 5: ['cultros', 'pascha', 'manna'], 6: ['circuite urbem', 'septimo die'],
         10: ['sol', 'luna', 'quinque reges'], 14: ['caleb', 'hebron'], 18: ['geometr', 'agrimensores', 'silo'], 20: ['urbes fugitivorum', 'refugii']}


def latim(l):
    letras = sum(c.isalpha() for c in l)
    return bool(letras) and sum(c.isascii() and c.isalpha() for c in l) / letras >= 0.8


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

nk = {c: [C.norm_lat(k, True) for k in C.KW_LAT.get(c, []) + EXTRA.get(c, [])] for c in range(1, 25)}
S = []
for a, b, t in unid:
    nt = C.norm_lat(t, True)
    S.append([sum(min(nt.count(k), 4) for k in nk.get(c, [])) for c in range(1, 25)])


def piso_teto(a):
    piso = max(c for l, c in BORDAS if l <= a)
    seg = [c for l, c in BORDAS if l > a]
    return piso, (min(seg) - 1 if seg else 24)


NEG = -10 ** 9
for k, (a, b, t) in enumerate(unid):
    piso, teto = piso_teto(a)
    for c in range(24):
        if not (piso <= c + 1 <= teto):
            S[k][c] = NEG // 4
n = len(S)
dp = [[NEG] * 24 for _ in range(n)]
bp = [[0] * 24 for _ in range(n)]
for c in range(24):
    dp[0][c] = S[0][c] if c == 0 else NEG
for b in range(1, n):
    melhor, arg = NEG, 0
    for c in range(24):
        if dp[b - 1][c] > melhor:
            melhor, arg = dp[b - 1][c], c
        dp[b][c] = melhor + S[b][c]
        bp[b][c] = arg
c = max(range(24), key=lambda x: dp[n - 1][x])
cap_de = [0] * n
for b in range(n - 1, -1, -1):
    cap_de[b] = c + 1
    c = bp[b][c]

por = {}
for (a, b, t), cap in zip(unid, cap_de):
    por.setdefault(cap, []).append((a, b, t))


def pag(i):
    return int(296 + (i - 56112) / 154)


n_arq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, 'js-efrem', 'Efrém (atribuído), In librum Josue (Assemani I, pp. ~290–310): nenhuma unidade atribuída a este capítulo (a cadeia pula capítulos).')
        continue
    trechos = por[cap]
    a, b = trechos[0][0], trechos[-1][1]
    txt = '\n\n'.join(t.strip() for _, _, t in trechos)
    txt = re.sub(r'\n{3,}', '\n\n', txt)
    campos = {
        'Autor': 'Santo Efrém, o Sírio (atribuído; cadeia siríaca em tradução latina de Assemani)',
        'Obra': 'In librum Josue Explanatio (Opera Syriaca et Latina, t. I)',
        'Passagem': f'Js {cap}; {len(trechos)} unidade(s) de ~700 caracteres do OCR (atribuição aproximada, ver Nota); páginas ~{pag(a)}–{pag(b)}',
        'Edição': f'Assemani, Opera Syriaca et Latina I, Roma 1737, pp. ~{pag(a)}–{pag(b)} (estimadas pelos cabeçalhos)',
        'Fonte': URL,
        'Cobre': 'as unidades de texto latino atribuídas a este capítulo; o siríaco do OCR (ilegível) foi cortado',
        'Oriental': 'sim',
        'Língua': 'lat',
    }
    nota = ('OCR do archive.org com o «s longo» (f no lugar de s) e o siríaco em lixo, que o script cortou. Comentário por versículos; capítulo atribuído por fronteiras lidas à mão (BORDAS) e palavras-chave, em ordem '
            '(as marcas «CAP. N.» do OCR vêm da coluna siríaca e não valem): aproximado; conferir o limite na imagem da página. Efrém não escreveu comentário autêntico '
            'a Josué: usar como «atribuído» (cadeia siríaca traduzida por Assemani). Imagem da página: a mesma da leitura de Números (ver fontes/numeros.md §2.2).')
    C.gravar(cap, 'efrem-in-iosue', 'Santo Efrém (atribuído), In librum Josue Explanatio', campos, txt, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {len(trechos)} unid., linhas {a}-{b}, pp. ~{pag(a)}–{pag(b)}, {len(txt)//1024 or 1} KB')
print(n_arq, 'arquivos;', 'unidades:', n)
C.gravar_extras('js-efrem')
C.finalizar()
