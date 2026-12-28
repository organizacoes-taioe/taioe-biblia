"""Comentários aos Doze em OCR (archive.org). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-lat-ocr.py <obra>
obra: glosa-lira dionisio alberto sanchez ribera knabenbauer"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dz-lat-comum')
C = T.C
AD = 'https://archive.org/details/'

TIT_KN = re.compile(r'^(?:\W{0,3}(?:\d{1,4}\W{1,5})?|[a-f]\).{3,90}?[ .(])(Os|Ioel|Joel|Am|Abd|Ion|Mich|Nah|Hab|Soph|Agg|Zach|Mal)\.? *(\d{1,2}), *\d')


class Troca:
    """Título «Os. 2, 5»: devolve group(1)=capítulo, group(2)=livro, como T.segmentar espera."""
    class _M:
        def __init__(self, m):
            self.m = m
            self.re = type('R', (), {'groups': 2})

        def group(self, i):
            return self.m.group(3 - i)

    def match(self, l):
        m = TIT_KN.match(l)
        return self._M(m) if m else None


OBRAS = {
    'glosa-lira': ('glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)', 'Biblia sacra cum Glossa ordinaria et Postilla, t. IV, Super duodecim prophetas',
                   'Veneza, 1603, t. IV', AD + 'bibliorumsacror04strauoft', [('glossa_1603_04_djvu.txt', 244600, None, range(12))], T.TIT_OCR,
                   'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem.'),
    'dionisio': ('dionisio-enarratio-in-prophetas-minores', 'Dionísio Cartuxo (1402–1471)', 'Enarrationes in duodecim prophetas minores',
                 'Opera omnia, t. 10, Montreuil, 1900', AD + 'operaomniainunum10deni', [('dionisio_opera10_djvu.txt', 20900, 77756, range(12))], T.TIT_OCR,
                 'OCR sem correção.'),
    'alberto': ('alberto-magno-in-prophetas-minores', 'Santo Alberto Magno (c. 1200–1280)', 'Enarrationes in duodecim prophetas minores',
                'Opera omnia, ed. Borgnet, t. 19, Paris, Vivès, 1892', AD + 'gtu_32400003129685_19', [('alberto19_djvu.txt', 590, None, range(12))], T.TIT_OCR,
                'OCR sem correção.'),
    'sanchez': ('sanchez-commentarii-in-prophetas-minores', 'Gaspar Sánchez SJ (1554–1628)', 'In duodecim prophetas minores commentarii cum paraphrasi',
                '1621', AD + 'bub_gb_cZFBVtGwvl0C', [('sanchez_pm_djvu.txt', 900, 167480, range(12))], T.TIT_OCR, 'OCR sem correção.'),
    'ribera': ('ribera-in-duodecim-prophetas', 'Francisco de Ribera SJ (1537–1591)', 'In librum duodecim prophetarum commentarii',
               '1599', AD + 'ARes18201', [('ribera99_djvu.txt', 35650, None, range(12))], T.TIT_OCR, 'OCR sem correção.'),
    'knabenbauer': ('knabenbauer-commentarius-in-prophetas-minores', 'Joseph Knabenbauer SJ (1839–1911)', 'Commentarius in prophetas minores',
                    'Cursus Scripturae Sacrae, Paris, Lethielleux, 1886, 2 t.', AD + 'commentariusinpr0001jose',
                    [('knab_pm1_djvu.txt', 800, None, range(6)), ('knab_pm2_djvu.txt', 0, 25190, range(6, 12))], Troca(), 'OCR sem correção (hebraico e grego ilegíveis).'),
}
slug, autor, obra, ed, fonte, partes, tit, nota = OBRAS[sys.argv[1]]
por = {}
for nome, A, B, livros in partes:
    L = T.linhas(nome)
    if B is None:  # até o índice do fim
        B = next((i for i in range(int(len(L) * 0.9), len(L)) if re.match(r'^\W*INDEX', L[i])), len(L))
    chs = [k for k in T.CHAVES if k[0] in livros]
    por.update(T.por_ocr(nome, A, B, titulo=tit, bonus=30, passo=20, folga=(25, 15), chaves=chs))
# acertos à mão (título ou lema vistos no OCR)
if sys.argv[1] == 'glosa-lira':
    T.fatias_fixas(por, 'glossa_1603_04_djvu.txt', {(10, 9): (305556, 306636), (10, 10): (306636, 307760)})
if sys.argv[1] == 'ribera':
    T.fatias_fixas(por, 'ribera99_djvu.txt', {(0, 1): (35650, 38900), (0, 2): (38900, 43835)})
feitas, probs = T.gravar(slug, autor, obra, por, ed, fonte, nota + ' Corte pelos títulos «in cap. N» legíveis e pelos trigramas da Nova Vulgata, com folga.',
                         registro=False)
T.registrar(obra, autor + ' ', feitas, probs)
for k in T.CHAVES:
    if k not in feitas:
        print('falta', T.rot(k))
