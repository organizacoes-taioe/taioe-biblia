"""Cornélio a Lápide, Commentaria in libros Regum (ed. Lyon, Pelagaud, t. II = Josué a Macabeus), «Commentaria in IIII Regum» (= 1 Reis), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-lapide.py

Usa o OCR do archive.org já baixado (https://archive.org/details/commentariainscr02lapi; pesquisa/cache/1samuel/lapide_lyon_t2_djvu.txt, 7,5 MB; o `baixar` o acha lá).
O comentário a III Regum (cap. 1–22 = 1 Rs 1–22, numeração da Vulgata) vai das linhas ~64555 («LIBRUM TERTIUM REGUM», com argumento) a ~80971 (antes de «LIBRUM QUARTUM REGUM»). Corte pelos cabeçalhos de página
(«COMMENTARIA IN LIBRUM III. REGUM. Cap. N.», muito estropiados no OCR; leitura do numeral com monotonia) e pelos «SYNOPSIS CAPITIS» / «CAPUT»: aproximado, ±1 página.
O OCR é bom, mas estropia «æ», mistura as notas marginais no texto e perde os números de versículo: conferir na imagem antes de citar.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1rs-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
ini = next(i for i, l in enumerate(L) if re.match(r'^\s*LIBRUM\s+TERTIUM\s+REGUM', l))
fim = next(i for i, l in enumerate(L) if i > ini and re.match(r'^\s*LIBRUM\s+QUARTUM\s+REGUM', l)) - 4
OCRTAB = str.maketrans({'Y': 'V', 'l': 'I', '!': 'I', '1': 'I', 't': 'I', 'T': 'I', 'f': 'I', '|': 'I', 'i': 'I', 'x': 'X', 'v': 'V', 'm': 'III'})
def leituras(tok):
    """leituras possíveis do número romano de um cabeçalho de OCR (o «U» pode ser «V» ou «II»)"""
    saidas = []
    for u in ('V', 'II'):
        t = tok.replace('U', u).translate(OCRTAB)
        t = re.sub(r'[^IVXL]', '', t)
        if t:
            try:
                saidas.append(C.romano(t))
            except Exception:
                pass
    return saidas
hdr = []
for i in range(ini, fim):
    l = L[i]
    m = re.search(r'(?:REGUM|REGUAI|REGCM|RECUM)[.,j]?\s*[CcGg][aoen][pf][.:"*)]*\s*([IVXLl!1tTfUxm|Y]+)', l)
    if m:
        hdr.append((i, leituras(m.group(1))))
# monotonia: aceita a menor leitura entre o capítulo anterior e o anterior+2
good, prev = [], 1
for i, ns_ in hdr:
    ok = sorted(n for n in ns_ if prev <= n <= prev + 2)
    if ok:
        n = ok[0]
        good.append((i, n))
        prev = n
primeiro = {}
for i, n in good:
    primeiro.setdefault(n, i)
syn = [i for i in range(ini, fim) if re.search(r'S[YI]+NOP[S5][IT]S|SYNOPSIS', L[i]) and re.search(r'CAP|GAP', L[i], re.I)]
cap_lin = [i for i in range(ini, fim) if re.match(r'^\s*(CAPUT|Caput)\s+[A-Z]{4,}', L[i])]
ancoras = sorted(set(syn + cap_lin))
starts = {1: ini}
for n in range(2, 23):
    if n not in primeiro:
        continue
    h = primeiro[n]
    cand = [a for a in ancoras if h - 400 <= a <= h + 150 and a > (starts.get(n - 1, ini) + 60)]
    starts[n] = (min(cand, key=lambda a: abs(a - h)) - 3) if cand else max(ini, h - 70)
    # o cabeçalho do capítulo anterior pode ter o mesmo n: se o candidato é anterior ao começo do cap. anterior, usa o cabeçalho
    if n - 1 in starts and starts[n] <= starts[n - 1]:
        starts[n] = max(ini, h - 70)
# capítulos sem cabeçalho de página no OCR: se há exatamente tantos «CAPUT»/«SYNOPSIS» no intervalo quantos capítulos faltam, vão um a um
conh = sorted(starts.items())
for (na, sa), (nb, sb) in zip(conh, conh[1:] + [(23, fim)]):
    k = nb - na - 1
    if k <= 0:
        continue
    cl = []
    for a in ancoras:
        if sa + 100 < a < sb - 100 and (not cl or a - cl[-1] > 12):
            cl.append(a)
    if len(cl) == k:
        for j, a in enumerate(cl):
            starts[na + 1 + j] = a - 3
starts.update({5: 67733, 6: 68341, 7: 69828})  # 5: Lápide (Vg 4,21-34 = hebr. 5,1-14) começa em «Salomon autem erat in ditione» (l. 67734), ainda no CAPUT QUARTUM de Lápide, e segue pelo QUINTUM (l. 68097)
  # correção manual: o OCR lê «Cap. VI» (l. 68245) e «Cap. VII» (l. 68518, na verdade VI) fora do lugar; «GAPUT SEXTUM» na l. 68344, «CAPUT SEPTIMUM» na l. 69831
nomes = sorted(starts)
ns = {n: starts[n] for n in nomes}
print('cabeçalhos aceitos:', len(good), '; capítulos com início:', nomes)
ordem = sorted(ns.items(), key=lambda x: x[1])
for k, (n, a) in enumerate(ordem):
    b = ordem[k + 1][1] if k + 1 < len(ordem) else fim
    # capítulos sem cabeçalho no OCR ficam sem início próprio: o trecho vai ao capítulo seguinte com início; o anterior os abarca
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    pulados = [x for x in range(n + 1, (ordem[k + 1][0] if k + 1 < len(ordem) else 23)) if x not in ns]
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in libros Regum (III Regum), ed. Lyon (Pelagaud), t. II',
        'Passagem': f'1 Rs {n}' + (f' (e, por falta de início próprio achado no OCR, também os cap. {", ".join(map(str, pulados))})' if pulados else ''),
        'Edição': 'Lyon, Pelagaud, t. II (Josué a Macabeus), pp. ~221–392; OCR do archive.org (conferir a página na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário versículo a versículo ao capítulo' + ('; para 1 Rs 5 junta o fim do CAPUT QUARTUM de Lápide (Vg 4,21-34 = hebr. 5,1-14) e o CAPUT QUINTUM (Vg 5)' if n == 5 else '') + '; aproximado (conferir na fonte), ±1 página nas fronteiras' + ('; abarca os capítulos ' + ', '.join(map(str, pulados)) if pulados else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'lapide-commentaria-in-iii-regum', 'Cornélio a Lápide, Commentaria in III Regum', campos, corpo,
             'OCR do archive.org: estropia «æ», mistura notas marginais no texto e perde os números de versículo; cabeçalhos de página soltos no meio. Corte pelos cabeçalhos «Cap. N»: o trecho pode abrir ou fechar com o capítulo vizinho.')
    print(f'1 Rs {n}: linhas {a}-{b}' + (f' (+{pulados})' if pulados else ''))
for cap in C.CAPS:
    if cap not in ns:
        C.ausente(cap, GRUPO, f'Lápide, Commentaria in III Regum: capítulo {cap} sem cabeçalho achado no OCR (o trecho está no arquivo do capítulo anterior, ver «Passagem»).')
C.gravar_extras(GRUPO)
C.finalizar()
