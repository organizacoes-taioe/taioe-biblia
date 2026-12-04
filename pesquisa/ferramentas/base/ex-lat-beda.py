"""Beda: (1) De tabernaculo et vestibus sacerdotum (PL 91, 393–498; 3 livros; Êx 24,12–30,21 aprox.), autêntico; (2) Commentarii in Pentateuchum, «Explanatio in
secundum librum Mosis» (Êxodo; PL 91, 285–336), atribuído a Beda em Migne mas de autoria duvidosa (compilação que mistura Isidoro e Rábano); por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-beda.py

Baixa UMA vez os textos 8463 (De tabernaculo) e 8461 (Commentarii in Pentateuchum) do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.Beda.DeTaEt e
https://mlat.uzh.ch/browser/cps_2.Beda.CoInPe) e grava exodo/<ccc>/base/beda-de-tabernaculo.md e beda-comentarios-pentateuco-exodo.md.
(1) Os capítulos do De tabernaculo têm título por assunto («Descriptio arcae»); a tabela MAPA_T dá o capítulo do Êxodo de cada um (L. I: Êx 24–25;
L. II: Êx 26–27; L. III: Êx 27–30; as vestes, Êx 28, vêm antes do altar do incenso, Êx 30). O livro III termina no lavabo (Êx 30,17-21).
(2) O «Explanatio in secundum librum Mosis» tem cabeçalhos «CAPUT n» que são capítulos do Êxodo (numeração da Vulgata) mas faltam muitos (I–X, XIII–XX,
XXV–XXVII, XXXII–XXXIV); o texto entre dois cabeçalhos é posto entre os dois capítulos pelo mesmo método de Rábano (4-gramas da NV, programação dinâmica
com os limites dados pelos cabeçalhos e as palavras-chave KW_LAT dos capítulos). Aproximado nos intervalos longos (Êx 10–13, 20–25, 27–32).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C
import _exodo_lat as G

GRUPO = 'latinos-beda'
URL_T = 'https://mlat.uzh.ch/browser/cps_2.Beda.DeTaEt'
URL_P = 'https://mlat.uzh.ch/browser/cps_2.Beda.CoInPe'

# ---------------------------------------------------------------- (1) De tabernaculo
LT = C.cc_linhas(8463)
ini = []  # (linha, livro, cap)
liv = None
for i, l in enumerate(LT):
    m = re.match(r'^\s+LIBER (PRIMUS|SECUNDUS|TERTIUS)\.', l)
    if m:
        liv = {'PRIMUS': 1, 'SECUNDUS': 2, 'TERTIUS': 3}[m.group(1)]
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\.?', l)
    if m and liv:
        ini.append((i, liv, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))))
assert [(x[1], x[2]) for x in ini] == [(1, n) for n in range(1, 10)] + [(2, n) for n in range(1, 14)] + [(3, n) for n in range(1, 15)], [(x[1], x[2]) for x in ini]
fim = {(l, c): (ini[k + 1][0] if k + 1 < len(ini) else len(LT)) for k, (i, l, c) in enumerate(ini) for _ in [0]}
MAPA_T = {
    (1, 1): [24], (1, 2): [24], (1, 3): [25], (1, 4): [25], (1, 5): [25], (1, 6): [25], (1, 7): [25], (1, 8): [25], (1, 9): [25],
    (2, 1): [26], (2, 2): [26], (2, 3): [26], (2, 4): [26], (2, 5): [26], (2, 6): [26], (2, 7): [26], (2, 8): [26], (2, 9): [26], (2, 10): [26],
    (2, 11): [27], (2, 12): [27], (2, 13): [27, 38],
    (3, 1): [27], (3, 2): [28], (3, 3): [28], (3, 4): [28], (3, 5): [28], (3, 6): [28], (3, 7): [28], (3, 8): [28], (3, 9): [28], (3, 10): [28],
    (3, 11): [30], (3, 12): [30], (3, 13): [30], (3, 14): [30],
}
APROX_T = {(2, 1), (2, 13), (3, 1), (3, 10)}
por = {c: [] for c in C.CAPS}
for (i, l, c) in ini:
    for cap in MAPA_T[(l, c)]:
        por[cap].append((i, l, c))
RO = {1: 'I', 2: 'II', 3: 'III'}
n1 = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Beda, De tabernaculo et vestibus sacerdotum: não trata de Êx {cap} (só Êx 24–30, 38).')
        continue
    partes = [(f'L. {RO[l]}, cap. {c}', C.cortar(LT, i, fim[(l, c)])) for i, l, c in por[cap]]
    corpo = '\n\n'.join(f'**[Beda, De tabernaculo, {r}]**\n\n{t}' for r, t in partes)
    ap = [r for (i, l, c), (r, t) in zip(por[cap], partes) if (l, c) in APROX_T]
    campos = {
        'Autor': 'São Beda, o Venerável (c. 673–735)',
        'Obra': 'De tabernaculo et vestibus sacerdotum (3 livros)',
        'Passagem': f'Êx {cap}; ' + ', '.join(r for r, t in partes),
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL_T,
        'Cobre': 'os capítulos de Beda sobre as peças do tabernáculo e das vestes que o Êxodo descreve neste capítulo; corte por título' + ('; aproximado em ' + ', '.join(ap) if ap else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Obra autêntica de Beda (c. 721-725), dirigida ao tabernáculo do deserto, versículo a versículo mas com os capítulos próprios dele (os títulos dizem a peça). '
            'Bede cita a Vulgata. Texto da PL no Corpus Corporum, com colunas «[col. …]» e as notas de Migne («(Exod. XXV)»). '
            'O corte é por título do capítulo de Beda, inteiro em cada capítulo do Êxodo indicado.')
    C.gravar(cap, 'beda-de-tabernaculo', 'São Beda, De tabernaculo et vestibus sacerdotum', campos, corpo, nota)
    n1 += 1
print('De tabernaculo:', n1, 'arquivos')

# ---------------------------------------------------------------- (2) Commentarii in Pentateuchum, Êxodo
LP = C.cc_linhas(8461)
a0 = next(i for i, l in enumerate(LP) if 'SECUNDUM LIBRUM MOSIS' in l and 'EXPLANATIO' in l)
a1 = next(i for i, l in enumerate(LP) if i > a0 and 'TERTIUM LIBRUM MOSIS' in l)
heads = []
for i in range(a0, a1):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\.?', LP[i])
    if m:
        heads.append((i, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))))
lim = []
for k, (i, n) in enumerate(heads):
    prox = heads[k + 1][1] if k + 1 < len(heads) else 40
    lim.append((i, n, max(n, prox - 1) if k + 1 < len(heads) else 40))
lim.insert(0, (a0, 1, 1))
cadeia, blocos, n_ref = G.cortar_por_lema(LP, a0, a1, limites=lim, usar_kw=True)
porp = {c: None for c in C.CAPS}
for (a, b), c in zip(blocos, cadeia):
    porp[c] = (a, b) if porp[c] is None else (porp[c][0], b)
n2 = 0
for cap in C.CAPS:
    if not porp[cap]:
        C.ausente(cap, GRUPO, f'Beda (atribuído), Commentarii in Pentateuchum, Êxodo: nenhum trecho sobre Êx {cap}.')
        continue
    a, b = porp[cap]
    corpo = C.cortar(LP, a, b)
    cs = [n for i, n in heads if a <= i < b]
    campos = {
        'Autor': 'Beda (atribuído em PL 91; autoria duvidosa)',
        'Obra': 'Commentarii in Pentateuchum: Explanatio in secundum librum Mosis (Êxodo)',
        'Passagem': f'Êx {cap}; ' + (('cabeçalhos «CAPUT ' + ', '.join(map(str, cs)) + '» de Beda') if cs else 'continuação, sem cabeçalho de capítulo'),
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL_P,
        'Cobre': 'o trecho do comentário sobre o capítulo (aproximado: entre dois cabeçalhos «CAPUT n» o texto é repartido pelos versículos citados)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação atribuída a Beda na PL 91, de autoria duvidosa (mistura Isidoro e Rábano); NÃO é o Beda autêntico. Cabeçalhos «CAPUT n» na numeração da Vulgata; '
            'corte aproximado por 4-gramas da Nova Vulgata entre os cabeçalhos. Leitura alegórica. Texto da PL no Corpus Corporum.')
    C.gravar(cap, 'beda-comentarios-pentateuco-exodo', 'Beda (atribuído), Commentarii in Pentateuchum: Êxodo', campos, corpo, nota)
    n2 += 1
print('Pentateuco-Êxodo:', n2, 'arquivos;', n_ref, 'âncoras')
for cap in C.CAPS:
    if porp[cap]:
        print(f'  Êx {cap:2d}: {porp[cap]}')
C.pista(3, GRUPO, 'Beda autêntico: não há comentário contínuo ao Êxodo; só De tabernaculo (Êx 24–30), De templo Salomonis e as Homilias. Ver também Beda, Hexaemeron e In Marcum/Lucam (Êx 3,6; 16; 20).')
C.pista(12, GRUPO, 'Beda, De ratione temporum (cap. 11?) e De celebratione Paschae (PL 90, PL 94): a Páscoa judaica e o cômputo (Êx 12,2.6); não conferidos.')
C.gravar_extras(GRUPO)
C.finalizar()
