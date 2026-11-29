"""Cornélio a Lápide, Commentaria in Josue (ed. Lyon, J. B. Pelagaud, t. II = Josué a Macabeus), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-lapide.py

Baixa UMA vez o OCR do archive.org (https://archive.org/details/commentariainscr02lapi; texto em
.../download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt, 7,5 MB, 152 mil linhas; é a edição de LYON, Pelagaud, e não a Vivès de
`..._0`, que é o t. II = Levítico a Deuteronômio) para pesquisa/cache/josue/lapide_lyon_t2_djvu.txt e grava
josue/<ccc>/base/lapide-commentaria-in-iosue.md. O comentário a Josué ocupa as linhas ~392–12678 (pp. ~7–~92 do volume); cada um dos 24 capítulos
tem «CAPUT … / SYNOPSIS CAPITIS» (o OCR estropia «GAPUT», «DEGIMUM», «3YN0PSIS»; os caps. V e XVIII foram achados por «SYNOPSIS» com o
OCR estragado e pelo cabeçalho de página «COMMENTARIA IN JOSUE. Cap. N.») e depois o texto versículo a versículo. O capítulo n de Lápide é o Js n (Vulgata = NV).
Páginas: o cabeçalho de página («COMMENTARIA IN JOSUE. Cap. XVIII. 79») dá o número impresso; a faixa de cada capítulo é interpolada
(~133 linhas de OCR por página): é estimativa. Página impressa P = folha (leaf) P+8 do archive.org (imagem https://archive.org/download/
commentariainscr02lapi/page/n<P+7>.jpg, de contagem 0; conferido em P=7 → leaf 15 e P=79 → leaf 87).
O OCR é bom mas estropia «æ» (vira «ce», «a»), as notas marginais entram no meio do texto e os números de versículo se perdem:
conferir na imagem antes de citar.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')

SYN = re.compile(r'^\s*[A-Z3]\w?YN[O0]PS[IL]S\s+[CG]API[TL]IS', re.I)
sy = [i for i in range(380, 12700) if SYN.match(L[i])]
# o OCR perdeu «SYNOPSIS» do cap. V (3187, «3YN0PSIS» não casa em alguns casos) e do XVIII (10737, «^YNOPSIS»)
EXTRA = {5: 3187, 18: 10737}
syn = {}
ordem = sorted(set(sy) | set(EXTRA.values()))
assert len(ordem) == 24, (len(ordem), ordem)
for c, i in enumerate(ordem, start=1):
    syn[c] = i
assert syn[5] == 3187 and syn[18] == 10737 and syn[1] == 432 and syn[24] == 11969, syn

ini = {}
for c, i in syn.items():
    j = i - 1
    while j > i - 8 and not re.search(r'[CG]APU[TL]|COMMENTARIA', L[j], re.I):
        j -= 1
    ini[c] = j if re.search(r'[CG]APU[TL]', L[j], re.I) else i
FIM = next(i for i in range(ini[24], ini[24] + 1500) if re.match(r'^\s*COMMENTARIA\s*$', L[i]))
assert 12600 < FIM < 12700, FIM
fim = {c: (ini[c + 1] if c < 24 else FIM) for c in range(1, 25)}

HEAD = re.compile(r'^\s*(?:\S{0,4}\s+)?(?:COMMENTARIA|GOMMENTA\w+|COMMEjNTAhlA)\s+(?:IN|LN)\s+JOSUE\W+C?[Gg]?ap\.\s+\S+\s*(\d{1,3})?\s*$', re.I)
HEAD2 = re.compile(r'^\s*(?:IN\s+)?JOSUE\W+(?:Cap|Gap|cap)\.\s+\S+?\W*\s*(\d{1,3})?\s*$')


def pag(l):
    for r in (HEAD, HEAD2):
        m = r.match(l)
        if m and m.group(1):
            return int(m.group(1))
    return None


# âncoras: poucos cabeçalhos de página têm o número bem lido pelo OCR («IN JOSUE. Cap. I. 7», «Cap. XVIII. 79», «Cap. XXIV. 89»; «IIK 35» e «VI. 29»
# são leituras estragadas de 15 e ~30). ~133 linhas de OCR por página impressa; o erro da estimativa é de uns 3 páginas.
anc = [(1012, 7), (2052, 15), (4045, 30), (7398, 55), (10867, 79), (11898, 89)]


def pagina(linha):
    if linha <= anc[0][0]:
        return anc[0][1] - (anc[0][0] - linha) / 133
    for (i0, p0), (i1, p1) in zip(anc, anc[1:]):
        if i0 <= linha <= i1:
            return p0 + (p1 - p0) * (linha - i0) / max(1, i1 - i0)
    i0, p0 = anc[-1]
    return p0 + (linha - i0) / 133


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
        if HEAD.match(l) or HEAD2.match(l):
            n = pag(l)
            if n:
                out.append(f'[pág. {n}]')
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
        'Obra': 'Commentaria in Scripturam Sacram: In Josue',
        'Passagem': f'Js {cap}; Lápide, cap. {rom(cap)}',
        'Edição': f'ed. Lyon, J. B. Pelagaud, t. II (Josué a Macabeus), {pg}; folha do archive.org = página + 8',
        'Fonte': URL,
        'Cobre': 'o capítulo inteiro, versículo a versículo, com a SYNOPSIS CAPITIS',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (' + OCR + '): estropia «æ», mistura as notas marginais ao texto e perde números de versículo. Os cabeçalhos de página viram «[pág. N]»; '
            'o intervalo de páginas do campo Edição é estimado (leaf = página + 8). Lápide cita os Padres e os exegetas (Orígenes, Jerônimo, Agostinho, Ruperto, '
            'Tostado/Abulense, Lira, Masio, Serário, Bonfrério): as citações dele se conferem no original antes de entrar como dos Padres.')
    C.gravar(cap, 'lapide-commentaria-in-iosue', 'Cornélio a Lápide, Commentaria in Josue', campos, txt, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {len(txt)//1024:3d} KB  {pg}')
print(n_arq, 'arquivos')
C.finalizar()
