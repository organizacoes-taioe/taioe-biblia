"""Orígenes, Fragmenta in Lamentationes (catenas, texto do khazarzar), e Santo Efrém, Threnos (Assemani II, latim do OCR).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-ori-corridos.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
H = importlib.import_module('lm-gregos-comum')
C, G = H.livro('lm')

t = '\n'.join(G.do_cache('esdras/orig-Fragmenta-in-Lamentationes.pdf.txt'))
pos, n, p = [0], 2, 0
while True:
    m = re.compile(r'(?<![\d.])%d\s+(?=\D)' % n).search(t, p)
    if not m or m.start() - p > 8000:
        break
    pos.append(m.start()); p = m.start() + 1; n += 1
assert len(pos) == 118
# 1.º fragmento de cada capítulo, conferido pelo conteúdo
FAIXAS = {1: (1, 44), 2: (45, 64), 3: (65, 91), 4: (92, 118)}
for c, (a, b) in FAIXAS.items():
    seg = t[pos[a - 1]:pos[b] if b < len(pos) else len(t)].strip()
    C.gravar(c, 'origenes-fragmenta', 'Orígenes, Fragmenta in Lamentationes',
             H.campos('Orígenes (c. 185–c. 253; fragmentos de catenas)', 'Fragmenta in Lamentationes', 'lm', c, 'GCS 6 (Klostermann), pelo texto digital de khazarzar; cf. PG 13, 605–662 (colunas de memória: conferir)',
                      G.fonte('Origenes_PG 11-17', 'Fragmenta in Lamentationes.pdf') + ' (nome do arquivo a conferir)', f'fragmentos {a}–{b}'),
             seg, 'Fronteiras de capítulo pelo conteúdo dos fragmentos (um fragmento de borda pode tocar o capítulo vizinho). Edição moderna: citação curta.')
C.ausente(5, 'ori', 'Orígenes, Fragmenta in Lamentationes: os fragmentos conservados param em Lm 4,22; nada sobre o cap. 5.')
H.registrar('lm-ori-corridos.py (Orígenes)', 'Orígenes, fragmentos sobre Lamentações', 'lm', list(FAIXAS), 4, 'nada sobre o 5')

L = C.ler(os.path.join(C.RAIZ, 'cache', 'jo', 'efrem2_djvu.txt')).split('\n')


def latino(l):
    s = re.sub(r'\s', '', l)
    if not s or sum(c.isascii() and c.isalpha() for c in s) / len(s) < 0.75:
        return False
    w = l.split()
    ruim = sum(1 for x in w if re.search('[a-z][A-Z]', x) or len(x) == 1 and x not in 'aàeè&')
    return ruim / len(w) < 0.35 and sum(map(len, w)) / len(w) >= 2.4 and not re.search(r'[\[\]=]|IN JEREM|PROPHET', l)


ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2'
for c, (a, b) in {1: (42977, 43019), 2: (43019, 43050), 3: (43050, 43140)}.items():
    seg = '\n'.join(x.rstrip() for x in L[a:b] if latino(x))
    C.gravar(c, 'efrem', 'Santo Efrém, o Sírio, In Threnos',
             H.campos('Santo Efrém, o Sírio (c. 306–373; atribuído; excertos da catena de Severo)', 'In Jeremiae Threnos annotationes (ex collectaneis Severi)', 'lm', c,
                      'J. S. Assemani, Opera omnia syr. et lat., t. II, Roma 1740 (páginas a conferir)', f'https://archive.org/details/{ID} (OCR _djvu.txt)', 'o que há sobre o capítulo (notas breves)', 'la (do siríaco)'),
             seg, 'OCR da coluna latina (s longo lido como f; siríaco cortado). Corte à mão, aproximado: o OCR dos vv. finais de cada bloco está muito estragado.')
for c in (4, 5):
    C.ausente(c, 'ori', f'Santo Efrém, In Threnos (Assemani II, OCR): não achada nota latina sobre Lm {c} (conferido no OCR, não na imagem).')
H.registrar('lm-ori-corridos.py (Efrém)', 'Efrém, In Threnos', 'lm', [1, 2, 3], 3, '4 e 5 não achados')
for c in C.CAPS:
    C.pista(c, 'ori', 'Só pista (fora da comunhão com Roma; não vai ao site): Isho`dad de Merv, comentário a Lamentações (CSCO); Dionísio bar Salibi. Dados de memória: conferir.')
C.pista(1, 'ori', 'Orígenes, Selecta in Threnos na PG 13 (OCR: cache/isaias/gregos/pg13_djvu.txt, da linha 45094): são os mesmos fragmentos já no base, não cortados de novo.')
C.pista(1, 'ori', 'Sinopse pseudo-Crisóstomo: nada achado sobre Lamentações na seção de Jeremias.')
C.gravar_extras('ori')
C.finalizar()
