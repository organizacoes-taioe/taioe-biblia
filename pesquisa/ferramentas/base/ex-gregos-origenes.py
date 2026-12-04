"""Orígenes, textos GREGOS sobre o Êxodo (khazarzar, «Ψηφιακή Πατρολογία»), por capítulo do Êxodo (NV): quatro obras pequenas.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-gregos-origenes.py

Baixa UMA vez de https://khazarzar.skeptik.net/pgm/PG_Migne/Origenes_PG%2011-17/ (cache: origenes-{adn,frag,hom,sel}-ex.pdf; ficam):
- «Adnotationes in Exodum» (PG 17, 16): quatro escólios: Êx 15,25 (Deus põe à prova «para o bem»), 20,4 (ídolo × semelhança), 28,30 (o sumo sacerdote) e 31,1 (os quarenta dias).
- «Selecta in Exodum» (PG 12, 281–296): glosas de cadeia lemma por lemma; cortadas à mão pelos lemas e conferidas pela LXX (APROXIMADO nas pontas):
  Êx 3,21-22 e 7,14 (o coração pesado de Faraó) → 3, 7; o cordeiro (12,3) → 12; Sucot/Etam/Fi-Hairot (13,20; 14,2) → 13, 14; o sábado e o maná (16,23) → 16; a rocha (17,6) → 17;
  a visita da iniquidade dos pais (20,5) → 20; 20,3/19,21 → 19, 20; Êx 21,6 → 21; as festas (23,14-19) → 23.
- «Fragmenta ex commentariis in Exodum» (PG 12, 264–280): sobre o endurecimento do coração de Faraó (Êx 4,21; 7,3.13; 9,12.29; 10,1; Rm 9). Inteiro em Êx 7, 9 e 4; pista nos outros.
- «Homiliae in Exodum» (fragmentos gregos, paginação da GCS 29, pp. 217–230): Êx 18,5 («junto ao monte de Deus») e o Decálogo (Êx 20,2-6).
O texto completo das homilias é o latim de Rufino (outro script, `ex-latinos-*`). Escólios de cadeia: atribuição incerta. Orígenes não é santo: escrever «Orígenes».
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

PASTA = 'Origenes_PG 11-17'
U = {n: C.khazarzar_url(PASTA, f) for n, f in [('adn', 'Adnotationes in Exodum.pdf'), ('frag', 'Fragmenta ex commentariis in Exodum.pdf'),
                                                ('hom', 'Homiliae in Exodum.pdf'), ('sel', 'Selecta in Exodum.pdf')]}
RODAPE = re.compile(r'Ερευνητικό έργο:.*?(?:πηγή προέλευσής του\.|\n)', re.S)


def linhas(n):
    C.baixar(U[n], f'origenes-{n}-ex.pdf', minimo=500)
    L = C.pdf_texto(f'origenes-{n}-ex.pdf').split('\n')
    out = []
    for l in L:
        if l.startswith('Ερευνητικό έργο') or l.startswith('Εργαστήριο') or l.startswith('Χρηµατοδότηση') or l.startswith('Πανεπιστήµιο') or l.startswith('Επιτρέπεται'):
            continue
        out.append(unicodedata.normalize('NFC', l))
    return out


por = {c: [] for c in C.CAPS}  # cap -> [(obra, ref, texto)]

# ---------------------------------------------------------------- Adnotationes
A = re.sub(r'\s+', ' ', ' '.join(linhas('adn')[2:])).strip()
m = [x.start() for x in re.finditer(r'ΚΕΦ\.', A)]
assert len(m) == 4, m
ca, cb, cc, cd = [A[x:y].strip() for x, y in zip(m, m[1:] + [len(A)])]
por[15].append(('Adnotationes in Exodum (PG 17, 16)', 'ΚΕΦ. ΙΕʹ, στίχ. κεʹ (Êx 15,25: «ali Deus lhes pôs prescrições e juízos e ali os pôs à prova»)', ca))
por[20].append(('Adnotationes in Exodum (PG 17, 16)', 'ΚΕΦ. Κʹ, στίχ. δʹ (Êx 20,4: «não farás para ti ídolo»: ídolo × semelhança)', cb))
por[28].append(('Adnotationes in Exodum (PG 17, 16)', 'ΚΕΦ. ΚΗʹ, στίχ. λʹ (Êx 28,30 LXX = 28,29-30 NV: o sumo sacerdote, por diante e por trás, como um escudo)', cc))
por[31].append(('Adnotationes in Exodum (PG 17, 16)', 'ΚΕΦ. ΛΑʹ, στίχ. αʹ (Êx 31,18 e a lei dada em quarenta dias; «e o Senhor falou a Moisés»)', cd))

# ---------------------------------------------------------------- Selecta (PG 12): unidades por linhas do texto extraído
S = linhas('sel')
fim = len(S)
UN = [(2, 28, [3, 7], 'Êx 3,21-22 e 7,14 (a graça diante dos egípcios; «o coração de Faraó está pesado»; a vara que engole as varas dos magos)'),
      (28, 116, [12], 'Êx 12 (o cordeiro de um ano, o sangue nos umbrais, a Páscoa)'),
      (116, 134, [13, 14], 'Êx 13,20 e 14,2 (Sucot, Etam, Fi-Hairot em frente de Beelsefon)'),
      (134, 146, [16], 'Êx 16,23 («este é o que o Senhor disse: sábado, repouso santo»)'),
      (146, 161, [17], 'Êx 17,6 («ferirás a rocha»)'),
      (161, 231, [20], 'Êx 20,5 (visito a iniquidade dos pais nos filhos; «os teus pais» e o Maligno)'),
      (231, 236, [19, 20], 'Êx 20,3 / 19,21 («não terás outros deuses»; «desce e dá testemunho ao povo»)'),
      (236, 239, [21], 'Êx 21,6 («seu senhor o levará ao tribunal de Deus»)'),
      (239, fim, [23], 'Êx 23,14-19 (as festas: os ázimos, as primícias, a colheita)')]
for a, b, caps, ref in UN:
    t = re.sub(r'\s+', ' ', ' '.join(S[a:b])).strip()
    for cap in caps:
        por[cap].append(('Selecta in Exodum (PG 12, 281–296)', ref, t))

# ---------------------------------------------------------------- Fragmenta (PG 12, 264–280)
F = re.sub(r'\s+', ' ', ' '.join(linhas('frag')[2:])).strip()
for cap, ref in [(7, 'Êx 7,3.13 e 9,12 («endureci o coração de Faraó»), inteiro'), (9, 'Êx 9,12.29 («para que saibas que a terra é do Senhor»), inteiro'),
                 (4, 'Êx 4,21 («eu endurecerei o coração de Faraó»), inteiro')]:
    por[cap].append(('Fragmenta ex commentariis in Exodum (PG 12, 264–280)', ref + '; o fragmento trata de todo o endurecimento do coração de Faraó (Êx 4–14) e de Rm 9', F))
for cap in (10, 11, 14):
    C.pista(cap, 'gregos-origenes', 'Orígenes (grego), Fragmenta ex commentariis in Exodum (PG 12, 264–280): sobre o endurecimento do coração de Faraó (Êx 10,1.20.27; 11,10; 14,4.8), '
            'o texto inteiro está em exodo/007/base/origenes-escolios-gregos-exodo.md.')
C.pista(12, 'gregos-origenes', 'Orígenes (grego), Fragmenta ex commentariis in Exodum: cita Êx 12,38 («uma multidão mista subiu com eles»); texto em exodo/007/base/origenes-escolios-gregos-exodo.md.')

# ---------------------------------------------------------------- Homiliae (fragmentos gregos; paginação da GCS 29)
H = linhas('hom')
H1 = re.sub(r'\s+', ' ', ' '.join(H[1:10])).strip()
H2 = re.sub(r'\s+', ' ', ' '.join(H[10:])).strip()
por[18].append(('Homiliae in Exodum (fragmento grego, GCS 29, pp. 217–218)', 'Êx 18,5 («Moisés estava acampado junto ao monte de Deus»: o povo livre da servidão só chega ao monte de Deus)', H1))
por[20].append(('Homiliae in Exodum (fragmentos gregos, GCS 29, pp. 221–230)', 'Êx 20,2-6 (o Decálogo: «eu sou o Senhor teu Deus», os ídolos, o Deus zeloso; com citações de Os 2 e 2Cor 6)', H2))

n_arq = 0
for cap in C.CAPS:
    partes = por[cap]
    if not partes:
        C.ausente(cap, 'gregos-origenes', 'Orígenes, textos gregos sobre o Êxodo (Adnotationes, Selecta, Fragmenta, Homiliae): nenhum trecho deste capítulo.')
        continue
    corpo = '\n\n'.join(f'**[{obra}; {ref}]**\n\n{t}' for obra, ref, t in partes)
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253)',
        'Obra': 'Adnotationes, Selecta e Fragmenta ex commentariis in Exodum; fragmentos gregos das Homiliae in Exodum',
        'Passagem': f'Êx {cap}; ' + '; '.join(o for o, r, t in partes),
        'Edição': 'PG 12, 264–296 (Selecta, Fragmenta); PG 17, 16 (Adnotationes); Homiliae: GCS 29 (Baehrens 1920), pp. 217–230',
        'Fonte': ', '.join(sorted(set(u for k, u in U.items()))) if False else 'https://khazarzar.skeptik.net/pgm/PG_Migne/Origenes_PG%2011-17/ (Adnotationes, Fragmenta, Homiliae, Selecta in Exodum.pdf)',
        'Cobre': 'os escólios e fragmentos gregos que tratam deste capítulo; corte da Selecta por lemas (APROXIMADO nas pontas)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Escólios de cadeia (Selecta, Adnotationes): atribuição a Orígenes incerta; no site, «Orígenes (escólio grego)». O texto completo das homilias sobre o Êxodo é o latim de Rufino '
            '(script latino do grupo de Orígenes). A pesquisa do capítulo deve cortar o trecho do capítulo. O fragmento sobre o endurecimento de Faraó entra inteiro em Êx 4, 7 e 9. '
            'Os números soltos nas Homiliae (217…230) são páginas da GCS 29.')
    C.gravar(cap, 'origenes-escolios-gregos-exodo', 'Orígenes, escólios e fragmentos gregos sobre o Êxodo', campos, corpo, nota)
    n_arq += 1
    print(f'Êx {cap:2d}: ' + '; '.join(o.split(' (')[0] for o, r, t in partes))
print(n_arq, 'arquivos')
C.gravar_extras('gregos-origenes')
C.finalizar()
