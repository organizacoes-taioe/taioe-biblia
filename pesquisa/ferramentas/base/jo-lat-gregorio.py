"""São Gregório Magno, Moralia in Iob (PL 75–76), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-gregorio.py

Textos do Corpus Corporum: Moralia I–XVI = 21427 (PL 75, https://mlat.uzh.ch/browser/cps_2.GreI.Morali) e XVII–XXXV = 8054 (PL 76,
https://mlat.uzh.ch/browser/cps_2.GreI.Morali2); já no cache de outros livros. Migne imprime, na abertura de cada seção, o versículo
comentado («VERS. 5.-- Cumque in orbem…», «IBID.-- …»). O script resolve cada lema pela Nova Vulgata (C.lema), descarta os
lemas fora de ordem de capítulo (subsequência não decrescente mais longa: Gregório vai de capítulo em capítulo, e repete os versículos
só dentro do mesmo capítulo, pelos três sentidos) e corta o texto no primeiro lema de cada capítulo (a abertura de cada livro das
Moralia, com o sumário, vai com o primeiro capítulo de Jó que ele trata). A carta a Leandro e o prefácio (Praefatio) vão no cap. 1.
Não corta pelo versículo (o arquivo traz o capítulo inteiro, com as notas de Migne). Remissões «(Job. N, V)» de Migne nas notas
a OUTRO capítulo de Jó que não o comentado no trecho viram pista (`_pistas-lat-gregorio`), com o livro das Moralia.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-gregorio-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

GRUPO = 'lat-gregorio'
TEXTOS = [(21427, 75, 'https://mlat.uzh.ch/browser/cps_2.GreI.Morali'), (8054, 76, 'https://mlat.uzh.ch/browser/cps_2.GreI.Morali2')]
HD = re.compile(r'^\s*(?:(?:VERS|Vers)\.\s*(\d+)\s*[.,]?\s*-*\s*(.*)|IBID\.\s*-*\s*(.*))$')
LIBER = re.compile(r'^\s*LIBER\s+((?:[A-Z]{3,}\s*)+)')
CAPUT = re.compile(r'^\s*CAPUT\b')
NOTA = re.compile(r'^\s+(\d+): \(([^)\n]*)\)')
NOMES = {'PRIMUS': 1, 'SECUNDUS': 2, 'TERTIUS': 3, 'QUARTUS': 4, 'QUINTUS': 5, 'SEXTUS': 6, 'SEPTIMUS': 7, 'OCTAVUS': 8, 'NONUS': 9, 'DECIMUS': 10,
         'UNDECIMUS': 11, 'DUODECIMUS': 12, 'DECIMUS TERTIUS': 13, 'DECIMUS QUARTUS': 14, 'DECIMUS QUINTUS': 15, 'DECIMUS SEXTUS': 16,
         'DECIMUS SEPTIMUS': 17, 'DECIMUS OCTAVUS': 18, 'DECIMUS NONUS': 19, 'VIGESIMUS': 20, 'VIGESIMUS PRIMUS': 21, 'VIGESIMUS SECUNDUS': 22,
         'VIGESIMUS TERTIUS': 23, 'VIGESIMUS QUARTUS': 24, 'VIGESIMUS QUINTUS': 25, 'VIGESIMUS SEXTUS': 26, 'VIGESIMUS SEPTIMUS': 27,
         'VIGESIMUS OCTAVUS': 28, 'VIGESIMUS NONUS': 29, 'TRIGESIMUS': 30, 'TRIGESIMUS PRIMUS': 31, 'TRIGESIMUS SECUNDUS': 32,
         'TRIGESIMUS TERTIUS': 33, 'TRIGESIMUS QUARTUS': 34, 'TRIGESIMUS QUINTUS': 35}

# linhas de todos os textos juntos: (arquivo, índice, texto)
L, ORIG = [], []
for k, (idno, vol, url) in enumerate(TEXTOS):
    for i, l in enumerate(C.cc_linhas(idno)):
        L.append(l)
        ORIG.append((k, i))
print('linhas', len(L))
# livros das Moralia
livros = []  # (linha, n)
for i, l in enumerate(L):
    m = LIBER.match(l)
    if m and m.group(1).strip() in NOMES and True:
        n = NOMES[m.group(1).strip()]
        if not livros or livros[-1][1] != n:
            livros.append((i, n))
print('livros', len(livros), [n for _, n in livros])


def livro_de(i):
    n = 0
    for j, nn in livros:
        if j <= i:
            n = nn
    return n


# âncoras
anc = []  # (linha, cap, v, nlemma)
for i, l in enumerate(L):
    m = HD.match(l)
    if not m:
        continue
    q = (m.group(2) or m.group(3) or '') + ' ' + ' '.join(L[i + 1:i + 4])
    r = C.lema(q, n=3, palavras=14, minimo=2) or C.lema(q, n=3, palavras=14, minimo=1)
    if r:
        anc.append((i, r[0], r[1]))
print('âncoras', len(anc))
# subsequência não decrescente mais longa dos capítulos
n = len(anc)
best, prev = [1] * n, [-1] * n
for a in range(n):
    for b in range(a):
        if anc[b][1] <= anc[a][1] and best[b] + 1 > best[a]:
            best[a], prev[a] = best[b] + 1, b
fim = max(range(n), key=lambda x: best[x])
seq = []
while fim != -1:
    seq.append(anc[fim])
    fim = prev[fim]
seq.reverse()
print('âncoras aceitas', len(seq), 'descartadas', n - len(seq))
primeira, ultima, vers = {}, {}, {}
for i, c, v in seq:
    primeira.setdefault(c, i)
    ultima[c] = i
    vers.setdefault(c, []).append(v)
caps = sorted(primeira)
print('capítulos com âncora', len(caps), 'faltam', [c for c in C.CAPS if c not in primeira])
FRONT = 0  # começo do texto: carta e prefácio vão no cap. 1


def comeco(c, prox_ant):
    """Linha onde começa o capítulo c: o cabeçalho LIBER entre a última âncora do capítulo anterior e a primeira de c, se houver;
    senão o CAPUT que antecede a primeira âncora; senão a própria âncora."""
    a = primeira[c]
    if prox_ant is not None:
        for j, nn in livros:
            if prox_ant < j <= a:
                return j
    for j in range(a, max(a - 8, 0), -1):
        if CAPUT.match(L[j]):
            return j
        if j < a and (HD.match(L[j])):
            break
    return a


ini = {}
ant = None
for c in caps:
    ini[c] = comeco(c, ultima[ant] if ant else None)
    ant = c
ini[caps[0]] = FRONT
# o capítulo seguinte presente fecha o anterior (capítulo sem âncora no meio: o texto vai ao anterior, anotado)
fimc = {}
for k, c in enumerate(caps):
    fimc[c] = ini[caps[k + 1]] if k + 1 < len(caps) else len(L)


def pecas(a, b):
    """Divide [a,b) nos limites dos dois textos."""
    out, fronteira = [], next(i for i in range(len(L)) if ORIG[i][0] == 1)
    if a < fronteira < b:
        return [(0, a, fronteira), (1, fronteira, b)]
    return [(ORIG[a][0], a, b)]


def limpar(ls):
    return ls


fronteira_global = next(i for i in range(len(L)) if ORIG[i][0] == 1)
resumo = {}
for c in caps:
    a, b = ini[c], fimc[c]
    partes = []
    for k, x, y in pecas(a, b):
        seg = list(L[x:y])
        while seg and not seg[0].strip():
            seg.pop(0)
        while seg and not seg[-1].strip():
            seg.pop()
        if seg and not C.COL_RE.match(seg[0].strip()) and x != fronteira_global:
            col = C.ultima_col(L, x)
            if col:
                seg.insert(0, f'[col. {col}]')
        txt = '\n'.join(seg)
        partes.append((k, txt))
    lb = sorted({livro_de(i) for i in range(a, b, 50)} | {livro_de(a), livro_de(b - 1)}) if b > a else []
    lb = [x for x in lb if x]
    if a == FRONT:
        lb = [x for x in lb if x] or [1]
    corpo = ''
    eds = []
    for k, txt in partes:
        eds.append(C.edicao_pl(TEXTOS[k][1], txt))
        corpo += f'\n\n[{eds[-1]}]\n\n' + txt if len(partes) > 1 else txt
    vs = sorted(set(vers[c]))
    liv = f'livros {lb[0]}' + (f'–{lb[-1]}' if lb[-1] != lb[0] else '') if len(lb) > 1 else f'livro {lb[0]}'
    campos = {
        'Autor': 'São Gregório Magno (c. 540–604)',
        'Obra': 'Moralia in Iob (Expositio in librum beati Iob)',
        'Passagem': f'Jó {c} (Vulgata; aqui o capítulo da Moralia segue a numeração do hebraico/NV, conferido pelo lema); Moralia, {liv}',
        'Edição': '; '.join(eds),
        'Fonte': ' ; '.join(f'{TEXTOS[k][2]} (Corpus Corporum {TEXTOS[k][0]})' for k, _ in partes),
        'Cobre': f'o capítulo inteiro, versículo a versículo (lemas resolvidos: vv. {vs[0]}–{vs[-1]}; ' + ('a Epistola a Leandro e a Praefatio vão aqui; ' if a == FRONT else '') +
                 ('o corte começa no primeiro lema reconhecido (v. %d): os versículos anteriores, se Gregório os comenta, podem estar no fim do capítulo anterior; ' % vs[0] if vs[0] > 1 and a != FRONT else '') + 'corte no primeiro lema do capítulo; as notas de Migne, com as remissões, ficam no texto)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Gregório comenta Jó em três sentidos (histórico, alegórico, moral), por vezes repetindo o versículo; cada seção abre com o versículo (lema). '
            'Corte automático pelos lemas (Nova Vulgata): conferir as bordas. ' + C.NUMERACAO)
    if a == FRONT:
        nota = 'Inclui a Epistola a Leandro e a Praefatio (o plano da obra). ' + nota
    C.gravar(c, 'gregorio-magno-moralia-in-iob', f'São Gregório Magno, Moralia in Iob (Jó {c})', campos, corpo, nota)
    resumo[c] = (b - a, liv, len(vers[c]))
print({c: v[0] for c, v in resumo.items()})
for c in C.CAPS:
    if c not in primeira:
        C.ausente(c, GRUPO, f'Gregório Magno, Moralia: nenhuma seção com lema atribuída a Jó {c} (conferir o texto vizinho: pode estar dentro do trecho do capítulo anterior).')

# pistas: remissões «(Job. N, V)» de Migne a outros capítulos
caps_por_linha = []
for c in caps:
    caps_por_linha.append((ini[c], c))


def cap_da_linha(i):
    r = None
    for a, c in caps_por_linha:
        if a <= i:
            r = c
    return r


REF = re.compile(r'(?<![A-Za-z])Job\.?\s*,?\s*([IVXL]+)\b\.?(?:\s*,?\s*([\d, \-–]+))?')
npistas = 0
for i, l in enumerate(L):
    m = NOTA.match(l)
    if not m:
        continue
    for r in REF.finditer(m.group(2)):
        try:
            cap = C.romano(r.group(1))
        except Exception:
            continue
        if not 1 <= cap <= 42 or cap == cap_da_linha(i):
            continue
        ctx = ''
        for j in range(i, max(0, i - 80), -1):
            k = re.search(r'\[%s\]' % m.group(1), L[j])
            if k:
                ctx = re.sub(r'\s+', ' ', ' '.join(L[max(0, j - 3):j]) + ' ' + L[j][:k.start()])[-230:]
                break
        ref = f'Jó {cap}' + (f',{r.group(2).strip(" ,")}' if r.group(2) else '')
        C.pista(cap, GRUPO, f'Gregório, Moralia, livro {livro_de(i)} (comentando Jó {cap_da_linha(i)}), remissão de Migne «({m.group(2).strip()})» → {ref} (Vulgata; conferir): «…{ctx}» — {TEXTOS[ORIG[i][0]][2]}')
        npistas += 1
print('pistas', npistas)
C.gravar_extras(GRUPO)
C.finalizar()
semcap = [c for c in C.CAPS if c not in primeira]
G.registrar(C, 'jo-lat-gregorio.py', 'Gregório Magno, Moralia in Iob (PL 75–76, Corpus 21427 e 8054)', ['gregorio-magno-moralia-in-iob', '_pistas-lat-gregorio', '_ausentes-lat-gregorio'],
            f'corte pelos lemas «VERS. N» (Nova Vulgata) e não decrescente em capítulo; {len(caps)} capítulos cortados, sem lema: {semcap}; {npistas} remissões «(Job. N)» de Migne como pista')
