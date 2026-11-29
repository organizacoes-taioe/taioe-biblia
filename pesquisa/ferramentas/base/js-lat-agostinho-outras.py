"""Santo Agostinho, outras obras que citam Josué: só PISTAS por capítulo (não corta).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-agostinho-outras.py

Baixa (cache) do Corpus Corporum os textos: Contra Faustum 7432, De civitate Dei 21364, Enarrationes in Psalmos 7329 (Sl 1-79) e
21385 (Sl 80-150), Sermones de Scripturis 7334, Sermones de tempore 7335, Sermones de diversis 7342, Sermones dubii 21440,
Epistolae 7300 (todos os arquivos citados em pesquisa/fontes/agostinho.md). Procura, linha a linha, Raab/Rahab, Jericho, Jesus
Nave/Josue, Achar/Achan, Gabaon, «stetit sol» e as notas de Migne «(Josue N, v)»; o capítulo vem da palavra-chave (Raab → 2; Jericó → 6;
Acã → 7; Gabaon/sol parado → 10; «Jesus Nave» sem capítulo → 1) ou da nota «(Josue N, v)», que manda no capítulo e aponta o trecho da chamada [n]. Descartados:
o Bom Samaritano («de Jerusalém a Jericó»), a genealogia de Mt 1 (Booz ex Rahab). Fica, de propósito, En. in Ps. 86 (87), 4-5, onde Agostinho explica «Raab» pela meretriz de Jericó que recebeu os mensageiros (Js 2). APROXIMADO.
Grava em josue/<ccc>/base/_pistas-agostinho-outras.md (grupo próprio) o autor, a obra, a coluna da PL e o começo do trecho.
Sermão 352 (PL 39) e o Contra Faustum XII e XVI não têm Josué nas notas do Corpus além das listadas: ver as notas gravadas.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

GRUPO = 'agostinho-outras'
OBRAS = [
    (7432, 'Contra Faustum Manichaeum', 42), (21364, 'De civitate Dei', 41), (7329, 'Enarrationes in Psalmos (Sl 1–79)', 36),
    (21385, 'Enarrationes in Psalmos (Sl 80–150)', 37), (7334, 'Sermones de Scripturis', 38), (7335, 'Sermones de tempore', 38),
    (7342, 'Sermones de diversis', 39), (21440, 'Sermones dubii', 39), (7300, 'Epistolae', 33),
]
REGRAS = [  # (capítulo, regex)
    (2, r'\b(Raab|Rahab|Rachab)\b'),
    (6, r'\bH?ierich?o\b|\bJericho\b'),
    (7, r'\bAch[ao][rnm]\b'),
    (10, r'stetit sol|solem stare|sol stetit|Gabaon|Gabaonit'),
    (1, r'Jes[uo]m? Nave|Jesu Nave|\bJosue\b|\bNave\b'),
]
NOTA = re.compile(r'^\s+\d+: \((?:Jos\.?|Josue|Josuae)\.? ([IVXL]+)')
pistas = {}
NOTA_N = re.compile(r'^\s+(\d+): \((?:Jos\.?|Josue|Josuae)\.? ([IVXL]+)')
EXCL = re.compile(r'Jerus\w* (in|ad|Jericho)|descend\w+ [^.]{0,40}Jerus|in latrones|ex Rahab|Booz')
for idno, obra, vol in OBRAS:
    L = C.cc_linhas(idno)
    url = C.cc_url(idno)
    visto = set()
    for i, l in enumerate(L):
        cap, ancora = None, i
        m = NOTA_N.match(l)
        if m:  # nota de Migne «(Josue N, v)»: o trecho é a linha onde está a chamada [n]
            try:
                cap = C.romano(m.group(2))
            except KeyError:
                continue
            ancora = next((j for j in range(i, max(0, i - 60), -1) if f'[{m.group(1)}]' in L[j] and not NOTA_N.match(L[j])), i)
        elif re.match(r'^\s+\d+: \(', l):
            continue
        else:
            if EXCL.search(' '.join(L[max(0, i - 1):i + 2])):
                continue
            for c, p_ in REGRAS:
                if re.search(p_, l):
                    cap = c
                    break
        if cap not in C.CAPS:
            continue
        col = C.ultima_col(L, ancora) or '?'
        chave = (cap, col, obra)
        if chave in visto:
            continue
        visto.add(chave)
        base = L[ancora]
        m = re.search(r'(\[%s\]|Raab|Rahab|Rachab|H?ierich?o|Jericho|Ach[ao][rnm]|stetit sol|Gabaon|Jes[uo]m? Nave|Jesu Nave|Josue|Nave)' % (m.group(1) if m else 'x'), base)
        a = max(0, (m.start() if m else 0) - 60)
        trecho = re.sub(r'\s+', ' ', base[a:(m.end() if m else 0) + 80]).strip()
        pistas.setdefault(cap, []).append(f'Santo Agostinho, {obra}, PL {vol}, col. {col} (Js {cap}; aprox., por palavra-chave ou nota de Migne): «…{trecho}…» ({url})')
n = 0
for cap in C.CAPS:
    for p in pistas.get(cap, []):
        C.pista(cap, GRUPO, p)
        n += 1
print(n, 'pistas;', {c: len(v) for c, v in sorted(pistas.items())})
C.gravar_extras(GRUPO)
C.finalizar()
