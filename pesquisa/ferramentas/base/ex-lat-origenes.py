"""Orígenes, Homiliae in Exodum (13 homilias, latim de Rufino; GCS 29 = Origenes Werke VI, Baehrens 1920), cortadas por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-origenes.py

Baixa UMA vez o OCR do archive.org (https://archive.org/details/origenes-werke.-bd-6-1920; 1,6 MB; abre com Gênesis, depois o Êxodo, linhas
~11745–21060 do texto, depois o Levítico) para pesquisa/cache/exodo/origenes_gcs6_djvu.txt e grava exodo/<ccc>/base/origenes-homilias-in-exodum.md.
Os inícios de homilia e de § são achados pelos títulos «HOMILIA …» (numeral estragado pelo OCR) e pelas marcas «N. » no começo da linha;
conferidos abaixo por uma frase do começo. O corte por § é pelo assunto e pelas referências «Exod. N, V» do aparato (conferido por amostra).
Mapa (NV): ver MAPA. Homilias: H1 Êx 1,1-14; H2 1,15-2,10; H3 4,10 e 5,1; H4 as dez pragas (7–12); H5 12,37–14,16 (§§1–2 → 12 e 13,20; §§3–5 → 14); H6 o cântico (15,1-21);
H7 Mara e o maná (15,22–16); H8 o Decálogo (20); H9 o tabernáculo (25–30, aproximado); H10 21 (a mulher grávida, 21,22-25); H11 17–18 (+19,2);
H12 o rosto de Moisés (34,29-35); H13 as ofertas (35).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = 'https://archive.org/details/origenes-werke.-bd-6-1920'
OCR = 'https://archive.org/download/origenes-werke.-bd-6-1920/Origenes%20Werke.%20Bd%206%2C%201920_djvu.txt'
T = C.ler(C.baixar(OCR, 'origenes_gcs6_djvu.txt', minimo=100000)).split('\n')

# início de cada homilia (linha, base 0 = n.º da linha do grep - 1) e frase de conferência
HI = {1: (11752, 'Videtur mihi unusquisque'), 2: (12348, 'De obsetrieibus'), 3: (12896, 'gracili voce'), 4: (13625, 'De decem plagis'),
      5: (14441, 'De profectione'), 6: (14979, 'De cantico'), 7: (15838, 'De amaritudine'), 8: (16711, 'De initio Decalogi'),
      9: (17943, 'De tabernaculo'), 10: (18663, 'De muliere praegnante'), 11: (19220, 'De siti populi'), 12: (19909, 'De vultu Moysi'),
      13: (20373, 'De his, quae offeruntur'), 14: (21060, 'LEVITICUM')}
for n, (i, f) in HI.items():
    janela = ' '.join(T[i - 1:i + 12])
    assert f.lower() in janela.lower() or n == 14, (n, f)
SEC = re.compile(r'^([0-9]{1,2} )?([0-9]{1,2})\. [A-Za-z>»<]')
PAR = {}  # {(h, §): linha}
for h in range(1, 14):
    a, b = HI[h][0], HI[h + 1][0]
    ult = 0
    for i in range(a, b):
        m = SEC.match(T[i])
        if m and int(m.group(2)) in (ult + 1, ult + 2) and (h, int(m.group(2))) not in PAR:
            ult = int(m.group(2))
            PAR[(h, ult)] = i
    PAR[(h, 'ini')] = a
    PAR[(h, 'fim')] = b
    PAR[(h, 'n')] = ult
# § que o OCR não achou ou que são saltados (conferidos à mão)
assert PAR[(7, 'n')] >= 8 and PAR[(5, 'n')] == 5 and PAR[(11, 'n')] == 6 and PAR[(2, 'n')] == 4 and PAR[(13, 'n')] == 7 and PAR[(3, 'n')] == 3


def lin(h, s):
    if s == 'ini':
        return HI[h][0]
    if s == 'fim':
        return HI[h + 1][0]
    return PAR[(h, s)]


def seg(h, a='ini', b='fim', rot=None):
    """linhas da homilia h do § a até antes do § b (b = 'fim': até o fim da homilia); a=2 começa em «2.»"""
    ini = lin(h, a)
    if a == 1 or a == 'ini':
        ini = HI[h][0]
    fim = lin(h, b) if b != 'fim' else HI[h + 1][0]
    return (h, ini, fim, rot)


def rot(h, a, b, extra=''):
    return f'H{h}' + ('' if a == 'ini' and b == 'fim' else f', §§{a}–{b - 1}' if isinstance(b, int) and b - 1 > a else f', §{a}') + extra


MAPA = {
    1: [(seg(1), 'H1 (Êx 1,1-14: os nomes dos filhos de Israel que entraram no Egito, o rei que não conheceu José; proêmio: a Escritura como semente)'),
        (seg(2, 'ini', 4), 'H2, §§1–3 (Êx 1,15-22: as parteiras, os meninos varões lançados ao rio)')],
    2: [(seg(2, 4, 'fim'), 'H2, §4 (Êx 2,1-10: o nascimento de Moisés, a cesta de papiro)')],
    4: [(seg(3, 'ini', 3), 'H3, §§1–2 (Êx 4,10: «sou fraco de voz e tardo de língua»; Moisés «instruído em toda a sabedoria dos egípcios», Êx 2,11 e 7,1)')],
    5: [(seg(3, 3, 'fim'), 'H3, §3 (Êx 5,1: «deixa ir o meu povo para me servir no deserto»)')],
    7: [(seg(4), 'H4 (as dez pragas, inteira: a vara de Aarão feita serpente, Êx 7,10-12; a água em sangue, 7,14-25; pormenores nos §§4–9)')],
    8: [(seg(4), 'H4 (as dez pragas, inteira: rãs, mosquitos e moscas, Êx 8; também em Êx 7, 9–12)')],
    9: [(seg(4), 'H4 (as dez pragas, inteira: peste do gado, úlceras, granizo, Êx 9; também em Êx 7–8, 10–12)')],
    10: [(seg(4), 'H4 (as dez pragas, inteira: gafanhotos e trevas, Êx 10; também em Êx 7–9, 11–12)')],
    11: [(seg(4), 'H4 (as dez pragas, inteira: a última praga, Êx 11 e 12,29-30; só aproximado: a homilia trata das dez de uma vez)')],
    12: [(seg(4), 'H4 (as dez pragas, inteira; aproximado para Êx 12)'),
         (seg(5, 'ini', 3), 'H5, §§1–2 (Êx 12,37: «partiram de Ramessés para Socot»; a ordem das etapas)')],
    14: [(seg(5, 3, 'fim'), 'H5, §§3–5 (Êx 14,2: entre Epauleum e Magdolum, diante de Beelsefon; o mar Vermelho; Moisés fere o mar com a vara)')],
    15: [(seg(6), 'H6 (Êx 15,1-21: o cântico de Moisés, versículo a versículo)'),
         (seg(7, 'ini', 5), 'H7, §§1–4 (Êx 15,22-27: Mara, a água amarga e o lenho; Elim, as doze fontes e as setenta palmeiras)')],
    16: [(seg(7, 5, 'fim'), 'H7, §§5–8 (Êx 16: o maná e as codornizes)')],
    17: [(seg(11, 'ini', 5), 'H11, §§1–4 (Êx 17,1-16: a sede em Rafidim, Amalec e Moisés de braços erguidos)')],
    18: [(seg(11, 5, 'fim'), 'H11, §§5–6 (Êx 18: Jetro visita Moisés e lhe dá o conselho dos juízes; no fim passa a Êx 19)')],
    19: [(seg(11, 6, 'fim'), 'H11, §6 (Êx 18,13-27, com o começo de Êx 19,2.10-15 no fim; aproximado)')],
    20: [(seg(8), 'H8 (Êx 20,2-6: o começo do Decálogo, «não terás outros deuses», «Deus zeloso»)')],
    21: [(seg(10), 'H10 (Êx 21,22-25: a mulher grávida ferida na briga, a pena de talião; Êx 21,2 no § 1)')],
}
for cap in (25, 26, 27, 28, 29, 30):
    MAPA[cap] = [(seg(9), 'H9 (o tabernáculo, inteira: Êx 25 as ofertas, a arca e o propiciatório, 25,17-20; 26 as cortinas; 27 o altar; 28 as vestes e o racional; 29,22.26; 30,10; aproximado: a homilia trata do conjunto)')]
MAPA[34] = [(seg(12), 'H12 (Êx 34,29-35: o rosto glorioso de Moisés e o véu; 2Cor 3)')]
MAPA[35] = [(seg(13), 'H13 (Êx 35,4-29: as ofertas para o tabernáculo, cada um «como o coração lhe pediu»; 36,1 ss. de passagem)')]

CAB = re.compile(r'^\s*(in Exodum Hom|“? ?in Exodum|Origenes( VI)?\.?\s*\d*\s*$|\d+ Lomm\.|\d+ Del\.)', re.I)
NUM = re.compile(r'^\s*\d{1,3}\s*$')


def limpar(a, b):
    out = [l.rstrip() for l in T[a:b] if not (NUM.match(l) or CAB.match(l))]
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip('\n')


n_arq = 0
for cap in C.CAPS:
    if cap not in MAPA:
        continue
    partes = [(r, limpar(a, b)) for (h, a, b, _), r in MAPA[cap]]
    corpo = '\n\n'.join(f'**[Orígenes, Homiliae in Exodum, {r}]**\n\n{t}' for r, t in partes)
    aprox = any('aproximado' in r or 'inteira' in r for r, t in partes)
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253)',
        'Obra': 'Homiliae in Exodum (versão latina de Rufino)',
        'Passagem': f'Êx {cap}; ' + '; '.join(r.split(' (')[0] for r, t in partes),
        'Edição': 'GCS 29 (Origenes Werke VI), Baehrens, Leipzig 1920, pp. 145–285; PG 12 e Lommatzsch t. 9 (páginas «Del.» e «Lomm.» nas margens do texto)',
        'Fonte': URL,
        'Cobre': 'a(s) homilia(s) que comentam este capítulo' + ('; corte aproximado (homilia que percorre vários capítulos de uma vez, posta inteira em cada um)' if aprox else ', inteiras ou no trecho (§) indicado'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (' + OCR + '): traz o aparato crítico (variantes, «vgl.», referências «Exod. N, V»), as margens «Lomm.»/«Del.» e os números de linha, '
            'perde linhas, estropia letras (c/e, n/u, i/l) e mistura grego e latim (fragmentos gregos de Orígenes no aparato). Serve para achar o trecho; para citar, transcrever da imagem. '
            'Orígenes não é santo: citar como «Orígenes», na versão latina de Rufino. Cita a LXX/Vetus Latina: as palavras entre «>…<» são citações do Êxodo '
            'que podem diferir da Nova Vulgata. Numeração dos capítulos: Nova Vulgata (= hebraico).')
    C.gravar(cap, 'origenes-homilias-in-exodum', 'Orígenes, Homiliae in Exodum (Rufino)', campos, corpo, nota)
    n_arq += 1
    print(f'Êx {cap:2d}: ' + '; '.join(r.split(' (')[0] for r, t in partes) + f'  {len(corpo)//1024} KB')
for cap in C.CAPS:
    if cap not in MAPA:
        C.ausente(cap, 'latinos-origenes', 'Orígenes, Homiliae in Exodum: nenhuma homilia comenta este capítulo (as 13 homilias ficam em Êx 1, 2, 4, 5, 7–12, 14–21, 25–30, 34, 35)')
C.pista(3, 'latinos-origenes', 'Orígenes, Hom. in Exodum H3 §1 e H13 aludem à sarça (Êx 3,5) de passagem (H12 cita Êx 3,5 e 4,6); sem homilia sobre a sarça')
C.pista(13, 'latinos-origenes', 'Orígenes, Hom. in Exodum H5 §§1–2 (Êx 12,37 «de Ramessés a Socot»; Socot e Etam, 13,20): posta em Êx 12; sem trecho próprio em Êx 13')
C.pista(36, 'latinos-origenes', 'Orígenes, Hom. in Exodum H13 cita Êx 36,2 e 36,1 ss.: ver Êx 35')
C.pista(32, 'latinos-origenes', 'Orígenes, Hom. in Exodum H13 cita Êx 32,3-4 (o ouro do bezerro, as «argolas»): ver Êx 35')
C.gravar_extras('latinos-origenes')
print(n_arq, 'arquivos')
C.finalizar()
