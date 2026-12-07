"""Hesíquio de Jerusalém (presbítero), Commentarius in Leviticum (só em latim; PG 93, 787–1180; 7 livros), por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-hesiquio.py

Fonte: o PDF do volume 93 da PG no archive.org (https://archive.org/details/patrologiaecursu93mignuoft; 84 MB; o texto de djvu.txt vem com as duas colunas
misturadas linha a linha, por isso se usa o PDF). Baixa UMA vez o PDF, extrai com `pdftotext -bbox` (palavras com coordenadas) as páginas do PDF 396–790 (PG 780–1181),
separa as duas colunas pela metade da página (cabeçalhos de página, y<30, fora), grava o texto em pesquisa/cache/levitico/pg93_hes_cols.txt (2,4 MB, fica) e APAGA o PDF e o
bbox. Hesíquio só existe em latim (tradução da PG, sobre texto de Vetus Latina/LXX; o grego se perdeu): obra de interpretação espiritual, versículo a versículo, em 7 livros.
Como corta: cada bloco começa com a marca «Vers. a-b. « citação da Vulgata »» (o OCR a lê «Vrens.», «Vgns.», «Vins.»…, 215 marcas); o capítulo do Levítico do bloco é o
da citação, achado por 4-gramas da Nova Vulgata (C.lema, mínimo 2); bloco sem acerto fica no capítulo anterior, e o capítulo nunca recua (acerto isolado fora da ordem = erro,
ex.: «5» no meio do cap. 7); os «CAPUT n» de Migne servem de piso (o «VI» da Vulgata vale NV 5, e «CAP. VI PARS ALTERA» vale 6). A numeração da citação é a da Vulgata, mas o lema é em NV, então a conversão (5,20-26 = Vulg. 6,1-7) sai certa. Os «CAPUT n» de Migne (numeração
da Vulgata; o OCR os lê «ΗΠ», «ΣΙ», «XXY»…) vão no cabeçalho. O prefácio («Venerabili diacono Eutychiano…», o argumento do livro) vai em Lv 1.
"""
import os, re, subprocess, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = 'https://archive.org/details/patrologiaecursu93mignuoft'
PDF = 'https://archive.org/download/patrologiaecursu93mignuoft/patrologiaecursu93mignuoft.pdf'
GRUPO = 'latinos-hesiquio'
COLS = C.caminho('pg93_hes_cols.txt')


