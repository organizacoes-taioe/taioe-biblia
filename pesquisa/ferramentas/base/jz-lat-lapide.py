"""Cornélio a Lápide, Commentaria in Judices (ed. Lyon, J. B. Pelagaud, t. II = Josué a Macabeus), por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-lapide.py

Baixa UMA vez o OCR do archive.org (https://archive.org/details/commentariainscr02lapi; texto em
.../download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt, 7,5 MB, 152 mil linhas; é a edição de LYON, Pelagaud; o mesmo volume do Josué) para
pesquisa/cache/juizes/lapide_lyon_t2_djvu.txt e grava juizes/<ccc>/base/lapide-commentaria-in-iudices.md. O comentário a Juízes ocupa as linhas ~12681–27664
(pp. ~93–~205 do volume; antes do cap. 1 vêm o ARGUMENTUM e o PRAEFATIO do livro, que entram em Jz 1); cada um dos 21 capítulos tem «CAPUT … / SYNOPSIS CAPITIS»
e depois o texto versículo a versículo. O OCR estropia o «SYNOPSIS» do cap. V (achado à mão: 16036) e muitos cabeçalhos de página. O capítulo n de Lápide é o Jz n (Vulgata = NV).
Páginas: os cabeçalhos de página («COMMENTARIA IN LIBRUM JUDICUM. Cap. IV. 114») dão o número impresso; a faixa de cada capítulo é interpolada entre as âncoras
(~140 linhas de OCR por página): estimativa de ±3 páginas. Página impressa P = folha (leaf) P+8 do archive.org (conferido no Josué).
O OCR é bom mas estropia «æ» (vira «ce»), as notas marginais entram no meio do texto e os números de versículo se perdem: conferir na imagem antes de citar.
O comentário a Rute (que vem logo depois, linhas 27664 em diante) não entra.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')

# linhas (base 0) dos «SYNOPSIS CAPITIS» de Jz 1–21, achadas por grep (o OCR estropia vários: «SYINOPSIS» no V, «SYNOPSTC PITIS» no XVIII)
sy = [12979, 13666, 14308, 15430, 16035, 17251, 18597, 19407, 20162, 21310, 21621, 22557, 22773, 23498, 24265, 24892, 26009, 26437, 26784, 27049, 27394]
for i in sy:
    assert re.search(r'S\S?\S?\S?N\S?\S?PS|SYNOP', L[i], re.I), (i, L[i])
assert len(sy) == 21, (len(sy), sy)
syn = {c: i for c, i in enumerate(sy, start=1)}
ini = {}
for c, i in syn.items():
    j = i - 1
    while j > i - 8 and not re.search(r'[CG]APU[TL]', L[j], re.I):
        j -= 1
    ini[c] = j if re.search(r'[CG]APU[TL]', L[j], re.I) else i
ini[1] = 12680   # o ARGUMENTUM e o prefácio entram no cap. 1
FIM = next(i for i in range(27600, 27700) if re.match(r'^\s*COMMENTARIA\s*$', L[i]))
assert FIM == 27663, FIM
fim = {c: (ini[c + 1] if c < 21 else FIM) for c in range(1, 22)}

HDR = re.compile(r'(?:COMM\w*|GOMM\w*|\^?OMM\w*|COM\S*|[A-Z]{0,4}UM)\s+(?:IN|LN|m|IH|IIV)?\s*\S*\s*JUDICUM|JLDICUM|JDDICUM|JUDIdUM|^\s*\S{0,3}\s*UM\s+JUDICUM', re.I)
NUMPAG = re.compile(r'(?:^\s*(\d{2,3})\s+\S)|(?:\s(\d{2,3})\s*$)')


def pag(l):
    m = NUMPAG.search(l)
    if m:
        n = int(m.group(1) or m.group(2))
        if 90 <= n <= 210:
            return n
    return None


ANC = [(13032, 98), (15423, 114), (15976, 118), (16538, 122), (17117, 125), (17294, 127), (20715, 151), (20878, 152), (24296, 176), (25944, 187),
       (26844, 195), (27328, 199)]


def pagina(linha):
    if linha <= ANC[0][0]:
        return ANC[0][1] - (ANC[0][0] - linha) / 140
    for (i0, p0), (i1, p1) in zip(ANC, ANC[1:]):
        if i0 <= linha <= i1:
            return p0 + (p1 - p0) * (linha - i0) / max(1, i1 - i0)
    i0, p0 = ANC[-1]
    return p0 + (linha - i0) / 140


def rom(n):
    r = ''
    for v, sy_ in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            r += sy_
            n -= v
    return r


def limpar(linhas):
    out = []
    for l in linhas:
        if HDR.search(l) and len(l.strip()) < 70:
            n = pag(l)
            out.append(f'[pág. {n}]' if n else '[cabeçalho de página]')
            continue
        out.append(l.rstrip())
    t = '\n'.join(out)
    t = re.sub(r'[ ]{2,}', ' ', t)
    return re.sub(r'\n{3,}', '\n\n', t).strip('\n')


n_arq = 0
for cap in C.CAPS:
    txt = limpar(L[ini[cap]:fim[cap]])
    pa, pb = int(pagina(ini[cap])), int(pagina(fim[cap]))
    pg = f'pp. ~{pa}–{pb} (estimadas, ±3)'
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637), jesuíta (escritor, não canonizado)',
        'Obra': 'Commentaria in Scripturam Sacram: In librum Judicum',
        'Passagem': f'Jz {cap}; Lápide, cap. {rom(cap)}' + ('; com o Argumentum e o prefácio do livro' if cap == 1 else ''),
        'Edição': f'ed. Lyon, J. B. Pelagaud, t. II (Josué a Macabeus), {pg}; folha do archive.org = página + 8',
        'Fonte': URL,
        'Cobre': 'o capítulo inteiro, versículo a versículo, com a SYNOPSIS CAPITIS' + (' (mais o ARGUMENTUM e o prefácio do livro)' if cap == 1 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (' + OCR + '): estropia «æ», mistura as notas marginais ao texto e perde números de versículo. Os cabeçalhos de página viram «[pág. N]»; '
            'o intervalo de páginas do campo Edição é estimado (leaf = página + 8). Lápide cita os Padres e os exegetas (Orígenes, Jerônimo, Agostinho, ' 
            'Ambrósio, Ruperto, Tostado/Abulense, Lira, Serário, Salviano): as citações dele se conferem no original antes de entrar como dos Padres.')
    C.gravar(cap, 'lapide-commentaria-in-iudices', 'Cornélio a Lápide, Commentaria in librum Judicum', campos, txt, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: {len(txt)//1024:3d} KB  {pg}  linhas {ini[cap]}-{fim[cap]}')
print(n_arq, 'arquivos')
C.finalizar()
