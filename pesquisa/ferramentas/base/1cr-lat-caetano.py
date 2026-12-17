"""Tomás de Vio, o Cardeal Caetano (1469–1534), «Ad libros Paralipomenon commentarii» (primeiro livro = 1 Crônicas; In omnes authenticos Veteris Testamenti historiales libros commentarii, Roma, 1533), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-lat-caetano.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; pesquisa/cache/1samuel/caetano_1533_djvu.txt; o `baixar` o acha lá).
O comentário a I Paralipomenon vai de «…libros paralipomenon commentarij» (l. ~32196) à folha de rosto «…secundum librum paralipomenon commentarij» (l. ~36581). Cada página tem o cabeçalho «CAPVT .N.»:
corte pelo primeiro cabeçalho de cada capítulo (numeral romano do OCR, monotônico), recuando até 25 linhas. Aproximado: ±1 página. OCR (gótico do séc. XVI) RUIM: conferir na imagem.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
ini = next(i for i in range(32100, 32300) if re.search(r'libros\s+pars\w+\s+commenc', L[i])) - 3
fim = next(i for i in range(ini + 100, len(L)) if re.search(r'fecundum\s+librum\s+paral', L[i])) - 4
OCRTAB = str.maketrans({'l': 'I', '!': 'I', '1': 'I', 't': 'I', 'T': 'I', 'f': 'I', '|': 'I', 'i': 'I', 'x': 'X', 'v': 'V', 'u': 'V', 'U': 'V'})
def leituras(tok):
    out = []
    for u in ('V', 'II'):
        t = tok.replace('U', u).replace('u', u.lower()).translate(OCRTAB)
        t = re.sub(r'[^IVXL]', '', t.upper())
        if t:
            try:
                out.append(C.romano(t))
            except Exception:
                pass
    return out
hdr = []
for i in range(ini, fim):
    m = re.match(r"^\s*(?:PRIMI\s+RE\w*:?\s+)?CAPVT[\s.:;'•,·»*]*([IVXLUlit1!|vx]{1,8})\b", L[i])
    if m:
        hdr.append((i, leituras(m.group(1))))
    elif re.match(r'^\s*[^\w]*CAPVT[\s.,:;]*$', L[i]):
        # numeral na linha seguinte («CAPVT» sozinho, depois «.III.»)
        nx = next((L[j] for j in range(i + 1, min(i + 4, fim)) if L[j].strip()), '')
        m2 = re.match(r"^[\s.:;'•,·»*]*([IVXLUlit1!|vx]{1,8})\b", nx)
        if m2:
            hdr.append((i, leituras(m2.group(1))))
good, prev = [], 1
for i, ns_ in hdr:
    ok = sorted(n for n in ns_ if prev <= n <= prev + 2)
    if ok:
        good.append((i, ok[0]))
        prev = ok[0]
primeiro = {}
for i, n in good:
    primeiro.setdefault(n, i)
starts = {1: ini}
for n in sorted(primeiro):
    if n > 1:
        starts[n] = max(starts.get(n - 1, ini) + 20, primeiro[n] - 25)
print('cabeçalhos aceitos:', len(good), '; capítulos com início:', sorted(starts))
# início dos capítulos sem cabeçalho legível no OCR (numeral estropiado ou lido como o vizinho), conferidos no texto (primeiro versículo): «Mlll» l. 32529 = IIII; «.XI UI.» l. 33997 = XIIII; etc.
MANUAL = {4: 32525, 14: 33993, 18: 34558, 20: 34740, 21: 34800, 22: 35015, 23: 35233, 24: 35392, 25: 35630, 26: 35740, 27: 36050, 28: 36300, 29: 36520}
starts = {k: v for k, v in starts.items() if k not in MANUAL}
starts.update(MANUAL)
ordem = sorted(starts.items(), key=lambda x: x[1])
assert [n for n, a in ordem] == sorted(starts), ordem
for k, (n, a) in enumerate(ordem):
    b = ordem[k + 1][1] if k + 1 < len(ordem) else fim
    pulados = [x for x in range(n + 1, (ordem[k + 1][0] if k + 1 < len(ordem) else 30)) if x not in starts]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Tomás de Vio, Cardeal Caetano (1469–1534)',
        'Obra': 'Ad libros Paralipomenon commentarii (primeiro livro = 1 Crônicas), In omnes authenticos Veteris Testamenti historiales libros commentarii',
        'Passagem': f'1 Cr {n}' + (f' (e, por falta de cabeçalho próprio no OCR, os cap. {", ".join(map(str, pulados))})' if pulados else ''),
        'Edição': 'Roma, 1533 (digitalização Google Books)',
        'Fonte': URL,
        'Cobre': 'o comentário literal ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras' + (f'; abarca também os capítulos {", ".join(map(str, pulados))}' if pulados else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'caetano-commentarii-in-i-paralipomenon', 'Cardeal Caetano, Commentarii in I Paralipomenon', campos, corpo,
             'OCR ruim (tipo gótico/itálico do séc. XVI: ligaduras, abreviaturas, «s» longo = «f»; cabeçalhos de página e notas marginais misturados): conferir na imagem antes de citar. Corte pelos cabeçalhos «CAPVT .N.» de cada página. '
             'Caetano comenta o texto bíblico em prosa seca (sentido literal), com poucas linhas nas genealogias.')
    print(f'1 Cr {n}: linhas {a}-{b}' + (f' (+{pulados})' if pulados else ''))
for cap in C.CAPS:
    if cap not in starts:
        C.ausente(cap, GRUPO, f'Caetano, Commentarii in I Paralipomenon: sem cabeçalho próprio para 1 Cr {cap} no OCR (o trecho está no arquivo do capítulo anterior; ver «Passagem»).')
C.gravar_extras(GRUPO)
C.finalizar()
