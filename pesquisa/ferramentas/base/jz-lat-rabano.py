"""Rábano Mauro, Commentaria in librum Judicum (PL 108, 1107–1200 aprox.; 2 livros, 21 + 21 capítulos próprios, versículo a versículo), cortado por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-rabano.py

Baixa UMA vez o texto 8895 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiJ2) e grava juizes/<ccc>/base/rabano-commentaria-in-librum-iudicum.md.
Como corta (o mesmo método de Juízes, _juizes_lat.cortar_por_lema): o versículo comentado vem em texto corrido; blocos de ~6 linhas, cada bloco pontuado por capítulo pelos
4-gramas da Nova Vulgata de Juízes e por palavras-chave (KW_LAT), as notas «(Judic. N)» de Migne dão reforço, e o capítulo nunca recua (programação dinâmica).
Limites: cada «caput» de Rábano tem uma faixa de capítulos de Juízes lida no título (tabela FAIXAS); dentro dela a programação dinâmica decide. O comentário de Rábano NÃO tem Jz 17–18 e traz só um resumo (caput XXI, 40 linhas) de Jz 19–21. Aproximado nas fronteiras (±6 linhas) e em Jz 10–12 (um só caput de ~700 linhas).
Rábano é compilação (Agostinho, Jerônimo, Josefo, Isidoro, Gregório, Beda; marcas «[Ex Augustino.]» ficam no texto).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C
import _juizes_lat as G

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiJ2'
GRUPO = 'latinos-rabano'
L = C.cc_linhas(8895)
CAPS_R = [(i, l) for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(CAPS_R) == 35, len(CAPS_R)
# faixa de capítulos de Juízes de cada «caput» de Rábano (L. I: 14 caput; L. II: 21), lida nos títulos dele:
# L. I: 1–4 → Jz 1 (Judá, Caleb, Axa, os jebuseus); 5–8 → Jz 2 (o anjo em Bochim, a morte de Josué, os juízes); 9–11 → Jz 3 (Otoniel, Aod, Samgar);
# 12 → Jz 4 (Débora e Baraque); 13 → Jz 5 (o cântico); 14 → Jz 6,1-6 (Madiã). L. II: 1–3 → Jz 6; 4–7 → Jz 7; 8–10 → Jz 8; 11–13 → Jz 9;
# 14 → Jz 10 (Tola e Jair); 15 → Jz 10–11 (Amon, Jefté; Jz 12 não é comentado); 16 → Jz 13; 17 → Jz 15 (a esposa de Sansão tomada; Jz 14 sem comentário próprio); 18 → Jz 15; 19–20 → Jz 16;
# 21 → Jz 19–21 (resumo da vingança contra Benjamim; o comentário de Rábano termina aí e NÃO tem Jz 17–18)
FAIXAS = [(1, 1)] * 4 + [(2, 2)] * 4 + [(3, 3)] * 3 + [(4, 4), (5, 5), (6, 6)] + \
         [(6, 6)] * 3 + [(7, 7)] * 4 + [(8, 8)] * 3 + [(9, 9)] * 3 + [(10, 10), (10, 11), (13, 13), (15, 15), (15, 15), (16, 16), (16, 16), (19, 21)]
assert len(FAIXAS) == 35, len(FAIXAS)
lim = [(i - 3, lo, hi) for (i, _), (lo, hi) in zip(CAPS_R, FAIXAS)]
cadeia, blocos, n_ref = G.cortar_por_lema(L, 0, len(L), N=21, limites=lim, usar_kw=True)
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
        C.ausente(cap, GRUPO, f'Rábano Mauro, Commentaria in librum Judicum: nenhum trecho sobre Jz {cap}' + (' (o comentário não vai além de Jefté e a filha em Jz 11; Jz 12 sem comentário)' if cap == 12 else ' (o casamento e o enigma de Sansão não têm caput próprio; só aparecem de passagem no caput XVI–XVII)' if cap == 14 else ' (o comentário de Rábano não tem Jz 17–18)' if cap in (17, 18) else '') + '.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in cabs if a - 4 <= i < b]
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in librum Judicum (compilação, 2 livros)',
        'Passagem': f'Jz {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de capítulo de Rábano'),
        'Edição': C.edicao_pl(108, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário, versículo a versículo, ao capítulo (aproximado ±6 linhas nas fronteiras; da primeira à última linha atribuída)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte aproximado por 4-gramas da Nova Vulgata (o versículo comentado vem em texto corrido) e pelas notas «(Judic. N)» de Migne; o capítulo nunca recua. '
            'Os capítulos de Rábano (L. I–II) não coincidem com os de Juízes; o trecho pode abrir com o fim do comentário ao capítulo anterior. '
            'Compilação: marcas «[Ex Origene.]», «[Ex Augustino.]» etc. ficam no texto. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]» e as notas de Migne.')
    C.gravar(cap, 'rabano-commentaria-in-librum-iudicum', 'Rábano Mauro, Commentaria in librum Judicum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    if por[cap]:
        a, b = por[cap]
        rs = [t for i, t in cabs if a - 4 <= i < b]
        print(f'Jz {cap:2d}: linhas {a}-{b}', rs[:1], rs[-1:])
C.pista(20, GRUPO, 'Rábano, Commentaria in Judicum, L. II caput XXI («De ultione stupri in Benjaminitas», 40 linhas): único resumo de Jz 19–21; por isso o arquivo de Jz 20 traz o trecho todo, que vale também para Jz 19 e 21')
C.gravar_extras(GRUPO)
C.finalizar()
