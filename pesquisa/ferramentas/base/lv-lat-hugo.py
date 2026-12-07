"""Hugo de São Vítor, Adnotationes elucidatoriae in Pentateuchon: In Leviticum (PL 175, 75–~90), por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-hugo.py

Baixa UMA vez o texto 11054 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.HugSan.AdElPe; o mesmo do Êxodo e de Josué; cópia do cache) e grava
levitico/<ccc>/base/hugo-adnotationes-in-leviticum.md. As «Adnotatiunculae … in Leviticum» (de «SEQUUNTUR ADNOTATIUNCULAE EJUSDEM IN LEVITICUM» até «CAP. XIV.-- … in Numeros»)
abrem com uma introdução geral (CAP. I e IX a V e XIII: o nome do Levítico, sacrifícios, pessoas, tempos, lugares; vai em Lv 1) e depois notas curtas
a palavras do texto, em ordem, marcadas [89]…[108] com a nota de Migne «(LEVIT. N)» (numeração da Vulgata: a nota [94] «VI» = Vulg. 6,1-7 = NV 5,20-26 e vai em Lv 5).
Corte: de cada marcador [n] ao seguinte. A nota [108] traz «LEVIT. XXVI. LEVIT. XXVII.»: vai em 26 e 27. Capítulos sem nota ficam sem arquivo.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.HugSan.AdElPe'
GRUPO = 'latinos-hugo'
L = C.cc_linhas(11054)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+CAP\. I et IX\.--', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+CAP\. XIV\.-- Adnotatiunculae elucidatoriae in Numeros', l))
TXT = '\n'.join(L[a0:a1])
NOT = {int(m.group(1)): re.findall(r'LEVIT\. ([IVXL]+)', m.group(2)) for m in re.finditer(r'^\s+(\d+): \((LEVIT\.[^)\n]*)\)', TXT, flags=re.M)}
pos = {}
for i in range(a0, a1):
    m = re.match(r'^\[(\d+)\]', L[i])
    if m and int(m.group(1)) in NOT and int(m.group(1)) not in pos:
        pos[int(m.group(1))] = i
print('marcadores:', sorted(pos), 'notas:', {k: v for k, v in sorted(NOT.items())})
NV = {94: [5]}  # Vulg. VI = NV 5,20-26
ns = sorted(n for n in pos if n in NOT)
por = {c: [] for c in C.CAPS}
for k, n in enumerate(ns):
    a = pos[n]
    b = pos[ns[k + 1]] if k + 1 < len(ns) else a1
    caps = NV.get(n) or [C.romano(r) for r in NOT[n]]
    for c in caps:
        por[c].append((n, a, b))
por[1].insert(0, ('introdução', a0, pos[ns[0]]))
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Hugo de São Vítor, Adnotationes in Leviticum: sem nota a Lv {cap} (há notas só para Lv 1–5, 7–9, 11, 14–20, 22–23, 26–27).')
        continue
    corpo = '\n\n'.join(C.cortar(L, a, b) for n, a, b in por[cap])
    campos = {
        'Autor': 'Hugo de São Vítor (1096–1141)',
        'Obra': 'Adnotationes elucidatoriae in Pentateuchon: In Leviticum',
        'Passagem': f'Lv {cap}; ' + ('introdução geral (CAP. I–V e IX–XIII); ' if cap == 1 else '') + 'notas [' + ', '.join(str(n) for n, a, b in por[cap] if n != 'introdução') + '] de Migne',
        'Edição': C.edicao_pl(175, corpo),
        'Fonte': URL,
        'Cobre': 'as notas curtas de Hugo às palavras do capítulo (do marcador [n] ao seguinte; as notas de rodapé de Migne ficam no texto)' + ('; mais a introdução geral ao Levítico' if cap == 1 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Notas literais e breves (palavras difíceis, comparação com o hebraico, soluções de dificuldades), não comentário contínuo. '
            'Numeração dos capítulos de Hugo: a da Vulgata (a nota [94] «LEVIT. VI» = NV 5,20-26 e vai em Lv 5; a [108] «XXVI. XXVII.» vai em 26 e 27). '
            'Texto da PL no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'hugo-adnotationes-in-leviticum', 'Hugo de São Vítor, Adnotationes in Leviticum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos:', [c for c in C.CAPS if por[c]])
C.gravar_extras(GRUPO)
C.finalizar()
