"""Rábano Mauro, Expositiones in Leviticum (PL 108, 245–586; 7 livros, versículo a versículo), cortado por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-rabano.py

Baixa UMA vez o texto 8900 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.ExInLe; 18,7 mil linhas; o idno achado por varredura em volta do
8893 = Êxodo) para pesquisa/cache/levitico/cc_8900.txt e grava levitico/<ccc>/base/rabano-expositiones-in-leviticum.md.
Como corta (o mesmo método do Êxodo, _levitico_lat.cortar_por_lema): o versículo comentado vem em texto corrido; o texto é dividido em blocos de ~6 linhas,
cada bloco ganha por capítulo o n.º de 4-gramas distintos que estão na Nova Vulgata do Levítico nesse capítulo, as notas de Migne «(Levit. N)» dão reforço,
e o capítulo nunca recua (programação dinâmica). Os 7 livros de Rábano (capítulos próprios «CAPUT n», com títulos por assunto) limitam o intervalo possível:
L. I = Lv 1–5 (o depósito, Vulg. 6,1-7, é NV 5,20-26); L. II = 6–10; L. III = 11–12; L. IV = 13–14; L. V = 15–18; L. VI = 19–23; L. VII = 24–27.
Aproximado nas fronteiras (±6 linhas). Rábano é compilação (Orígenes, Agostinho, Jerônimo, Isidoro, Gregório, Beda; marcas «[Ex Origene.]» ficam no texto).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C
import _levitico_lat as G

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.ExInLe'
GRUPO = 'latinos-rabano'
L = C.cc_linhas(8900)
LIV = []
for i, l in enumerate(L):
    m = re.match(r'^\s+LIBER (SECUNDUS|TERTIUS|QUARTUS|QUINTUS|SEXTUS|SEPTIMUS)\.', l)
    if m:
        LIV.append((i, m.group(1)))
assert [x[1] for x in LIV] == ['SECUNDUS', 'TERTIUS', 'QUARTUS', 'QUINTUS', 'SEXTUS', 'SEPTIMUS']
lim = [(0, 1, 5)] + [(i, lo, hi) for (i, _), (lo, hi) in zip(LIV, [(6, 10), (11, 12), (13, 14), (15, 18), (19, 23), (24, 27)])]
cadeia, blocos, n_ref = G.cortar_por_lema(L, 0, len(L), N=27, limites=lim)
print(n_ref, 'notas-âncora;', len(blocos), 'blocos')
cabs, liv = [], 'Primus'
for i, l in enumerate(L):
    m = re.match(r'^\s+LIBER (\w+)\.', l)
    if m:
        liv = m.group(1).capitalize()
    m = re.match(r'^\s+CAPUT (\w+)\.', l)
    if m:
        cabs.append((i, f'L. {liv}, caput ' + ('I' if m.group(1) == 'PRIMUM' else m.group(1))))
por = {c: None for c in C.CAPS}
for (a, b), c in zip(blocos, cadeia):
    por[c] = (a, b) if por[c] is None else (por[c][0], b)
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Rábano Mauro, Expositiones in Leviticum: nenhum trecho sobre Lv {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in cabs if a <= i < b]
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Expositiones in Leviticum (compilação, 7 livros)',
        'Passagem': f'Lv {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de capítulo de Rábano'),
        'Edição': C.edicao_pl(108, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário, versículo a versículo, ao capítulo (aproximado ±6 linhas nas fronteiras; da primeira à última linha atribuída)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte aproximado por 4-gramas da Nova Vulgata (o versículo comentado vem em texto corrido) e pelas notas «(Levit. N)» de Migne; o capítulo nunca recua. '
            'Os capítulos de Rábano (L. I–VII) não coincidem com os do Levítico; o trecho pode abrir com o fim do comentário ao capítulo anterior. '
            'Compilação: marcas «[Ex Origene.]», «[Ex Augustino.]» etc. ficam no texto. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]» e as notas de Migne.')
    C.gravar(cap, 'rabano-expositiones-in-leviticum', 'Rábano Mauro, Expositiones in Leviticum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    if por[cap]:
        a, b = por[cap]
        rs = [t for i, t in cabs if a <= i < b]
        print(f'Lv {cap:2d}: linhas {a}-{b}', rs[:1], rs[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
