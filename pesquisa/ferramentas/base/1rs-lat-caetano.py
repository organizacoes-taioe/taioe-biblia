"""Tomás de Vio, o Cardeal Caetano (1469–1534), In libros Regum commentarii, «Primum librum Regum commentarii» (= III Regum) (In omnes authenticos Veteris Testamenti historiales libros commentarii, Roma, 1533), por capítulo de 1 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-caetano.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; pesquisa/cache/1samuel/caetano_1533_djvu.txt; o `baixar` o acha lá).
O comentário ao primeiro livro dos Reis (III Regum; cap. 1–22 = 1 Rs 1–22) vai das linhas ~20430 («… primum librum regum commentarij») a ~26520 (antes do «fecundum librum regum commentanj» = 2 Rs).
Cada página tem cabeçalho «CAPVT .N.»: corte pelo primeiro cabeçalho de cada capítulo (leitura do numeral romano do OCR, monotônica), recuando até 25 linhas. Aproximado: ±1 página. O OCR (gótico/itálico do séc. XVI, ligaduras e abreviaturas,
«s» longo = «f») é RUIM: conferir na imagem. Caetano comenta o texto bíblico por lemas, em prosa seca (sentido literal), com remissão aos «hebraeos» e a Jerônimo.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1rs-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
ini = next(i for i in range(20400, 20460) if re.search(r'primum\s+librum\s+regum\s+commentarij', L[i])) - 3
fim = next(i for i in range(ini + 100, len(L)) if re.search(r'fecundum\s+librum\s+regum\s+commentanj', L[i])) - 3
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
# correções manuais (cabeçalho lido errado ou perdido pelo OCR, conferido no texto): «CAPVT .III.» na l. 21000 (sem numeral na mesma linha); «.Vir» na l. 21458 é o VI (templo, 6,3 ss.);
# «:v\u» na l. 21924 é o VII; «;xiih;» na l. 24352 é o XIV; «.xxii»» na l. 26150 é o XXII (o «XXIII» lido na l. 26311 é XXII); Caetano só vai até o XXII.
primeiro.update({3: 21000, 6: 21458, 7: 21924, 14: 24352, 22: 26150})
primeiro = {n: i for n, i in primeiro.items() if n <= 22}
starts = {1: ini}
for n in sorted(primeiro):
    if n > 1:
        starts[n] = max(starts.get(n - 1, ini) + 20, primeiro[n] - 25)
starts[5] = 21210  # Vg 4,21-34 (= hebr. 5,1-14) começa logo depois de «multi sicut arena» (Vg 4,20, l. 21203), ainda no CAPVT IIII de Caetano; vai com o CAPVT V (Vg 5) a 1 Rs 5
print('cabeçalhos aceitos:', len(good), '; capítulos com início:', sorted(starts))
ordem = sorted(starts.items(), key=lambda x: x[1])
feitos = set()
for k, (n, a) in enumerate(ordem):
    b = ordem[k + 1][1] if k + 1 < len(ordem) else fim
    pulados = [x for x in range(n + 1, (ordem[k + 1][0] if k + 1 < len(ordem) else 23)) if x not in starts]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Tomás de Vio, Cardeal Caetano (1469–1534)',
        'Obra': 'In libros Regum commentarii (primum librum Regum = III Regum), In omnes authenticos Veteris Testamenti historiales libros commentarii',
        'Passagem': f'1 Rs {n}' + (f' (e, por falta de cabeçalho próprio no OCR, os cap. {", ".join(map(str, pulados))})' if pulados else ''),
        'Edição': 'Roma, 1533 (digitalização Google Books)',
        'Fonte': URL,
        'Cobre': 'o comentário literal ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras' + ('; para 1 Rs 5 junta o fim do CAPVT IIII de Caetano (Vg 4,21-34 = hebr. 5,1-14) e o CAPVT V (Vg 5)' if n == 5 else '') + (f'; abarca também os capítulos {", ".join(map(str, pulados))}' if pulados else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'caetano-commentarii-in-iii-regum', 'Cardeal Caetano, In libros Regum commentarii (1 Reis)', campos, corpo,
             'OCR ruim (tipo gótico/itálico do séc. XVI: ligaduras, abreviaturas, «s» longo = «f»; cabeçalhos de página e notas marginais misturados): conferir na imagem antes de citar. Corte pelos cabeçalhos «CAPVT .N.» de cada página.')
    print(f'1 Rs {n}: linhas {a}-{b}' + (f' (+{pulados})' if pulados else ''))
for cap in C.CAPS:
    if cap not in starts:
        C.ausente(cap, GRUPO, f'Caetano, In libros Regum commentarii: sem cabeçalho próprio para 1 Rs {cap} no OCR (o trecho está no arquivo do capítulo anterior; ver «Passagem»).')
C.gravar_extras(GRUPO)
C.finalizar()
