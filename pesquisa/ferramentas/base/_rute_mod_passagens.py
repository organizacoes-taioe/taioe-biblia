"""Auxiliar do grupo `modernos` (Rute): passagens de obras latinas que citam o Rute, cortadas por parágrafo, por capítulo.

Dois sinais, como em js-lat-ambrosio.py: (1) notas de Migne «N: (Ruth I, 16)» (capítulo da Vulgata, sem conversão: Rt tem a mesma divisão;
a nota aponta o parágrafo onde está a chamada [N]); (2) palavras-chave (regex por capítulo). O corte é o parágrafo (bloco entre linhas em branco, com o bloco
de notas que o segue), limitado a ~3500 caracteres em volta do achado: APROXIMADO. Máximo de `por_obra` trechos por (capítulo, obra), notas primeiro.
"""
import glob, os, re, shutil
import _rute_comum as C

NOTA = re.compile(r'^\s+(\d+): \((?:Ruth|Rut|Ruth\.|Rth)\.?,?\s*([IVXL]+)\.?\s*,?\s*([^)]*)\)')
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
OUTROS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache')  # caches de outros livros (só leitura)
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache do Rute (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(C.RAIZ, 'cache', '*', nome)) + glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    return cap  # Rt: NV, Vulgata e LXX com a mesma divisão de capítulos


def chunk(L, i):
    a = i
    while a > 0 and L[a - 1].strip():
        a -= 1
    b = i
    while b + 1 < len(L) and L[b + 1].strip():
        b += 1
    j = b + 1
    while j < len(L) and not L[j].strip():
        j += 1
    if j < len(L) and NOTA_RE.match(L[j]):
        k = j
        while k + 1 < len(L) and L[k + 1].strip():
            k += 1
        b = k
    return a, b


def recorte(L, a, b, i, limite=3500):
    """Linhas a..b, se couberem; senão a janela de ~limite caracteres em volta da linha i."""
    tam = sum(len(x) + 1 for x in L[a:b + 1])
    if tam <= limite:
        return a, b
    x, y, soma = i, i, len(L[i])
    while soma < limite and (x > a or y < b):
        if x > a:
            x -= 1
            soma += len(L[x]) + 1
        if y < b and soma < limite:
            y += 1
            soma += len(L[y]) + 1
    return x, y


def achar(obras, regras, por_obra=6, ignorar=()):
    """obras: {idno: (nome, vol)}; regras: [(cap, regex)]. Devolve {cap: [(idno, a, b, via, desc)]}."""
    out = {}
    for idno, (nome, vol) in obras.items():
        L = garantir(idno)
        achados = {}
        for i, l in enumerate(L):
            cap, via, ancora = None, 'palavra-chave', i
            m = NOTA.match(l)
            if m:
                c0 = C.romano(m.group(2))
                v = re.match(r'(\d+)', m.group(3))
                cap = converter(c0, int(v.group(1)) if v else None)
                via = 'nota de Migne'
                ancora = next((j for j in range(i, max(0, i - 80), -1) if f'[{m.group(1)}]' in L[j] and not NOTA_RE.match(L[j])), None)
                if ancora is None:
                    continue
            elif re.match(r'^\s+\d+: \(', l) or NOTA_RE.match(l):
                continue
            else:
                if EXCL.search(l):
                    continue
                for c, p in regras:
                    if re.search(p, l, flags=re.I):
                        cap = c
                        break
            if cap not in C.CAPS:
                continue
            a, b = chunk(L, ancora)
            a, b = recorte(L, a, b, ancora)
            achados.setdefault(cap, []).append((0 if via == 'nota de Migne' else 1, a, b, via))
        for cap, lst in achados.items():
            vistos, escolhidos = [], []
            for pri, a, b, via in sorted(lst):
                if any(not (b < x or a > y) for x, y in vistos):
                    continue  # sobrepõe um trecho já escolhido
                vistos.append((a, b))
                escolhidos.append((a, b, via))
                if len(escolhidos) >= por_obra:
                    break
            for a, b, via in sorted(escolhidos):
                out.setdefault(cap, []).append((idno, a, b, via))
    return out


def gravar_cap(cap, arquivo, titulo, autor, obras, trechos, extra_cob='', nota_extra='', curto=None):
    """trechos: [(idno, a, b, via)] de um capítulo."""
    partes, rots, vols = [], [], set()
    for idno, a, b, via in sorted(trechos, key=lambda t: (t[0], t[1])):
        nome, vol = obras[idno]
        L = C.cc_linhas(idno)
        col = C.ultima_col(L, a)
        rot = f'{nome}, PL {vol}' + (f', col. {col}' if col else '')
        rots.append(rot)
        vols.add(vol)
        partes.append(f'**[{curto or autor}, {rot}; achado por {via}]**\n\n' + C.cortar(L, a, b + 1))
    corpo = '\n\n'.join(partes)
    campos = {
        'Autor': autor,
        'Obra': 'passagens sobre o Rute em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Rt {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Rt {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por palavra-chave ou por nota de Migne: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita Rute (nota de Migne «(Ruth N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (Rute, Noemi e Orfa sem outro contexto caem em Rt 1; Booz sem outro contexto, em Rt 4; o capítulo exato é de conferir). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# ---------------------------------------------------------------- palavras-chave latinas por capítulo (APROXIMADO; Vulgata/Padres)
REGRAS = [
    (4, r'Booz .{0,80}(Obed|Salmon|Ruth|Ruth)|Salmon .{0,40}Booz|genuit Obed|Obed .{0,40}(Iesse|Jesse)|calceament\w+ .{0,60}(Booz|propinqu|redempt)|calciament\w+ .{0,40}(Booz|propinqu)|Rachel et Lia .{0,200}(Ephrata|Bethleem|Booz|Ruth)|(Ephrata|Bethleem|Booz|Ruth) .{0,200}Rachel et Lia'),
    (3, r'(Ruth|Booz) .{0,80}(aream|in area|ad pedes|pedes eius|pedibus)|ad pedes Booz|pallium .{0,40}(Booz|Ruth)|(Booz|Ruth) .{0,60}pallium|sex modios|expande pallium|operi (me )?pallio|ordei\b.{0,40}Ruth'),
    (2, r'(Ruth|Booz) .{0,80}(spic|messor|colleg|manipul)|spicas colligeb|post terga messor|sub cuius alis|sub alis eius|polentam .{0,40}Ruth'),
    (1, r'\bNoemi\b|\bNoemin\b|\bNoemi,|\bOrpha\b|Elimelech|Mahalon|Chelion|quocumque perrexeris|populus tuus populus meus|Deus tuus Deus meus|vocate me Mara|\bMara\b .{0,30}(amar|Noemi)|Ruth .{0,30}Moabit|Moabitis .{0,30}Ruth|\bRuth\b|Moabitid\w+ .{0,40}(socr|nur|Noemi)'),
    (4, r'\bBooz\b|\bBoos\b|\bBoaz\b'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais. Imprime o resumo."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Rt {cap} nas obras varridas (nota de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Rt {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
