"""Tomás de Vio, o Cardeal Caetano (1469–1534), In libros Regum commentarii, «Secundum librum Samuelis commentarii» (In omnes authenticos Veteris Testamenti historiales libros commentarii, Roma, 1533), por capítulo de II Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-caetano.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; pesquisa/cache/1samuel/caetano_1533_djvu.txt; o `baixar` o acha lá).
O comentário ao II Regum (cap. 1–24 = 2 Sm 1–24) vai das linhas ~15283 («… secundum librum Samuelis commentarii», logo depois do «Explicit primus liber Samuelis») a ~20425 (antes do «primum librum regum commentarij» = 3 Rs).
Cada página tem cabeçalho «CAPVT .N.»: corte pelo primeiro cabeçalho de cada capítulo (leitura do numeral romano do OCR, monotônica), recuando até 25 linhas. Aproximado: ±1 página. O OCR (gótico/itálico do séc. XVI, ligaduras e abreviaturas,
«s» longo = «f») é RUIM: conferir na imagem. Caetano comenta o texto bíblico por lemas, em prosa seca (sentido literal), com remissão aos «hebraeos» e a Jerônimo.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
ini = next(i for i in range(15200, 15400) if re.search(r'fecundum\s+librum\s+iemut', L[i])) - 3
fim = next(i for i in range(ini, len(L)) if re.search(r'primum\s+librum\s+regum\s+commentarij', L[i])) - 3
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
good, prev = [], 1
for i, ns_ in hdr:
    ok = sorted(n for n in ns_ if prev <= n <= prev + 2)
    if ok:
        good.append((i, ok[0]))
        prev = ok[0]
primeiro = {}
for i, n in good:
    primeiro.setdefault(n, i)
# correções manuais (cabeçalho lido errado pelo OCR, conferido no texto): «CAPVT illi.» na l. 15789 é o III (a l. 15749 traz «fuit bellum longum» = 3,1); «.1111.» na l. 16055 é o IV; «.XI1JI.» na l. 18023 é o XIV.
primeiro.update({3: 15789, 4: 16055, 14: 18023})
starts = {1: ini}
for n in sorted(primeiro):
    if n > 1:
        starts[n] = max(starts.get(n - 1, ini) + 20, primeiro[n] - 25)
print('cabeçalhos aceitos:', len(good), '; capítulos com início:', sorted(starts))
ordem = sorted(starts.items(), key=lambda x: x[1])
feitos = set()
for k, (n, a) in enumerate(ordem):
    b = ordem[k + 1][1] if k + 1 < len(ordem) else fim
    pulados = [x for x in range(n + 1, (ordem[k + 1][0] if k + 1 < len(ordem) else 25)) if x not in starts]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Tomás de Vio, Cardeal Caetano (1469–1534)',
        'Obra': 'In libros Regum commentarii (secundum librum Samuelis), In omnes authenticos Veteris Testamenti historiales libros commentarii',
        'Passagem': f'2 Sm {n}' + (f' (e, por falta de cabeçalho próprio no OCR, os cap. {", ".join(map(str, pulados))})' if pulados else ''),
        'Edição': 'Roma, 1533 (digitalização Google Books)',
        'Fonte': URL,
        'Cobre': 'o comentário literal ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras' + (f'; abarca também os capítulos {", ".join(map(str, pulados))}' if pulados else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'caetano-commentarii-in-ii-regum', 'Cardeal Caetano, In libros Regum commentarii (II Samuel)', campos, corpo,
             'OCR ruim (tipo gótico/itálico do séc. XVI: ligaduras, abreviaturas, «s» longo = «f»; cabeçalhos de página e notas marginais misturados): conferir na imagem antes de citar. Corte pelos cabeçalhos «CAPVT .N.» de cada página.')
    print(f'2 Sm {n}: linhas {a}-{b}' + (f' (+{pulados})' if pulados else ''))
for cap in C.CAPS:
    if cap not in starts:
        C.ausente(cap, GRUPO, f'Caetano, In libros Regum commentarii: sem cabeçalho próprio para 2 Sm {cap} no OCR (o trecho está no arquivo do capítulo anterior; ver «Passagem»).')
C.gravar_extras(GRUPO)
C.finalizar()
