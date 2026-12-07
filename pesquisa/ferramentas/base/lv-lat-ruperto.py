"""Ruperto de Deutz, De Trinitate et operibus eius: In Leviticum (2 livros, PL 167, 743–~836), cortado por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-ruperto.py

Baixa UMA vez o texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO; a Bíblia inteira de Ruperto; cópia do cache do Êxodo).
O «In Leviticum» vai de «IN LEVITICUM COMMENTARIORUM» até «IN NUMEROS COMMENTARIORUM», em 2 livros (I: 39 caps., Lv 1–8 pela nota de Migne; II: 46 caps., Lv 8–27),
leitura espiritual, não versículo a versículo. Corte como em Rábano (ver lv-lat-rabano.py e _levitico_lat.py): blocos de ~6 linhas pontuados por 4-gramas da Nova
Vulgata do Levítico, reforço pelas notas «(Levit. N)», capítulo nunca recua; o L. I limita-se a Lv 1–8 e o L. II a Lv 8–27. APROXIMADO nas fronteiras.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C
import _levitico_lat as G

URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO'
GRUPO = 'latinos-ruperto'
L = C.cc_linhas(10873)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LEVITICUM COMMENTARIORUM', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN NUMEROS COMMENTARIORUM', l))
b2 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN LEVITICUM LIBER SECUNDUS', l))
print('Levítico de Ruperto: linhas', a0, b2, a1)
cadeia, blocos, n_ref = G.cortar_por_lema(L, a0, a1, N=27, limites=[(a0, 1, 8), (b2, 8, 27)])
print(n_ref, 'notas-âncora;', len(blocos), 'blocos')

cabs, liv = [], 'I'
for i in range(a0, a1):
    m = re.match(r'^\s+(?:IN LEVITICUM )?LIBER (\w+)\.', L[i])
    if m:
        liv = {'PRIMUS': 'I', 'SECUNDUS': 'II', 'TERTIUS': 'III', 'QUARTUS': 'IV'}.get(m.group(1), m.group(1))
    m = re.match(r'^\s+CAPUT (\w+)\.?', L[i])
    if m:
        cabs.append((i, f'L. {liv}, cap. ' + ('I' if m.group(1) == 'PRIMUM' else m.group(1))))

por = {c: None for c in C.CAPS}
for (a, b), c in zip(blocos, cadeia):
    por[c] = (a, b) if por[c] is None else (por[c][0], b)
# trecho de menos de 30 linhas = ruído da programação dinâmica: passa para o capítulo anterior
ant = None
for cap in C.CAPS:
    if por[cap] and por[cap][1] - por[cap][0] < 30 and ant:
        por[ant] = (por[ant][0], por[cap][1])
        por[cap] = None
    elif por[cap]:
        ant = cap
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Ruperto de Deutz, In Leviticum: nenhum trecho sobre Lv {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in cabs if a <= i < b]
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De Trinitate et operibus eius: In Leviticum (2 livros)',
        'Passagem': f'Lv {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de capítulo de Ruperto'),
        'Edição': C.edicao_pl(167, corpo),
        'Fonte': URL,
        'Cobre': 'a leitura espiritual de Ruperto sobre o capítulo (aproximado ±6 linhas nas fronteiras; da primeira à última linha atribuída)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte aproximado por 4-gramas da Nova Vulgata e pelas notas «(Levit. N)» de Migne; o capítulo nunca recua. Os capítulos de Ruperto (L. I–II) '
            'não coincidem com os do Êxodo: o trecho pode abrir com o fim do comentário ao capítulo anterior. Ruperto recapitula o Levítico '
            '(o Pascal do L. I cap. 1, o cântico do L. II) e cita muito fora do capítulo comentado. Texto da PL no Corpus Corporum.')
    C.gravar(cap, 'ruperto-in-leviticum', 'Ruperto de Deutz, De Trinitate: In Leviticum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    if por[cap]:
        a, b = por[cap]
        r = [t for i, t in cabs if a <= i < b]
        print(f'Lv {cap:2d}: linhas {a}-{b}', r[:1], r[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
