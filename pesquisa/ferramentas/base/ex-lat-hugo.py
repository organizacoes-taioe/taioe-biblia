"""Hugo de São Vítor, Adnotationes elucidatoriae in Pentateuchon: In Exodum (PL 175, 61–74), por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-hugo.py

Baixa UMA vez o texto 11054 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.HugSan.AdElPe; o mesmo de Josué, onde só serviu a Dt 27) e grava
exodo/<ccc>/base/hugo-adnotationes-in-exodum.md. As «Adnotatiunculae elucidatoriae in Exodum» (de «CAP. VIII. Sequuntur… in Exodum» até «Et haec in
Exodum: in reliqua enim capita nihil scriptum…», ~linhas 1581–2245) são notas curtas a palavras do texto, em ordem; cada capítulo do Êxodo abre
com uma nota de Migne «(EXOD. N.)» marcada [55]…[88] no texto. Corte: de cada marcador [n] ao seguinte, no capítulo da nota (numeração da Vulgata:
Hugo VII–VIII = NV 7–8; XXI–XXII = NV 21–22). Hugo só tem notas de Êx 1–33 (menos o 9, saltado, e capítulos sem nota); nada de Êx 34–40 (diz o
próprio texto, e a nota [88] é Êx 33,12-23). Os trechos sem marcador (Êx 9 e 34–40) ficam sem arquivo.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.HugSan.AdElPe'
GRUPO = 'latinos-hugo'
L = C.cc_linhas(11054)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+CAP\. VIII\. Sequuntur ejusdem Adnotatiunculae', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and l.startswith('Et haec in Exodum')) + 3
NOT = {int(m.group(1)): C.romano(m.group(2)) for m in re.finditer(r'^\s+(\d+): \(EXOD\. ([IVXL]+)\.?\)', '\n'.join(L[a0:a1]), flags=re.M)}
NOT.update({68: 14, 82: 27})  # notas sem a marca «EXOD.» legível (conferidas pelos vizinhos: XIV e XXVII)
pos = {}
for i in range(a0, a1):
    for m in re.finditer(r'^\[(\d+)\]|(?<=\S)\[(\d+)\](?=[A-Z])', L[i]):
        n = int(m.group(1) or m.group(2))
        if 55 <= n <= 88 and n not in pos:
            pos[n] = i
print('marcadores:', sorted(pos), 'notas:', sorted(NOT))
ns = sorted(n for n in pos if n in NOT)
por = {c: [] for c in C.CAPS}
for k, n in enumerate(ns):
    a = pos[n]
    b = pos[ns[k + 1]] if k + 1 < len(ns) else a1
    # o marcador seguinte pode estar no meio de uma linha: inclui essa linha só se o corte for no começo dela
    por[NOT[n]].append((n, a, b))
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Hugo de São Vítor, Adnotationes in Exodum: sem notas a Êx {cap} (só as há para Êx 1–33; o próprio texto diz que nos capítulos seguintes nada achou).')
        continue
    partes = [C.cortar(L, a, b) for n, a, b in por[cap]]
    corpo = '\n\n'.join(partes)
    campos = {
        'Autor': 'Hugo de São Vítor (1096–1141)',
        'Obra': 'Adnotationes elucidatoriae in Pentateuchon: In Exodum',
        'Passagem': f'Êx {cap}; notas [' + ', '.join(str(n) for n, a, b in por[cap]) + '] de Migne',
        'Edição': C.edicao_pl(175, corpo),
        'Fonte': URL,
        'Cobre': 'as notas curtas de Hugo às palavras do capítulo (do marcador [n] ao seguinte; as notas de rodapé de Migne ficam no texto)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Notas literais e breves (palavras difíceis, comparação com o hebraico, soluções de dificuldades), não comentário contínuo. '
            'Numeração dos capítulos de Hugo: a da Vulgata (coincide com a NV exceto em Êx 7–8 e 21–22: a nota «(EXOD. VIII.)» cobre 7,26–8,28 e a «(EXOD. XXII.)», 21,37–22,30). '
            'Texto da PL no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'hugo-adnotationes-in-exodum', 'Hugo de São Vítor, Adnotationes in Exodum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos:', [c for c in C.CAPS if por[c]])
C.gravar_extras(GRUPO)
C.finalizar()
