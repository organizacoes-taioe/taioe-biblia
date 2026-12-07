"""Santo Efrém, o Sírio, «Explanatio in Leviticum» (Assemani, Opera Syriaca et Latina, t. I, Roma 1737, pp. ~250–?), por capítulo do Levítico (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-orientais-efrem.py

Usa o OCR do archive.org «assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1» (mesmo volume do Êxodo, de Gênesis e de Números; cache efrem_djvu.txt, copiado de cache/exodo/):
https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1. O Levítico vai da linha 44612 («IN LEVITICUM EXPLANATIO») à 47009 (antes de
«IN QUARTUM PENTATEUCHI LIBRUM, QUI NUMERI DICITUR»). O OCR traz o siríaco em colunas (lixo; cortado aqui) e o latim com o «s longo» (ſ lido como «f»). O comentário de Efrém
é CURTO e seletivo (só alguns versículos de cada capítulo, em ordem às vezes trocada pelo OCR de colunas) e o latim de Assemani resume, sem numeração de versículos. Por isso:
unidades de ~700 caracteres de latim; cada uma ao capítulo de maior pontuação por palavras-chave (KW_LAT + EXTRA, com herança do capítulo anterior quando não há pontuação)
e, onde li o latim, por faixas de linha (OVERRIDES): **aproximado**. Efrém é o autor do comentário (autêntico, em siríaco, tradução latina de Assemani).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C
import urllib.parse as up

ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1'
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/' + up.quote('Assemani et alii 1732-1746 - Ephraem Syri opera omnia Syr 1_djvu.txt')
L = C.ler(C.baixar(OCR, 'efrem_djvu.txt', minimo=100000)).split('\n')
a0 = next(i for i in range(44500, 44700) if re.search(r'IN\s*LEVITICUM', L[i]))
a1 = next(i for i in range(46900, 47100) if 'IN QUARTUM PENTATEUCHI' in L[i])
print('Levítico: linhas (índice)', a0, a1)
assert (a0, a1) == (44611, 47009), (a0, a1)

# faixas de linha (números de linha do grep, 1-based) lidas à mão no latim: (de, até, capítulo)
OVERRIDES = [(44612, 44662, 1), (44663, 44839, 5), (44840, 44874, 2), (44875, 44921, 4), (44922, 44992, 2), (44993, 45016, 3), (45017, 45052, 6),
             (45209, 45252, 8), (45253, 45301, 7), (45302, 45553, 10), (45554, 45697, 11), (45698, 45724, 12), (45725, 45838, 13), (45839, 46149, 14),
             (46150, 46200, 16), (46201, 46222, 18), (46223, 46253, 20), (46254, 46362, 19), (46363, 46393, 19), (46394, 46640, 21), (46641, 46699, 22), (46700, 46730, 23), (46731, 46916, 24), (46917, 47009, 26)]
EXTRA = {1: ['de avibus', 'holocausti', 'sacerdotes', 'victimas'], 2: ['fermento', 'melle', 'primitiarum', 'manipulum'], 3: ['adipem', 'sanguinem non comedetis'],
         4: ['princeps', 'hircum', 'capram', 'de populo'], 5: ['juraverit', 'juramento', 'decimam partem ephi'], 6: ['perennia', 'mane et vespere'],
         7: ['pectus', 'armum'], 8: ['tunicis', 'baltheis', 'mitras', 'unctionis'], 10: ['nadab', 'abihu', 'cadavera', 'misaelem'], 11: ['gryllum', 'immundum erit', 'animalia'],
         12: ['masculi formationem', 'purificationem'], 13: ['vestes scindantur', 'plaga lepra', 'albedinem'], 14: ['passeres', 'cedrum', 'hyssopum', 'domus lepro', 'coccum'],
         16: ['hircum', 'caper', 'ad dei justitiam', 'emissarius'], 18: ['chanaan', 'consuetudinem'], 19: ['augurabimini', 'divinabitis', 'ventriloquos', 'pytbones'],
         20: ['lapidibus obruetur', 'pecus'], 21: ['claudus', 'caecus', 'calvitium'], 23: ['tubis', 'azymorum', 'festi dies'], 24: ['similam', 'placentas', 'blasphemavit', 'maledixit'],
         26: ['pavorem', 'lepram', 'inducam super vos']}


def latim(l):
    letras = sum(c.isalpha() for c in l)
    return bool(letras) and sum(c.isascii() and c.isalpha() for c in l) / letras >= 0.8


linhas = [(i, l) for i, l in enumerate(L[a0:a1], start=a0) if (not l.strip()) or latim(l)]
unid, ini, acum, buf = [], None, 0, []
for i, l in linhas:
    if ini is None:
        ini = i
    buf.append(l)
    acum += len(l) + 1
    if acum >= 700 and not l.strip():
        unid.append((ini, i + 1, '\n'.join(buf)))
        ini, acum, buf = None, 0, []
if buf:
    unid.append((ini, a1, '\n'.join(buf)))

nk = {c: [C.norm_lat(k, True) for k in C.KW_LAT.get(c, []) + EXTRA.get(c, [])] for c in C.CAPS}
cap_de, ant = [], 1
for a, b, t in unid:
    mid = (a + b) // 2 + 1
    ov = [c for d, h, c in OVERRIDES if d <= mid <= h]
    if ov:
        c = ov[0]
    else:
        nt = C.norm_lat(t, True)
        sc = {c: sum(min(nt.count(k), 4) for k in nk[c]) for c in C.CAPS}
        mx = max(sc.values())
        c = max(C.CAPS, key=lambda x: (sc[x], x == ant)) if mx > 0 else ant
    cap_de.append(c)
    ant = c
prev = 0
for (a, b, t), cap in zip(unid, cap_de):
    if cap != prev:
        print(f'  Lv {cap}: linha {a + 1}: ' + re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z,.;:&'\"() ]+", ' ', t))[:100])
        prev = cap

por = {}
for (a, b, t), cap in zip(unid, cap_de):
    por.setdefault(cap, []).append((a, b, t))


def pag(i):  # estimativa grosseira: o Levítico começa na p. ~250 do tomo I
    return int(250 + (i - 44611) / 58)


n_arq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, 'orientais-efrem', 'Efrém, Explanatio in Leviticum (Assemani I): nenhuma unidade atribuída a este capítulo (o comentário é curto e seletivo).')
        continue
    trechos = sorted(por[cap])
    a, b = min(x[0] for x in trechos), max(x[1] for x in trechos)
    txt = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(t.strip() for _, _, t in trechos))
    campos = {
        'Autor': 'Santo Efrém, o Sírio (c. 306–373)',
        'Obra': 'Explanatio in Leviticum (comentário ao Levítico, em siríaco, com tradução latina de Assemani)',
        'Passagem': f'Lv {cap}; {len(trechos)} unidade(s) de ~700 caracteres do OCR (atribuição aproximada, ver Nota); páginas ~{pag(a)}–{pag(b)}',
        'Edição': f'Assemani, Opera Syriaca et Latina I, Roma 1737, pp. ~{pag(a)}–{pag(b)} (estimadas)',
        'Fonte': URL,
        'Cobre': 'APROXIMADO: as unidades de texto latino atribuídas a este capítulo (palavras-chave + faixas lidas à mão); o siríaco do OCR (ilegível) foi cortado',
        'Oriental': 'sim',
        'Língua': 'lat',
    }
    nota = ('OCR do archive.org com o «s longo» (f no lugar de s) e o siríaco em lixo, que o script cortou; a ordem do OCR segue colunas e pode trocar trechos vizinhos. '
            'O latim de Assemani resume o texto (sem versículos); o comentário de Efrém ao Levítico é curto e seletivo (alguns versículos por capítulo, sobretudo sacrifícios, lepra, '
            'festas); capítulos sem arquivo (9, 15, 17, 25, 27) não têm trecho identificado, ou o OCR os perdeu no siríaco. Conferir o limite na imagem da página (o mesmo volume de Gênesis, Êxodo e Números).')
    C.gravar(cap, 'efrem-explanatio-in-leviticum', 'Santo Efrém, Explanatio in Leviticum', campos, txt, nota)
    n_arq += 1
    print(f'Lv {cap:2d}: {len(trechos)} unid., linhas {a + 1}-{b + 1}, {len(txt) // 1024 or 1} KB')
print(n_arq, 'arquivos;', 'unidades:', len(unid))
C.gravar_extras('orientais-efrem')
C.finalizar()
