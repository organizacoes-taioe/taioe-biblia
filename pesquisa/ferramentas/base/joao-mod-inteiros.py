"""Bossuet (Méditations: a Ceia e o discurso, Jo 6, 13–17), Teresinha (Ms C sobre Jo 17) e pistas do De Trinitate e do Adversus Praxean.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-mod-inteiros.py"""
import html, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
M = importlib.import_module('joao-mod-comum')
CA = os.path.join(C.RAIZ, 'cache')

L = C.ler(C.baixar('https://archive.org/download/mditationssurl12boss/mditationssurl12boss_djvu.txt', 'bossuet_meditations_djvu.txt')).split('\n')
DIA = re.compile(r"^\s*(PREMIER|[IVXL1l][IVXLePYK0-9T1l'*°« ]{0,10}?[eP°K*]?)\s+JOUR\b")


def dias(a, b):
    ix = [i for i in range(a, b) if DIA.match(L[i])]
    return ix, ix[1:] + [b]


p1 = dias(17370, 25291)
p2 = dias(25893, 37678)
assert len(p1[0]) == 54 and len(p2[0]) == 77, (len(p1[0]), len(p2[0]))
MAPA = {6: [(p1, 1, 25, 39)], 13: [(p1, 1, 1, 21), (p2, 2, 4, 5)], 14: [(p2, 2, 6, 11), (p2, 2, 76, 76)], 15: [(p2, 2, 12, 27)], 16: [(p2, 2, 28, 43)], 17: [(p2, 2, 44, 75), (p2, 2, 77, 77)]}
for cap, faixas in MAPA.items():
    partes, rot = [], []
    for (ix, fim), parte, a, b in faixas:
        partes.append('\n'.join(L[ix[a - 1]:fim[b - 1]]))
        rot.append(f'La Cène, parte {parte}, dias {a}–{b}' if a != b else f'La Cène, parte {parte}, dia {a}')
    C.gravar(cap, 'bossuet-meditacoes-ceia', f'Bossuet: Méditations sur l’Évangile, a Ceia (Jo {cap})',
             {'Autor': 'Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'Obra': 'Méditations sur l’Évangile, ' + '; '.join(rot), 'Passagem': f'Jo {cap}', 'Edição': 'Paris, 1839 (OCR)',
              'Fonte': 'https://archive.org/details/mditationssurl12boss', 'Cobre': 'as meditações do dia inteiras', 'Oriental': 'não', 'Língua': 'fr'}, '\n\n'.join(partes),
             nota='OCR não corrigido. Repartição por capítulo pelo começo de cada dia.' + (' Os dias 25–39 tratam da Eucaristia sobre Jo 6.' if cap == 6 else ''))
C.pista(13, 'mod-outros', 'Bossuet, Méditations, La Cène parte 1, dias 22–24 e 40–54 (a Eucaristia pelos sinóticos e 1 Cor 11) e parte 2, dias 1–3 (Lc 22): não cortados.')

t = C.ler(os.path.join(CA, 'cantico', 'modernos', 'santos', 'ter-msc.html'))
out = []
for m in re.finditer(r'"(content_one|content_two)"\s*:\s*"((?:[^"\\]|\\.)*)"', t, re.S):
    try:
        out.append(json.loads('"' + m.group(2) + '"', strict=False))
    except ValueError:
        pass
t = '\n'.join(out)
t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?i)<(br|/p|p)\b[^>]*>', '\n', t)))
t = re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[\xa0 \t]+', ' ', t))
i = min((x for x in (t.find(k) for k in ('que vous m’avez donnés', "que vous m'avez donnés", 'vous m’avez donn')) if x >= 0), default=-1)
if i >= 0:
    a = t.rfind('\n\n', 0, max(0, i - 1500))
    C.gravar(17, 'teresinha-manuscrito-c-jo17', 'Santa Teresa do Menino Jesus: Manuscrito C, a oração sacerdotal (Jo 17)',
             {'Autor': 'Santa Teresa do Menino Jesus (1873–1897)', 'Obra': 'Manuscrito C (fim)', 'Passagem': 'Jo 17', 'Edição': 'Archives du Carmel de Lisieux', 'Fonte': 'https://archives.carmeldelisieux.fr/',
              'Cobre': 'do trecho sobre a oração de Jesus até o fim do manuscrito', 'Oriental': 'não', 'Língua': 'fr'}, t[max(a, 0):][:14000].strip(), nota='Edição moderna: citação curta.')
else:
    print('teresinha: não achado')

for idno, obra, pl in ((7441, 'Agostinho, De Trinitate', 'PL 42'), (64, 'Tertuliano, Adversus Praxean', 'PL 2')):
    ls = C.cc_linhas(idno)
    por = {}
    for k, l in enumerate(ls):
        for m in re.finditer(r'(?<![I1-3] )(?:Joan|Ioan|Joann)\.?\s*,?\s*([IVXLivxl]+)\b(?:\s*[,.]\s*(\d{1,2}))?', l):
            try:
                c = C.romano(m.group(1))
            except KeyError:
                continue
            if 1 <= c <= 21 and (idno == 64 or c == 1 or 14 <= c <= 17):
                por.setdefault(c, []).append(f'col. {C.ultima_col(ls, k)}' + (f' (v. {m.group(2)})' if m.group(2) else ''))
    for c, xs in por.items():
        xs = list(dict.fromkeys(xs))
        C.pista(c, 'mod-trindade', f'{obra} ({pl}; cc {idno}), trata Jo {c}: ' + '; '.join(xs[:15]) + (f'; mais {len(xs) - 15}' if len(xs) > 15 else ''))
    print(idno, {c: len(v) for c, v in por.items()})
C.pista(1, 'mod-outros', 'Antônio de Pádua, Boaventura (nas obras deste grupo) e Lourenço de Bríndisi: sem texto no cache; não cortados. O comentário de Boaventura a João é do grupo lat.')
C.gravar_extras('mod-outros')
C.gravar_extras('mod-trindade')
C.finalizar()
M.registrar('joao-mod-inteiros.py', 'Bossuet (a Ceia: 6, 13–17), Teresinha (17), pistas De Trinitate e Adversus Praxean', [6, 13, 14, 15, 16, 17], 'Bossuet: OCR', 7)
