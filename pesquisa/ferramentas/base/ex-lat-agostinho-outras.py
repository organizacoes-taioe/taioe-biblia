"""Santo Agostinho, outras obras que citam o Êxodo: só PISTAS por capítulo (não corta). Grupo `latinos-agostinho-outras`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-agostinho-outras.py

Corpus Corporum (cache em cache/exodo/cc_<idno>.txt, copiado do cache de Josué quando existe): Contra Faustum 7432, De civitate Dei 21364,
Enarrationes in Psalmos 7329 (Sl 1–79) e 21385 (Sl 80–150), Tractatus in Ioannem 7323, Sermones de Scripturis 7334 (inclui os Sermões 6–8 sobre Êx 3 e as pragas),
Sermones de tempore 7335, Sermones de diversis 7342 (inclui o 352 e o 351–400), Sermones dubii 21440, Epistolae 7300.
Dois sinais: (1) as notas de Migne «N: (Exod. III, 14)» (o primeiro número romano é o capítulo; vale a Vulgata/LXX, convertida para a NV em Êx 8 e 21–22;
a nota aponta o trecho onde está a chamada [N]); (2) palavras-chave (sarça, mar Vermelho, pragas, bezerro de ouro, rocha ferida, maná, decálogo, ...),
APROXIMADO. Um trecho por (capítulo, coluna da PL, obra). Descartados os casos sem relação com o Êxodo (ex.: «Pascha» solto, Moisés só como nome do autor da Lei).
"""
import os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

GRUPO = 'latinos-agostinho-outras'
OBRAS = [
    (7432, 'Contra Faustum Manichaeum', 42), (21364, 'De civitate Dei', 41), (7329, 'Enarrationes in Psalmos (Sl 1–79)', 36),
    (21385, 'Enarrationes in Psalmos (Sl 80–150)', 37), (7323, 'In Ioannis Evangelium tractatus', 35), (7334, 'Sermones de Scripturis', 38),
    (7335, 'Sermones de tempore', 38), (7342, 'Sermones de diversis', 39), (21440, 'Sermones dubii', 39), (7300, 'Epistolae', 33),
]
for idno, _, _ in OBRAS:
    src = os.path.join(C.RAIZ, 'cache', 'josue', f'cc_{idno}.txt')
    if not os.path.exists(C.caminho(f'cc_{idno}.txt')) and os.path.exists(src):
        os.makedirs(C.CACHE, exist_ok=True)
        shutil.copy(src, C.caminho(f'cc_{idno}.txt'))

REGRAS = [  # (capítulo NV, regex): APROXIMADO
    (3, r'\bin rubo\b|\brubum\b|\brubus\b|ego sum qui sum|qui est misit me|ardebat rubus'),
    (7, r'virga Moysi in (serpent|colubr)|virga (Aaron )?devor|magi Pharaonis|magos Pharaonis'),
    (8, r'plagas Aegypti|plagis Aegypti|decem plagis|decem plagas|muscae? canin|sciniph|ranas? .{0,20}Aegypt'),
    (12, r'phase\b.{0,40}(agn|immol)|agnum paschae|agni paschalis|sanguine agni|postes (domorum|domus)'),
    (14, r'mare Rubrum|maris Rubri|mari Rubro|Rubr[oi] mar|per mare (siccum|transi)|transitum maris|submersi (sunt )?Aegyptii|Aegyptii submers'),
    (15, r'canticum.{0,20}Moys|cantemus Domino|aquam amaram|aqua amara|\bMara\b'),
    (16, r'\bmanna\b|\bmannae\b|coturnic'),
    (17, r'petram percuss|percussa petra|petra percussa|virga.{0,30}petr|\bAmalec\b|manus Moysi'),
    (20, r'decem praecept|decalog|tabulas? (legis|lapide)|in tabulis lapideis'),
    (32, r'vitulum (aureum|conflatilem|fusilem)|vitulus aureus|caput vituli|vituli aurei|adoraverunt vitulum|fecerunt vitulum'),
    (25, r'\btabernacul\w+ .{0,30}(Moys|exemplar)|arca testamenti|propitiatori'),
    (28, r'vestem (sacerdotal|pontificis)|rationale iudicii|superhumerale|tunica talaris'),
]
EXCL = re.compile(r'Jerus\w* (in|ad|Jericho)|ex Rahab|Booz')
NOTA = re.compile(r'^\s+(\d+): \((?:Exod|Exodi|Ex)\.?,?\s*((?:[IVXL]+\.?)(?:[,;]?\s*[\dIVXL][^)]*)?)\)')
ROM = re.compile(r'^([IVXL]+)\.?\s*,?\s*(.*)$')


def converter(cap, v):
    """Capítulo/versículo da Vulgata (Clementina, LXX) para a NV (= hebraico) em Êx 8 e 21–22."""
    if cap == 8:
        if v is None:
            return 8
        return 7 if v <= 4 else 8
    if cap == 22 and v is not None:
        return 21 if v == 1 else 22
    return cap


pistas, vistos, n_notas = {}, set(), 0
for idno, obra, vol in OBRAS:
    try:
        L = C.cc_linhas(idno)
    except Exception as e:  # noqa
        print('FALHOU', idno, obra, e)
        C.pista(1, GRUPO, f'Não foi possível baixar {obra} (Corpus Corporum {idno}): {e}')
        continue
    url = C.cc_url(idno)
    for i, l in enumerate(L):
        cap, ancora, via = None, i, 'palavra-chave'
        m = NOTA.match(l)
        if m:
            r = ROM.match(m.group(2).strip())
            if not r:
                continue
            try:
                c0 = C.romano(r.group(1))
            except KeyError:
                continue
            v = re.match(r'(\d+)', r.group(2))
            cap = converter(c0, int(v.group(1)) if v else None)
            via = 'nota de Migne'
            ancora = next((j for j in range(i, max(0, i - 80), -1) if f'[{m.group(1)}]' in L[j] and not NOTA.match(L[j]) and not re.match(r'^\s+\d+: \(', L[j])), None)
            if ancora is None:
                continue
            n_notas += 1
        elif re.match(r'^\s+\d+: \(', l):
            continue
        else:
            if EXCL.search(l):
                continue
            for c, p_ in REGRAS:
                if re.search(p_, l, flags=re.I):
                    cap = c
                    break
        if cap not in C.CAPS:
            continue
        col = C.ultima_col(L, ancora) or '?'
        chave = (cap, col, obra)
        if chave in vistos:
            continue
        vistos.add(chave)
        base = L[ancora]
        mm = re.search(r'\[%s\]' % m.group(1), base) if m else re.search('|'.join(p for _, p in REGRAS), base, flags=re.I)
        a = max(0, (mm.start() if mm else 0) - 90)
        trecho = re.sub(r'\s+', ' ', base[a:(mm.end() if mm else 0) + 120]).strip()
        pistas.setdefault(cap, []).append(
            f'Santo Agostinho, {obra}, PL {vol}, col. {col} (Êx {cap}; {via}{"" if via == "nota de Migne" else ", aproximado"}): «…{trecho}…» ({url})')
n = 0
for cap in C.CAPS:
    for p in pistas.get(cap, []):
        C.pista(cap, GRUPO, p)
        n += 1
print(n, 'pistas;', n_notas, 'notas de Migne;', {c: len(v) for c, v in sorted(pistas.items())})
C.gravar_extras(GRUPO)
C.finalizar()
