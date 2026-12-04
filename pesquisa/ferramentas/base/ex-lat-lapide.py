"""Cornélio a Lápide, Commentaria in Exodum (ed. Vivès, Paris 1865-66, t. I = Gênesis e Êxodo), por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-lapide.py

Baixa UMA vez o OCR do archive.org (https://archive.org/details/commentariainscr01lapi; _djvu.txt de 5 MB, 135 mil linhas; é a edição VIVÈS, t. I: Gênesis e Êxodo;
diferente de Josué, que está na edição de Lyon `commentariainscr02lapi`; a `commentariainscr02lapi_0` é Vivès t. II = Levítico a Deuteronômio) para
pesquisa/cache/exodo/lapide_vives_t1_djvu.txt e grava exodo/<ccc>/base/lapide-commentaria-in-exodum.md. O comentário ao Êxodo ocupa as linhas ~82160–135400
(«ARGUMENTUM IN EXODUM» e depois «CAPUT n / SYNOPSIS CAPITIS», 40 capítulos, texto versículo a versículo). Os 40 capítulos de Lápide são os da Vulgata:
Lápide VIII (Vulg. 8,1-32) = NV 7,26–8,28, e fica em Êx 8 (o começo, 7,26-29, é o de Êx 7); Lápide XXI = NV 21,1-36, XXII = NV 21,37–22,30
(fica em Êx 22). O OCR estropia «CAPUT» (nunca em «SYNOPSIS CAPITIS»): os inícios são achados pelas 40 linhas «SYNOPSIS CAPITIS» (e o «CAPUT» que as precede).
Páginas: os cabeçalhos de página dão o número impresso, mas o OCR os lê mal; as páginas do campo Edição são estimadas (interpolação por linha entre âncoras,
±3). O «ARGUMENTUM IN EXODUM» (introdução, bibliografia, sobre o Egito) fica em Êx 1.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = 'https://archive.org/details/commentariainscr01lapi'
OCR = 'https://archive.org/download/commentariainscr01lapi/commentariainscr01lapi_djvu.txt'
p = C.baixar(OCR, 'lapide_vives_t1_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')

SYN = re.compile(r'^\W*S[YV]NOPSIS\s+[CG]APIT', re.I)
sy = [i for i in range(82100, len(L)) if SYN.match(L[i])]
assert len(sy) == 40, (len(sy), sy[:5])
ini = {}
for c, i in enumerate(sy, start=1):
    j = i - 1
    while j > i - 6 and not re.search(r'[CG]APUT|APUT', L[j]):
        j -= 1
    ini[c] = j if re.search(r'APUT', L[j]) else i
ARG = next(i for i in range(81900, 82200) if re.match(r'^\s*ARGUMENTUM IN EXODUM', L[i]))
ini[1] = ARG  # o ARGUMENTUM abre o comentário (vai em Êx 1)
FIM = next((i for i in range(len(L) - 1, ini[40], -1) if re.search(r'COMMENTARIA IN EXODUM', L[i])), len(L)) + 160
FIM = min(FIM, len(L))
fim = {c: (ini[c + 1] if c < 40 else FIM) for c in range(1, 41)}
# capítulos da Vulgata de Lápide -> NV: o VIII cobre 7,26–8,28 e fica em 8; tudo o mais coincide, salvo XXI/XXII (ver cabeçalho)
NOMES = {1: 'PRIMUM', 40: 'QUADRAGESIMUM'}
anc = [(82276, 428), (94086, 500), (113142, 625), (124945, 695), (127015, 709)]


def pagina(linha):
    if linha <= anc[0][0]:
        return anc[0][1] - (anc[0][0] - linha) / 159
    for (i0, p0), (i1, p1) in zip(anc, anc[1:]):
        if i0 <= linha <= i1:
            return p0 + (p1 - p0) * (linha - i0) / max(1, i1 - i0)
    i0, p0 = anc[-1]
    return p0 + (linha - i0) / 159


HEAD = re.compile(r'^\W*(?:\d{1,3}\s+)?(?:COMMENTARIA|GOMMENTARIA)\s+(?:IN|TN|LN)\s+EXODUM.*$|^\W*EXODUM,?\s+(?:c|C)[A-Za-z]{2,3}\W.*$', re.I)


def limpar(a, b):
    out, ult = [], None
    for k in range(a, b):
        l = L[k]
        if HEAD.match(l):
            m = re.search(r'\b(\d{3})\b', l)
            if m and 400 <= int(m.group(1)) <= 760:
                out.append(f'[pág. {int(m.group(1))}]')
            continue
        out.append(l.rstrip())
    t = '\n'.join(out)
    t = re.sub(r'[ ]{2,}', ' ', t)
    return re.sub(r'\n{3,}', '\n\n', t).strip('\n')


# capítulos do Êxodo (NV) -> trechos (c de Lápide)
POR = {c: [c] for c in range(1, 41)}
n_arq = 0
for cap in C.CAPS:
    a, b = ini[cap], fim[cap]
    txt = limpar(a, b)
    pa, pb = int(pagina(a)), int(pagina(b))
    extra = ''
    if cap == 8:
        extra = ' (Lápide VIII = Vulg. 8,1-32, ou seja NV 7,26–8,28: a primeira parte trata de NV 7,26-29, as rãs)'
    if cap == 22:
        extra = ' (Lápide XXII = Vulg. 22,1-31, ou seja NV 21,37–22,30)'
    if cap == 7:
        extra = ' (NV 7,26-29 está no começo do cap. VIII de Lápide, em Êx 8)'
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637), jesuíta (escritor, não canonizado)',
        'Obra': 'Commentaria in Scripturam Sacram: In Exodum',
        'Passagem': f'Êx {cap}; Lápide, cap. {cap}{extra}',
        'Edição': f'ed. Vivès, Paris 1865-66, t. I (Gênesis e Êxodo), pp. ~{pa}–{pb} (estimadas, ±3)',
        'Fonte': URL,
        'Cobre': 'o capítulo inteiro, versículo a versículo, com a SYNOPSIS CAPITIS' + ('; mais o ARGUMENTUM IN EXODUM (introdução)' if cap == 1 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (' + OCR + '): estropia «æ» (vira «ZE», «Z»), mistura as notas marginais ao texto e perde números de versículo; '
            'os cabeçalhos de página viram «[pág. N]» só quando o OCR leu o número. Lápide cita os Padres e os exegetas (Orígenes, Jerônimo, Agostinho, Ruperto, '
            'Tostado/Abulense, Lira, Masio, Serário, Bonfrério): as citações dele se conferem no original antes de entrar como dos Padres. '
            'Numeração dos capítulos de Lápide: a da Vulgata; fora de Êx 7–8 e 21–22 coincide com a NV.')
    C.gravar(cap, 'lapide-commentaria-in-exodum', 'Cornélio a Lápide, Commentaria in Exodum', campos, txt, nota)
    n_arq += 1
    print(f'Êx {cap:2d}: {len(txt)//1024:3d} KB  pp. ~{pa}–{pb}')
print(n_arq, 'arquivos')
C.finalizar()
