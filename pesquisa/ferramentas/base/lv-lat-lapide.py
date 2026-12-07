"""Cornélio a Lápide, Commentaria in Leviticum (ed. Vivès, Paris 1866-68, t. II = Levítico, Números e Deuteronômio), por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-lapide.py

Baixa UMA vez o OCR do archive.org (https://archive.org/details/commentariainscr02lapi_0; _djvu.txt de 3,4 MB, ~94,7 mil linhas; o mesmo do Números; cópia do cache de
pesquisa/cache/deuteronomio/latinos/lapide_t2.txt) para pesquisa/cache/levitico/lapide_t2_djvu.txt e grava levitico/<ccc>/base/lapide-commentaria-in-leviticum.md.
O comentário ao Levítico ocupa as linhas ~1546–30810 («IN LEVITICUM», «ARGUMENTUM», depois «CAPUT n / SYNOPSIS CAPITIS», 27 capítulos, versículo a versículo).
Os 27 capítulos de Lápide são os da Vulgata: o VI (Vulg. 6,1-30) = NV 5,20–6,23, e vai em Lv 5 (começo) e em Lv 6; o VII (Vulg. 7) = NV 7 (coincide); o V = NV 5,1-19.
Quebra de página: as linhas «COMMENTARIA IN LEVITICUM, cap. N [pág]» viram «[pág. N]» quando o OCR leu o número. O «ARGUMENTUM» (introdução) fica em Lv 1.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = 'https://archive.org/details/commentariainscr02lapi_0'
OCR = 'https://archive.org/download/commentariainscr02lapi_0/commentariainscr02lapi_0_djvu.txt'
p = C.baixar(OCR, 'lapide_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')

SYN = re.compile(r'^\W*S[YV]NOPSIS\s+\W*[CG]?\w*\s*[CG]?APIT', re.I)
sy = [i for i in range(1500, 30810) if re.search(r'SYNOPSIS', L[i], re.I)]
assert len(sy) == 27, len(sy)
ini = {}
for c, i in enumerate(sy, start=1):
    j = i - 1
    while j > i - 6 and not re.search(r'APUT|CAPUT', L[j]):
        j -= 1
    ini[c] = j if re.search(r'APUT', L[j]) else i
ARG = next(i for i in range(1540, 1600) if re.match(r'^\s*IN LEVITICUM', L[i]))
ini_cap = dict(ini)
ini[1] = ARG  # a introdução (ARGUMENTUM) abre o comentário: vai em Lv 1
FIM = next(i for i in range(ini[27], len(L)) if re.match(r'^\s*ARGUMENTUM', L[i]))
fim = {c: (ini[c + 1] if c < 27 else FIM) for c in range(1, 28)}

HEAD = re.compile(r'^\W*(?:\d{1,3}\s+)?COMMENTARIA\s+IN\s+LEV\w*\b.*$', re.I)


def pag(l):
    t = re.sub(r'(?i)ca\S{0,2}\.?\s*\S+', ' ', l)
    t = re.sub(r'(?i)COMMENTARIA\s+IN\s+LEV\w*', ' ', t)
    m = re.findall(r'\b(\d{1,3})\b', t)
    return int(m[0]) if m else None


def limpar(a, b):
    out = []
    pgs = []
    for k in range(a, b):
        l = L[k]
        if HEAD.match(l):
            n = pag(l)
            if n and 1 <= n <= 700:
                out.append(f'[pág. {n}]')
                pgs.append(n)
            continue
        out.append(l.rstrip())
    t = re.sub(r'[ ]{2,}', ' ', '\n'.join(out))
    return re.sub(r'\n{3,}', '\n\n', t).strip('\n'), pgs


def trecho(cap):
    """(a, b) de Lápide para o capítulo NV; o Vulg VI vai em 5 (a primeira parte) e em 6."""
    if cap == 5:
        return [(ini[5], fim[5], 'cap. V (Vulg. 5 = NV 5,1-19)'), (ini[6], fim[6], 'cap. VI, começo (Vulg. 6,1-7 = NV 5,20-26; o cap. VI inteiro vem junto)')]
    if cap == 6:
        return [(ini[6], fim[6], 'cap. VI (Vulg. 6,1-30 = NV 5,20–6,23; Lápide trata o capítulo como um só)')]
    return [(ini[cap], fim[cap], f'cap. {cap}')]


n_arq = 0
for cap in C.CAPS:
    partes = []
    for a, b, rot in trecho(cap):
        t, pgs = limpar(a, b)
        partes.append((rot, t, pgs))
    pgsall = sorted(x for r, t, pg in partes for x in pg)
    if pgsall:
        med = pgsall[len(pgsall) // 2]
        pgsall = [x for x in pgsall if abs(x - med) <= 15]  # tira números mal lidos pelo OCR
        if len(pgsall) < 3:
            pgsall = []  # poucos cabeçalhos legíveis: não estima
    corpo = '\n\n'.join(f'**[Lápide, In Leviticum, {r}]**\n\n{t}' if len(partes) > 1 else t for r, t, pg in partes)
    extra = ''
    if cap == 5:
        extra = ' (o cap. V de Lápide = NV 5,1-19; o VI = NV 5,20–6,23, junto)'
    if cap == 6:
        extra = ' (Lápide VI = Vulg. 6,1-30 = NV 5,20–6,23)'
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637), jesuíta (escritor, não canonizado)',
        'Obra': 'Commentaria in Scripturam Sacram: In Leviticum',
        'Passagem': f'Lv {cap}; Lápide, ' + ', '.join(r.split(' (')[0] for r, t, pg in partes) + extra,
        'Edição': 'ed. Vivès, Paris 1866-68, t. II (Levítico, Números e Deuteronômio)' + (f', pp. ~{min(pgsall)}–{max(pgsall)} (lidas nos cabeçalhos do OCR, sem os números destoantes; ±3)' if pgsall else ''),
        'Fonte': URL,
        'Cobre': 'o capítulo inteiro, versículo a versículo, com a SYNOPSIS CAPITIS' + ('; mais o ARGUMENTUM IN LEVITICUM (introdução)' if cap == 1 else '') + ('; os capítulos V e VI de Lápide' if cap == 5 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (' + OCR + '): estropia «æ» (vira «ZE», «Z», «œ»), mistura as notas marginais ao texto e perde números de versículo; '
            'os cabeçalhos de página viram «[pág. N]» só quando o OCR leu o número. Lápide cita os Padres e os exegetas (Orígenes, Hesíquio, Jerônimo, Agostinho, Ruperto, '
            'Tostado/Abulense, Lira, Masio, Serário, Bonfrério): as citações dele se conferem no original antes de entrar como dos Padres. '
            'Numeração dos capítulos de Lápide: a da Vulgata, que difere da NV só em Lv 5,20–6,23 (Lápide V–VI).')
    C.gravar(cap, 'lapide-commentaria-in-leviticum', 'Cornélio a Lápide, Commentaria in Leviticum', campos, corpo, nota)
    n_arq += 1
    print(f'Lv {cap:2d}: {len(corpo)//1024:3d} KB  pp. {min(pgsall) if pgsall else "?"}–{max(pgsall) if pgsall else "?"}')
print(n_arq, 'arquivos')
C.finalizar()