def extrair():
    if os.path.exists(COLS):
        return
    C.baixar(PDF, 'pg93.pdf', minimo=10000000, timeout=900)
    bb = C.caminho('pg93_bbox.html')
    subprocess.run(['pdftotext', '-f', '396', '-l', '790', '-bbox', '-enc', 'UTF-8', C.caminho('pg93.pdf'), bb], check=True)
    t = C.ler(bb)
    pages = t.split('<page ')[1:]
    W = float(re.search(r'width="([\d.]+)"', pages[0]).group(1))
    out = []
    for pi, pg in enumerate(pages):
        ws = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), html.unescape(m.group(5)))
              for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pg)]
        head = [w for w in ws if w[1] < 30]
        body = [w for w in ws if w[1] >= 30]
        nums = [w[3] for w in head if re.fullmatch(r'\d{3,4}', w[3])]
        for ci, cond in enumerate((lambda w: (w[0] + w[2]) / 2 < W / 2, lambda w: (w[0] + w[2]) / 2 >= W / 2), 1):
            c = sorted((w for w in body if cond(w)), key=lambda w: (w[1], w[0]))
            lines, cur, cy = [], [], None
            for w in c:
                if cy is None or abs(w[1] - cy) <= 3:
                    cur.append(w)
                    cy = w[1] if cy is None else cy
                else:
                    lines.append(cur)
                    cur, cy = [w], w[1]
            if cur:
                lines.append(cur)
            out.append(f'[pdf {pi + 396} c{ci} cab:{",".join(nums)}]')
            for l in lines:
                out.append(' '.join(w[3] for w in sorted(l, key=lambda w: w[0])))
    with open(COLS, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    C.apagar('pg93.pdf')
    C.apagar('pg93_bbox.html')


extrair()
L = C.ler(COLS).split('\n')
# marcas de coluna: «[pdf N cK cab:...]» -> «[PG col. N]» quando o cabeçalho traz um número entre 780 e 1200
for i, l in enumerate(L):
    m = re.match(r'^\[pdf (\d+) c(\d) cab:(.*)\]$', l)
    if m:
        ns = [n for n in re.findall(r'\d+', m.group(3)) if 780 <= int(n) <= 1200]
        L[i] = f'[pág. PDF {m.group(1)}, col. {m.group(2)}' + (f'; cabeçalho PG {ns[0]}' if ns else '') + ']'

a0 = next(i for i, l in enumerate(L) if 'Venerabili diacono' in l) - 3
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^FRAGMENTA\.?\s*$', l))
PAT = re.compile(r'^\W{0,2}([VU][A-Za-z]{1,5}|Ver\w*)\W{0,2}\s?(\d+)\s?[,.;\-–et ]*(\d*)[^«»]{0,12}[«»"“]')
CAP = re.compile(r'^CAP(?:UT|\.) ([IVXLΗΠΣ1lY]+|PRIMUM)\b')
mk = [i for i in range(a0, a1) if PAT.match(L[i])]
FIXROM = {'1I': 'II', 'ΗΠ': 'III', 'ΣΙ': 'XII', 'XXlI': 'XXIII', 'XXY': 'XXV', 'ΗΙ': 'III'}
cabs = []
for i in range(a0, a1):
    m = CAP.match(L[i])
    if m:
        s = m.group(1)
        cabs.append((i, 'I' if s == 'PRIMUM' else FIXROM.get(s, s)))
def piso(i):
    """capítulo NV mínimo no começo da linha i, pelo último «CAPUT n» de Migne (Vulg. VI = NV 5,20–6,23: o VI vale 5 e o «PARS ALTERA» vale 6)."""
    p = 1
    for j, r in cabs:
        if j > i:
            break
        try:
            n = C.romano(r)
        except KeyError:
            continue
        p = 6 if (n == 6 and 'PARS' in L[j]) else (5 if n == 6 else n)
    return p


blocos = [(a0, mk[0])] + [(a, b) for a, b in zip(mk, mk[1:] + [a1])]
caps, atual, res = [], 1, []
for k, (a, b) in enumerate(blocos):
    if k == 0:
        caps.append(1)
        res.append('prefácio')
        continue
    t = ' '.join(L[a:a + 6])
    t = t[t.find('«') + 1:] if '«' in t else t
    lm = C.lema(t, minimo=2)
    atual = max(atual, piso(a))
    if lm and lm[0] >= atual:
        atual = lm[0]
    caps.append(atual)
    res.append(L[a][:30])
por = {c: None for c in C.CAPS}
for (a, b), c in zip(blocos, caps):
    por[c] = (a, b) if por[c] is None else (por[c][0], b)
# o último bloco leva também o que sobra até FRAGMENTA
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Hesíquio, Commentarius in Leviticum: nenhum bloco sobre Lv {cap}.')
        continue
    a, b = por[cap]
    corpo = '\n'.join(L[a:b]).strip('\n')
    corpo = re.sub(r'\n{3,}', '\n\n', corpo)
    rs = [r for i, r in cabs if a <= i < b]
    campos = {
        'Autor': 'Hesíquio de Jerusalém, presbítero (séc. V)',
        'Obra': 'Commentarius in Leviticum (7 livros; só em latim)',
        'Passagem': f'Lv {cap}; ' + ('cabeçalhos «CAPUT ' + ', '.join(rs) + '» de Migne' if rs else 'continuação de capítulo de Migne') + ('; mais o prefácio do autor' if cap == 1 else ''),
        'Edição': 'PG 93, 787–1180 (tradução latina antiga; Bibliotheca Vet. Patrum Lugdun., t. XII)',
        'Fonte': URL,
        'Cobre': 'os blocos «Vers. a-b. « citação »» cujo lema (4-gramas da NV) cai neste capítulo; corte aproximado nas fronteiras entre capítulos (bloco sem lema fica no capítulo anterior)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Texto extraído do PDF do archive.org (OCR com as colunas separadas por coordenada); o OCR estropia letras (n/u, c/e, i/l, «æ»), perde algumas marcas «Vers.» e mistura '
            'as notas de rodapé de Migne (referências bíblicas) ao texto: serve para localizar o trecho, e a citação deve ser conferida na imagem da PG. '
            'A obra só se conserva em latim (o original grego se perdeu); comenta o Levítico segundo a LXX/Vetus Latina em leitura espiritual. '
            'Hesíquio não é santo canonizado: citar como «Hesíquio de Jerusalém, presbítero».' + (' Inclui o prefácio do autor a Eutiquiano.' if cap == 1 else ''))
    C.gravar(cap, 'hesiquio-commentarius-in-leviticum', 'Hesíquio de Jerusalém, Commentarius in Leviticum (latim)', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos;', len(blocos), 'blocos')
for cap in C.CAPS:
    if por[cap]:
        print(f'  Lv {cap:2d}: linhas {por[cap]}')
C.gravar_extras(GRUPO)
C.finalizar()
