"""Orígenes, Homiliae in Leviticum (16 homilias, latim de Rufino; GCS 29 = Origenes Werke VI, Baehrens 1920, pp. 280–507), cortadas por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-origenes.py

Fonte: o OCR do archive.org (https://archive.org/details/origenes-werke.-bd-6-1920; o mesmo volume do Êxodo; linhas ~21060–36324 do texto, depois
vêm os índices), copiado de pesquisa/cache/exodo/origenes_gcs6_djvu.txt para pesquisa/cache/levitico/. Grava levitico/<ccc>/base/origenes-homilias-in-leviticum.md.
Os inícios de homilia são os títulos «HOMILIA …» (o OCR estraga o numeral: «I» por «II» na H2, «VL», «XIll»; as posições foram achadas à mão pelos títulos «De…»
e conferidas pelos cabeçalhos de página «in Leviticum Homilia N, §»); os inícios de § pelas marcas «N. » no começo da linha. O OCR repete páginas inteiras
(a mesma página sai duas vezes seguidas): as linhas longas repetidas são tiradas. Mapa (NV; Orígenes cita a LXX, que numera Lv 5,20-26 como 6,1-7 e 6,1-23 como 6,8-30): ver MAPA.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = 'https://archive.org/details/origenes-werke.-bd-6-1920'
OCR = 'https://archive.org/download/origenes-werke.-bd-6-1920/Origenes%20Werke.%20Bd%206%2C%201920_djvu.txt'
T = C.ler(C.baixar(OCR, 'origenes_gcs6_djvu.txt', minimo=100000)).split('\n')
# início de cada homilia (linha, base 0) e frase de conferência; 17 = fim
HI = {1: (21069, 'Novissimis diebus|novissimis diebus'), 2: (21630, 'De sacrificiorum ritu'), 3: (22483, 'peceaverit et audierit'), 4: (23502, 'praeteriens prae'),
      5: (24577, 'haec lex peccati'), 6: (26264, 'De indumentis'), 7: (27047, 'vinum et siceram'), 8: (28546, 'mulier quaeeumque'),
      9: (30177, 'repropitiationis'), 10: (31703, 'De ieiunio'), 11: (32117, 'saneti estote'), 12: (32655, 'De magno sacerdote'),
      13: (33549, 'De diebus festis'), 14: (34319, 'De filio mulieris'), 15: (34929, 'De venditionibus'), 16: (35281, 'De benedietionibus'), 17: (36250, '')}
for n, (i, f) in HI.items():
    if n < 17:
        assert re.search(f, ' '.join(T[i:i + 14]), re.I), (n, f)
SEC = re.compile(r'^([0-9]{1,2} )?([0-9]{1,2})\. [A-Za-z>»<]')
PAR = {}
for h in range(1, 17):
    a, b = HI[h][0], HI[h + 1][0]
    ult = 0
    for i in range(a, b):
        m = SEC.match(T[i])
        if m and int(m.group(2)) in (ult + 1, ult + 2) and (h, int(m.group(2))) not in PAR:
            ult = int(m.group(2))
            PAR[(h, ult)] = i
    PAR[(h, 'n')] = ult
HI[17] = (len(T), '')  # a H16 vai até o fim do volume extraído (o OCR não traz mais nada depois; o aparato da última página fica)


def lin(h, s):
    if s == 'ini':
        return HI[h][0]
    if s == 'fim':
        return HI[h + 1][0]
    return PAR[(h, s)]


def seg(h, a='ini', b='fim'):
    return (h, lin(h, a), lin(h, b), a, b)


def r(h, a, b):
    if a == 'ini' and b == 'fim':
        return f'H{h}'
    if b == 'fim':
        return f'H{h}, §§{a}–fim' if a != 'ini' else f'H{h}'
    if a == 'ini':
        return f'H{h}, §§1–{b - 1}' if b - 1 > 1 else f'H{h}, §1'
    return f'H{h}, §§{a}–{b - 1}' if b - 1 > a else f'H{h}, §{a}'


# capítulo do Levítico (NV) -> [(trecho, descrição)]
MAPA = {
    1: [(seg(1), 'Lv 1: o holocausto (1,1-9), com alusões a 2–4'), ],
    4: [(seg(2), 'Lv 4,3-35: o sacrifício pelo pecado do sacerdote ungido, da sinagoga e de quem do povo peca sem querer')],
    5: [(seg(3), 'Lv 5,1-19 (a testemunha que cala, o impuro, o juramento, a oferta pela culpa)'),
        (seg(4, 'ini', 6), 'Lv 5,20-26 (Vulg. 6,1-7: o depósito negado)')],
    6: [(seg(4, 6, 'fim'), 'Lv 6,1-16 (Vulg. 6,8-23: a lei do holocausto e da oblação)'),
        (seg(5, 'ini', 6), 'Lv 6,17-23 (Vulg. 6,24-30: «esta é a lei do pecado»)')],
    7: [(seg(5, 6, 'fim'), 'Lv 7 (a lei da culpa, da paz, do sangue e da gordura)'),
        (seg(6, 'ini', 2), 'Lv 7,23-27 (a gordura e o sangue proibidos)')],
    8: [(seg(6, 2, 'fim'), 'Lv 8 (a consagração de Aarão e as vestes)')],
    10: [(seg(7, 'ini', 4), 'Lv 10,8-15 (vinho e bebida forte proibidos aos sacerdotes; o peito e a espádua)')],
    11: [(seg(7, 4, 'fim'), 'Lv 11 (animais puros e impuros, §§4–7)'), (seg(8, 'ini', 2), 'Lv 11,17 (a ave impura; fim do tema)')],
    12: [(seg(8, 2, 5), 'Lv 12 (a mulher que concebe e dá à luz)')],
    13: [(seg(8, 5, 10), 'Lv 13 (as lepras, §§5–9)')],
    14: [(seg(8, 10, 'fim'), 'Lv 13,45–14 (o leproso e sua purificação, §§10–11)')],
    16: [(seg(9), 'Lv 16: o dia da expiação, os dois bodes, a entrada do pontífice'),
         (seg(10), 'Lv 16,29-31 e 16,10: o jejum do dia da expiação, o bode «no deserto»')],
    19: [(seg(11, 'ini', 2), 'Lv 19,2 / 20,7: «sede santos, porque eu sou santo» (§1)')],
    20: [(seg(11), 'Lv 20,7-22: a santidade; maldizer pai e mãe, adultério (H11 inteira)')],
    21: [(seg(12), 'Lv 21,10-15: o sumo sacerdote (o «grande sacerdote»)')],
    23: [(seg(13, 'ini', 2), 'Lv 23 (as festas); §1')],
    24: [(seg(13, 2, 'fim'), 'Lv 24,1-9 (a lâmpada, o candelabro, a mesa e os pães da proposição)'),
         (seg(14), 'Lv 24,10-23: o filho da israelita e do egípcio que blasfemou')],
    25: [(seg(15), 'Lv 25,29-34: a venda e o resgate das casas')],
    26: [(seg(16), 'Lv 26: as bênçãos (26,3-13)')],
}
CAB = re.compile(r'^\s*(in Leviti\w+ Hom|“? ?in Leviticum|Origenes( VI)?\.?\s*\d*\s*$|\d+ Lomm\.|\d+ Del\.|\d+\s+Origenes|Origenes\s*\d+)', re.I)
NUM = re.compile(r'^\s*\d{1,3}\s*$')
APAR = re.compile(r'^\s*\d+f?\s+(vgl\.|Lev\.|Exod\.|I+ ?Kor|Joh\.|Matth\.|Luc\.|Rom\.|Ps\.|Num\.|Deut\.|Is\.|Jer\.|Hebr\.|Ephes\.)')


def limpar(a, b):
    out, vistos = [], set()
    for l in T[a:b]:
        s = l.rstrip()
        if NUM.match(s) or CAB.match(s):
            continue
        k = re.sub(r'\W+', '', s.lower())
        if len(k) >= 35:
            if k in vistos:
                continue
            vistos.add(k)
        out.append(s)
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip('\n')


n_arq = 0
rel = []
for cap in C.CAPS:
    if cap not in MAPA:
        continue
    partes = [(r(h, x, y), limpar(a, b), d) for ((h, a, b, x, y), d) in MAPA[cap]]
    corpo = '\n\n'.join(f'**[Orígenes, Homiliae in Leviticum, {rr}]** — {d}\n\n{t}' for rr, t, d in partes)
    aprox = cap in (1, 7, 8, 11, 13, 14, 19, 23)
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253)',
        'Obra': 'Homiliae in Leviticum (16 homilias, versão latina de Rufino)',
        'Passagem': f'Lv {cap}; ' + '; '.join(rr for rr, t, d in partes),
        'Edição': 'GCS 29 (Origenes Werke VI), Baehrens, Leipzig 1920, pp. 280–507; PG 12, 405–574; Lommatzsch t. 9 (páginas «Del.» e «Lomm.» nas margens)',
        'Fonte': URL,
        'Cobre': 'a(s) homilia(s) ou §§ que comentam este capítulo' + ('; corte aproximado nas fronteiras de §' if aprox else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org: traz o aparato crítico (variantes, «vgl.», referências «Lev. N, V»), as margens «Lomm.»/«Del.» e os números de linha, perde linhas, estropia letras '
            '(c/e, n/u, i/l, «ae») e mistura grego e latim; páginas repetidas pelo OCR foram desduplicadas (linhas longas repetidas). Serve para achar o trecho; para citar, conferir na imagem. '
            'Orígenes não é santo: citar como «Orígenes», na versão de Rufino. Cita a Vetus Latina/LXX (entre «>…<»), que numera Lv 5,20-26 como 6,1-7 e 6,1-23 como 6,8-30; '
            'aqui o corte já está em numeração da Nova Vulgata (= hebraico). Rufino diz ter abreviado e acrescentado.')
    C.gravar(cap, 'origenes-homilias-in-leviticum', 'Orígenes, Homiliae in Leviticum (Rufino)', campos, corpo, nota)
    n_arq += 1
    print(f'Lv {cap:2d}: ' + '; '.join(rr for rr, t, d in partes) + f'  {len(corpo)//1024} KB')
for cap in C.CAPS:
    if cap not in MAPA:
        C.ausente(cap, 'latinos-origenes', 'Orígenes, Homiliae in Leviticum: nenhuma das 16 homilias comenta este capítulo (ficam em Lv 1, 4–8, 10–14, 16, 19–21, 23–26)')
C.pista(9, 'latinos-origenes', 'Orígenes, Hom. in Leviticum H7 §1 cita Lv 9,7 de passagem (Aarão se aproxima do altar); sem homilia sobre Lv 9')
C.pista(2, 'latinos-origenes', 'Orígenes, Hom. in Leviticum H1 (§2) cita Lv 2,11.14 (oblações: sem fermento, primícias); sem homilia própria; ver Lv 1')
C.pista(3, 'latinos-origenes', 'Orígenes, Hom. in Leviticum H1 (§2) e H3 §5 citam Lv 3,1-3 e 3,3 (sacrifício de paz, gordura); sem homilia própria; ver Lv 1 e 5')
C.pista(17, 'latinos-origenes', 'Orígenes, Hom. in Leviticum H9 cita Lv 17,6 e 17,22 de passagem (sangue na entrada da tenda); sem homilia sobre Lv 17')
C.pista(22, 'latinos-origenes', 'Orígenes, Hom. in Leviticum H5 §7 cita Lv 19,6; Lv 22 sem homilia')
C.pista(27, 'latinos-origenes', 'Orígenes, Hom. in Leviticum: nada sobre Lv 27 (as homilias terminam em Lv 26,13)')
C.gravar_extras('latinos-origenes')
print(n_arq, 'arquivos;', {h: PAR[(h, 'n')] for h in range(1, 17)})
C.finalizar()
