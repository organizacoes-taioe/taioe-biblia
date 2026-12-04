"""Ruperto de Deutz, De Trinitate et operibus eius: In Exodum (4 livros, PL 167, 565–~744), cortado por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-ruperto.py

Baixa UMA vez o texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO; a Bíblia inteira de Ruperto, ~93 mil linhas;
cache `cc_10873.txt`). O «In Exodum» vai das linhas «IN EXODUM COMMENTARIORUM» até o início do Levítico, em 4 livros (I: Êx 1–12; II: 12–19, o cântico;
III: 15–34; IV: 25–40), com capítulos próprios (I: 40; II: 38; III: 46; IV: 44) de título por assunto, leitura espiritual, não versículo a versículo.
Corte como em Rábano (ver ex-lat-rabano.py e _exodo_lat.py): blocos de ~6 linhas pontuados por 4-gramas da Nova Vulgata do Êxodo, reforço pelas notas
«(Exod. N)» de Migne, capítulo nunca recua (programação dinâmica). APROXIMADO nas fronteiras. Ruperto cita em «…» e conta o Êxodo em ordem.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C
import _exodo_lat as G

URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO'
GRUPO = 'latinos-ruperto'
L = C.cc_linhas(10873)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN EXODUM COMMENTARIORUM', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+(IN )?LIBER PRIMUS\.\[2118\]|^\s+IN LEVITICUM', l))
print('Êxodo de Ruperto: linhas', a0, a1)
cadeia, blocos, n_ref = G.cortar_por_lema(L, a0, a1)
print(n_ref, 'notas-âncora;', len(blocos), 'blocos')

cabs, liv = [], 'I'
for i in range(a0, a1):
    m = re.match(r'^\s+(?:IN EXODUM )?LIBER (\w+)\.', L[i])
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
        C.ausente(cap, GRUPO, f'Ruperto de Deutz, In Exodum: nenhum trecho sobre Êx {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in cabs if a <= i < b]
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De Trinitate et operibus eius: In Exodum (4 livros)',
        'Passagem': f'Êx {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de capítulo de Ruperto'),
        'Edição': C.edicao_pl(167, corpo),
        'Fonte': URL,
        'Cobre': 'a leitura espiritual de Ruperto sobre o capítulo (aproximado ±6 linhas nas fronteiras; da primeira à última linha atribuída)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte aproximado por 4-gramas da Nova Vulgata e pelas notas «(Exod. N)» de Migne; o capítulo nunca recua. Os capítulos de Ruperto (L. I–IV) '
            'não coincidem com os do Êxodo: o trecho pode abrir com o fim do comentário ao capítulo anterior. Ruperto recapitula o Êxodo '
            '(o Pascal do L. I cap. 1, o cântico do L. II) e cita muito fora do capítulo comentado. Texto da PL no Corpus Corporum.')
    C.gravar(cap, 'ruperto-in-exodum', 'Ruperto de Deutz, De Trinitate: In Exodum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    if por[cap]:
        a, b = por[cap]
        r = [t for i, t in cabs if a <= i < b]
        print(f'Êx {cap:2d}: linhas {a}-{b}', r[:1], r[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
