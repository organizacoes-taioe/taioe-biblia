"""Textos curtos do Corpus Corporum (cache): Patério, De testimoniis in librum Ecclesiastici (8106); Agostinho, Speculum, «De Ecclesiastico»
(7313); Isidoro, Prooemia (8215); ausentes e pistas do grupo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-curtos.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C


def gravar(slug, autor, obra, por, edicao, fonte, nota, cobre):
    arqs = []
    for c in sorted(por):
        corpo = '\n\n'.join(por[c])
        C.gravar(c, slug, f'{autor}, {obra}', {'Autor': autor, 'Obra': obra, 'Passagem': f'Eclo {c} (nossa numeração)', 'Edição': edicao,
                 'Fonte': fonte, 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=C.NUMERACAO + '\n' + nota)
        arqs.append(f'{c:03d}/base/{slug}.md ({len(corpo)})')
    C.finalizar()
    T.registrar(obra, autor, list(por), arqs, [])


# Patério: cada CAP. vai para o capítulo da primeira nota «Eccli. N, v»
L = C.cc_linhas(8106)
a = next(i for i, l in enumerate(L) if 'De Testimoniis in librum Ecclesiastici' in l)
b = next(i for i in range(a, len(L)) if 'De Testimoniis in Isaiam' in L[i])
ini = [i for i in range(a, b) if re.match(r'\s*CAP(\.|UT)\s+[IVXL]+|\s*CAPUT PRIMUM', L[i])]
notas = dict(re.findall(r'^\s*(\d{4}): (.*)$', '\n'.join(L), flags=re.M))
MAO = {'XIII': 19, 'XV': 22, 'XXI': 34}  # sem chamada legível: pelo lema
por = {}
for n, i in enumerate(ini):
    seg = C.cortar(L, i, ini[n + 1] if n + 1 < len(ini) else b)
    # a nota de rodapé cai no pé da página (às vezes já na seção seguinte): segue a chamada [n] do próprio texto
    refs = [notas[x] for x in re.findall(r'\[(\d{4})\]', seg) if x in notas]
    m = re.search(r'\(Ecclu?[il]?[.,]?\s+([IVXL]+)[,.]', refs[0]) if refs else None
    num = re.match(r'\s*CAP\. ([IVXL]+)', L[i])
    num = num.group(1) if num else ''
    cap = 22 if num == 'XV' else C.romano(m.group(1)) if m else MAO[num]  # XV: a nota diz XX, o lema é 22,2
    por.setdefault(cap, []).append(seg)
gravar('paterio-de-testimoniis', 'Patério (séc. VI–VII)', 'Liber de expositione Veteris ac Novi Testamenti, De testimoniis in librum Ecclesiastici', por,
       'PL 79, a partir da col. 921', C.cc_url(8106), 'Excertos de São Gregório Magno sobre versículos do livro (as notas dão o lugar em Gregório).',
       'as sentenças do capítulo que Patério comenta')

# Agostinho, Speculum
L = C.cc_linhas(7313)
a = next(i for i, l in enumerate(L) if l.strip() == 'DE ECCLESIASTICO.')
b = next(i for i in range(a, len(L)) if L[i].strip() == 'DE TOBIAE LIBRO.')
por = {}
for p in re.split(r'(?=\[(?:Cap\. )?[IVXL]+\.?\])', '\n'.join(L[a:b])):
    m = re.match(r'\[(?:Cap\. )?([IVXL]+)\.?\]', p)
    if m:
        c = C.romano(m.group(1))
        por.setdefault(43 if c == 63 else c, []).append(p.strip())  # «LXIII» é erro por XLIII (Eclo 43,33)
gravar('agostinho-speculum', 'Santo Agostinho (354–430)', 'Speculum, De Ecclesiastico', por, 'PL 34, a partir da col. 948', C.cc_url(7313),
       'Florilégio de preceitos: quase só texto bíblico (latim antigo), útil para o texto, não como comentário.',
       'só os versículos do capítulo que Agostinho escolheu (sem comentário)')

# Isidoro, Prooemia
L = C.cc_linhas(8215)
a = next(i for i, l in enumerate(L) if l.strip() == '202 De Ecclesiastico.')
b = next(i for i in range(a, len(L)) if L[i].strip() == 'De Isaia.')
gravar('isidoro-prooemia', 'Santo Isidoro de Sevilha (c. 560–636)', 'In libros Veteris ac Novi Testamenti prooemia, De Ecclesiastico',
       {1: [C.cortar(L, a, b)]}, 'PL 83, 165–166', C.cc_url(8215), 'Notícia sobre o livro (título e autor).', 'o proêmio ao livro inteiro')

for c in C.CAPS:
    C.ausente(c, 'lat', 'Santo Isidoro, Allegoriae (cc 8202) e De ortu et obitu Patrum (cc 8209): sem menção do livro nem de Sirach (busca por «ecclesiastic» e «sirach»).')
    C.pista(c, 'lat', 'Cornélio Jansênio de Gand, Commentarius in Ecclesiasticum (citado por Lápide e por Palácio): não achado no archive.org (buscas por autor e título; só Provérbios e Salmos).')
    if c <= 7:
        C.pista(c, 'lat', 'Roberto Holcot, In Ecclesiasticum (caps. 1–7): não achado no archive.org (busca por autor; só a Sabedoria).')
C.pista(1, 'lat', 'Lápide, prolegômenos ao Eclesiástico (lapide_commentariainscr09lapi_djvu.txt, antes da linha 6885): não cortados.')
C.pista(1, 'lat', 'Bossuet, prefácio geral dos Libri Salomonis (bossuet_1732_djvu.txt, começo do volume): não cortado.')
C.gravar_extras('lat')
