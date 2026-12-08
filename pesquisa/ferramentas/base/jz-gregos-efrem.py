"""Santo Efrém, o Sírio (atribuído), «In librum Judicum Explanatio» (Assemani, Opera Syriaca et Latina, t. I, Roma 1737, pp. ~307–331), por capítulo de Juízes (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-efrem.py

Baixa UMA vez (e deixa em cache, 2 MB) o OCR do archive.org «assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1» (o mesmo volume de Josué; só o _djvu.txt):
https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 e grava juizes/<ccc>/base/efrem-in-iudicum.md.
O volume traz o siríaco em colunas (o OCR do siríaco é lixo e é cortado aqui: só entram linhas ≥ 90% de letras latinas) e o latim de Assemani, com o «s longo»
(ſ lido como «f»: «fortitione»). A explicação a Juízes vai do título «IN LIBRUM JUDICUM» (linha 58280 do OCR) à linha 62996 («IN SAMUELEM» começa em ~62997), com
os cabeçalhos «CAP. XI» etc. impressos às vezes. É um comentário por versículos (lema em itálico + explicação literal + «Allegoria/Tropologice»: Cristo e a Igreja).
Fronteiras de capítulo (BORDAS: linha do OCR → capítulo que começa nela) lidas à mão no latim (nomes e lemas: o anjo em Bocim, Cusã, Jabin, Barac e Jael, o cântico
de Débora, Gedeão, Abimeleque, Jefté, Manoé, Sansão, Micas, o levita de Gabaá, os benjaminitas): **aproximado** nas pontas, sobretudo em Jz 13–16 (páginas só em
siríaco no meio). O comentário não tem nada de Jz 10. Efrém não escreveu comentário autêntico a Juízes: tratar como «atribuído».
Páginas impressas estimadas pelos cabeçalhos numerados do OCR (ANC).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C
import urllib.parse as up

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
p = C.baixar(OCR, 'efrem_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0, a1 = 58279, 62996  # índices 0-based do OCR (linhas 58280..62996, 1-based = índice+1)
assert 'IN LIBRUM JUDICUM' in L[a0] and 'EXPLANATIO' in L[63008], (L[a0], L[63008])

# linha (índice 0-based do OCR) em que começa o capítulo; lido à mão no latim
BORDAS = [(58279, 1), (58623, 2), (58652, 3), (58792, 4), (59057, 5), (59960, 6), (60236, 7), (60580, 8), (60676, 9), (60960, 11), (61100, 12),
          (61340, 13), (61387, 14), (61768, 15), (61785, 16), (62167, 17), (62210, 18), (62235, 19), (62318, 20), (62745, 21)]
ROT = {1: 'Jz 1 (tribos, Adoni-Bezec; Débora e Barac vêm depois)', 2: 'Jz 2 (o anjo em Bocim, a morte de Josué repetida)', 3: 'Jz 3 (Cusã, Otoniel, Aod, Samgar)',
       4: 'Jz 4 (Jabin, Débora, Jael; leitura alegórica)', 5: 'Jz 5 (o cântico de Débora, lema a lema)', 6: 'Jz 6 (Gedeão: o anjo, a oferta, o velo)',
       7: 'Jz 7 (os trezentos, as lâmpadas, Oreb e Zeb)', 8: 'Jz 8 (Efraim, Soccot, o efod, a concubina de Siquém)', 9: 'Jz 9 (Abimeleque e Siquém)',
       11: 'Jz 11 (Jefté, o voto, a filha)', 12: 'Jz 12 (os efraimitas; Chibolet)', 13: 'Jz 13 (o nascimento de Sansão, Manoé)',
       14: 'Jz 14 (as bodas de Sansão, o leão, o mel, o enigma)', 15: 'Jz 15 (a queixada do jumento)', 16: 'Jz 16 (Gaza, Dalila, os cabelos, a morte)',
       17: 'Jz 17 (Micas e o ídolo de prata)', 18: 'Jz 18 (os danitas levam o ídolo e o levita)', 19: 'Jz 19 (o levita e a concubina de Belém)',
       20: 'Jz 20 (a guerra contra Benjamim)', 21: 'Jz 21 (as mulheres de Benjamim, as moças de Silo)'}
ANC = [(58047, 307), (58345, 308), (58446, 309), (58693, 310), (59118, 312), (59300, 313), (59508, 314), (59689, 315), (60003, 316), (60092, 317), (60449, 319),
       (60737, 320), (60815, 321), (61122, 322), (61230, 323), (61628, 325), (62015, 327), (62512, 329), (62804, 330)]


def pag(i):
    pg = 307
    for l, n in ANC:
        if l <= i:
            pg = n
    return pg


def latim(l):
    letras = sum(c.isalpha() for c in l)
    return bool(letras) and sum(c.isascii() and c.isalpha() for c in l) / letras >= 0.9


por = {}
for k, (b, cap) in enumerate(BORDAS):
    fim = BORDAS[k + 1][0] if k + 1 < len(BORDAS) else a1 + 1
    linhas = [l.rstrip() for l in L[b:fim] if (not l.strip()) or (latim(l) and len(l.strip()) > 8)]
    txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(linhas)).strip()
    por[cap] = (b, fim, txt)

n_arq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, 'gregos-efrem', 'Efrém (atribuído), In librum Judicum (Assemani I, pp. ~307–331): o comentário pula este capítulo (de Jefté, Jz 11, passa direto de Jz 9).')
        continue
    b, fim, txt = por[cap]
    campos = {
        'Autor': 'Santo Efrém, o Sírio (atribuído; cadeia siríaca em tradução latina de Assemani)',
        'Obra': 'In librum Judicum Explanatio (Opera Syriaca et Latina, t. I)',
        'Passagem': ROT[cap] + f'; linhas {b + 1}–{fim} do OCR, páginas ~{pag(b)}–{pag(fim)}',
        'Edição': f'Assemani, Opera Syriaca et Latina I, Roma 1737, pp. ~{pag(b)}–{pag(fim)} (estimadas pelos cabeçalhos do OCR)',
        'Fonte': URL,
        'Cobre': 'o latim de Assemani deste capítulo (fronteiras lidas à mão, aproximadas); o siríaco do OCR (ilegível) foi cortado',
        'Oriental': 'sim',
        'Língua': 'lat',
    }
    nota = ('OCR do archive.org com o «s longo» (f no lugar de s), erros de letra e o siríaco em lixo, que o script cortou. Comentário por versículos (lema + explicação + '
            'leitura alegórica); capítulo atribuído por fronteiras lidas à mão (BORDAS): aproximado; conferir o limite na imagem da página. Efrém não escreveu comentário '
            'autêntico a Juízes: usar como «atribuído» (cadeia siríaca traduzida por Assemani). Em Jz 14–16 há páginas só em siríaco no meio, sem latim no OCR (ver «Cobre»).')
    C.gravar(cap, 'efrem-in-iudicum', 'Santo Efrém (atribuído), In librum Judicum Explanatio', campos, txt, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: linhas {b + 1}-{fim}, pp. ~{pag(b)}–{pag(fim)}, {len(txt)//1024 or 1} KB')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-efrem')
C.finalizar()
