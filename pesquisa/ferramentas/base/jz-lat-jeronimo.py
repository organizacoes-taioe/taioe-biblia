"""São Jerônimo, De situ et nominibus locorum Hebraicorum (Liber locorum; PL 23, 859–), entradas «De libro Judicum», por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-jeronimo.py

Jerônimo não escreveu comentário a Juízes. O Onomástico (o de Eusébio, vertido e ampliado por ele; texto 7154 do Corpus Corporum, o mesmo cache de Josué) tem, para cada letra
do alfabeto, uma seção «DE LIBRO JUDICUM» (11 seções, duas grafias: «De libro Judicum» e «De Judicum libro»): as entradas não trazem o versículo, e a atribuição ao capítulo é AUTOMÁTICA, pelo nome do lugar (primeira palavra da entrada) que aparece
no texto da Nova Vulgata de Juízes; homônimos entram em cada capítulo em que o nome ocorre (até 8) e o que não casa vai para a pista do Jz 1. Grava juizes/<ccc>/base/jeronimo-de-situ-locorum.md.
Passagens de Jerônimo em outras obras (Cartas etc.) não foram cortadas: ver as pistas (conferir a passagem antes de usar).
"""
import difflib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

TXT = {7154: C.cc_linhas(7154)}
# ------------------------------------------------------------------ De situ et nominibus locorum Hebraicorum
L = TXT[7154]
CAB = re.compile(r'^\s+DE [A-Z ]+\.?\s*$')
JOS = re.compile(r'^\s+DE (LIBRO JUDICUM|JUDICUM LIBRO)\.?\s*$')
secoes = []
i = 0
while i < len(L):
    if JOS.match(L[i]):
        j = i + 1
        while j < len(L) and not CAB.match(L[j]) and not re.match(r'^\s+INCIPIT', L[j]):
            j += 1
        secoes.append((i + 1, j))
        i = j
    else:
        i += 1
ENTRADA = re.compile(r'^(?:\d+\s+)?([A-ZÆ][a-zæœ]+(?: [A-Z][a-zæœ]+)?)(?:,| \(|:|\.)')
entradas = []  # (headword, a, b)
for a, b in secoes:
    atual = None
    for k in range(a, b):
        m = ENTRADA.match(L[k])
        if m and not L[k].startswith('_'):
            if atual:
                entradas.append((atual[0], atual[1], k))
            atual = (m.group(1), k)
    if atual:
        entradas.append((atual[0], atual[1], b))


def nrm(w):
    w = C.sem_acento(w).lower().replace('j', 'i').replace('v', 'u').replace('æ', 'e').replace('œ', 'e')
    w = re.sub(r'ph', 'f', w)
    return re.sub(r'h', '', w)


vul = C.vulgata()
palavras = {}
for cap, vs in vul.items():
    for v, t in vs.items():
        for w in re.findall(r'[A-Za-zÀ-ÿ]+', t):
            if w[0].isupper():
                palavras.setdefault(nrm(w), set()).add(cap)
STOP = {'in', 'est', 'et', 'non', 'ex', 'de', 'ad', 'hic', 'haec', 'sed', 'eum', 'ea', 'cum', 'quae'}
por_cap_o = {c: [] for c in C.CAPS}
sem = []
for hw, a, b in entradas:
    caps = sorted(palavras.get(nrm(hw.split()[0]), set()) | palavras.get(nrm(hw.replace(' ', '')), set()))
    if not caps and len(nrm(hw.split()[0])) >= 4:   # grafia de Jerônimo ≠ Nova Vulgata: parecidos (difflib ≥ 0,8) entram
        for w in difflib.get_close_matches(nrm(hw.split()[0]), list(palavras), n=2, cutoff=0.8):
            caps = sorted(set(caps) | palavras[w])
    seg = C.cortar(L, a, b)
    if caps and len(caps) <= 8:
        for c in caps:
            por_cap_o[c].append((a, hw, seg))
    else:
        sem.append((hw, a, bool(caps)))
for cap in C.CAPS:
    es = por_cap_o[cap]
    if not es:
        continue
    corpo = '\n\n'.join(f'**[{hw}]**\n\n{s}' for a, hw, s in sorted(es))
    campos = {
        'Autor': 'São Jerônimo (c. 347–420), vertendo e ampliando o Onomástico de Eusébio',
        'Obra': 'De situ et nominibus locorum Hebraicorum (Liber locorum): entradas «De libro Judicum»',
        'Passagem': f'Jz {cap}; entradas cujo nome de lugar aparece em Jz {cap} na Nova Vulgata',
        'Edição': C.edicao_pl(23, corpo) + ' (Migne, Patrologia Latina 23; texto revisto do Corpus Corporum)',
        'Fonte': 'https://mlat.uzh.ch/php_modules/download.php?idno=7154&type=file-txt (Corpus Corporum, idno 7154)',
        'Cobre': 'identificação, localização e tradução dos nomes de lugar de Juízes que Jerônimo registrou (distâncias de Eleutherópolis, Aelia etc.)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Atribuição AUTOMÁTICA (mais, quando o nome não casa exatamente, o nome mais parecido da Nova Vulgata, com razão ≥ 0,8, p. ex. «Laisa» ≈ «Lais»): a entrada vai para o capítulo em que o nome do lugar (a primeira palavra da entrada, normalizada) aparece no texto da Nova Vulgata de Juízes; '
            'pode haver homônimos (um mesmo nome em vários capítulos: a entrada se repete em cada um) e a ortografia de Jerônimo difere da Nova Vulgata, de modo que faltam entradas. '
            'As entradas das seções «De libro Judicum» das letras do alfabeto de Migne estão no texto de origem, na ordem alfabética de cada seção.')
    C.gravar(cap, 'jeronimo-de-situ-locorum', 'São Jerônimo, De situ et nominibus locorum Hebraicorum (entradas de Juízes)', campos, corpo, nota)
    print(f'  Onomástico, Jz {cap:2d}: {len(es)} entradas')
if sem:
    resumo = '; '.join(f'{hw}' for hw, a, com in sem[:60])
    for cap in (1,):
        C.pista(cap, 'jeronimo', f'Jerônimo, De situ (PL 23, 859–; idno 7154), seções «De libro Judicum»: {len(sem)} entradas sem capítulo atribuído automaticamente (nome não achado na NV de Juízes, ou presente em mais de 8 capítulos): ' + resumo + ('…' if len(sem) > 60 else ''))
print(f'Onomástico: {len(secoes)} seções, {len(entradas)} entradas, {len(sem)} sem capítulo')


C.gravar_extras('jeronimo')
C.finalizar()
