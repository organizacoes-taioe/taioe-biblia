"""Santo Isidoro, Allegoriae quaedam Sacrae Scripturae (PL 83, 97–130), os nºs 76–81 (as figuras de Juízes), por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-isidoro-alegorias.py

Texto 8202 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.AlSaSc; cache pesquisa/cache/juizes/cc_8202.txt; 67 KB). Acrescentado ao pedido. O livro é uma lista numerada de
figuras do AT e do NT; as de Juízes são: 76 Gedeão e os trezentos (nota de Migne: Jz 7) → Jz 6, 7 (a nota dá Jz 7; o chamado a Gedeão em Jz 6 é por assunto, aproximado); 77 Sísara e Jael → Jz 4;
78 Débora e o cântico → Jz 4, 5; 79 Jefté e a filha (nota: Jz 11) → Jz 11; 80 Sansão → Jz 13–16 (aproximado; o texto menciona o leão e o favo: Jz 14, e o morrer matando: Jz 16);
81 Dalila → Jz 16. Grava juizes/<ccc>/base/isidoro-allegoriae-juizes.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.AlSaSc'
L = C.cc_linhas(8202)
# o item n começa em «n.» (sozinho na linha ou antes do texto) e vai até o seguinte
ini = {}
for i, l in enumerate(L):
    m = re.match(r'^\s*(\d{2,3})\.(?:\s+\S|\s*$)', l)
    if m and 70 <= int(m.group(1)) <= 85 and int(m.group(1)) not in ini:
        ini[int(m.group(1))] = i
assert all(n in ini for n in range(76, 83)), ini
MAPA = {76: [6, 7], 77: [4], 78: [4, 5], 79: [11], 80: [13, 14, 15, 16], 81: [16]}
APROX = {76: 'Jz 6', 80: 'todos os capítulos de Sansão'}
por = {c: [] for c in C.CAPS}
for n, caps in MAPA.items():
    t = C.cortar(L, ini[n], ini[n + 1])
    for c in caps:
        por[c].append((n, t))
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, 'isidoro-alegorias', f'Isidoro, Allegoriae, nºs 76–81: nenhuma figura de Jz {cap}')
        continue
    corpo = '\n\n'.join(f'**[Isidoro, Allegoriae, nº {n}]**\n\n{t}' for n, t in por[cap])
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Allegoriae quaedam Sacrae Scripturae (nºs ' + ', '.join(str(n) for n, t in por[cap]) + ')',
        'Passagem': f'Jz {cap}; Allegoriae nº ' + ', '.join(str(n) for n, t in por[cap]),
        'Edição': C.edicao_pl(83, corpo) + ' (Migne, Patrologia Latina 83; texto revisto do Corpus Corporum)',
        'Fonte': URL,
        'Cobre': 'os itens numerados que dão a figura (typus) dos personagens deste capítulo, inteiros (1 a 4 linhas cada)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Itens de uma frase ou duas, sem comentário do texto: dão só o sentido alegórico do personagem (Gedeão e Jefté e Sansão = Cristo; Sísara = o diabo; Jael e Débora = a Igreja; Dalila = a Sinagoga). '
            'Atribuição ao capítulo por assunto e pelas notas de Migne (aproximada nos nºs 76 e 80).')
    C.gravar(cap, 'isidoro-allegoriae-juizes', 'Santo Isidoro, Allegoriae (figuras de Juízes)', campos, corpo, nota)
    print(f'Jz {cap:2d}: nºs', [n for n, t in por[cap]])
C.gravar_extras('isidoro-alegorias')
C.finalizar()
