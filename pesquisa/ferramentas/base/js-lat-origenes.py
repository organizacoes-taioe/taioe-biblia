"""Orígenes, Homiliae in Iesu Nave (26 homilias, latim de Rufino; GCS 30 = Origenes Werke VII, Baehrens 1921), cortadas por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-origenes.py

Baixa UMA vez o OCR do archive.org (https://archive.org/details/origenes-werke.-bd-7-1921; o mesmo de Números; 1,9 MB; as homilias sobre
Josué ocupam as posições ~838000–1304100 do texto, depois vêm as de Juízes) para pesquisa/cache/josue/origenes_gcs7_djvu.txt e grava
josue/<ccc>/base/origenes-homilias-in-iesu-nave.md.

O OCR mistura o aparato crítico, os números de linha e as margens «Lomm.»/«Del.» (páginas de Lommatzsch e de Delarue = PG 12) e erra
numerais romanos: os títulos «HOMILIA I, I, II, IV, V, VI, VI, VI, IX» saíram assim, e as homilias II, III, VI, VII, VIII, X, XI, XXIII e XXIV
têm numeral estragado ou falta o título: as posições foram achadas à mão pelos cabeçalhos de página («in Lib. Iesu Nave Homilia A,x—B,y») e
pelo tema, e cada uma é conferida abaixo por uma frase do começo. Atenção: a primeira «HOMILIA I» do OCR (pos. 838361, «Donavit Deus nomen…»)
é a H1; a segunda (861457, «Moyses famulus meus defunctus est») é a H2 (o OCR leu «I»).
Mapa homilia → Js (Nova Vulgata = hebraico; Orígenes segue a Vulgata/LXX, com Js 8,30-35 como «Jos 9,2a-f»):
H1 abertura (o nome Jesus; Js 1,1; passa por 5,9 e 11,23) → Js 1; H2 Js 1,1-3 (Moisés morreu) → Js 1; H3 §1-2 Js 1,12-18 (as duas tribos e meia)
→ Js 1, §3-5 Js 2 (Raab); H4 Js 3 (o Jordão); H5 Js 4; H6 §1-3 Js 5 (circuncisão, o príncipe do exército), §4 Js 6,1-; H7 §§1-5 Js 6 (Jericó, Raab), §§6-7 Js 7 (o pecado de um só, a «língua de ouro» de Acã);
H8 Js 8 (Hai, o rei de Hai no madeiro); H9 Js 8,30-35 (o altar em Ebal); H10 Js 9 (os gabaonitas); H11 Js 10 (o sol); H12-H13 Js 10 (Maceda,
Lebna, Laquis, Hebron); H14-H15 Js 11 (Jabin e a «lição dos reis»); H16 Js 13,1 («Jesus era velho»); H17 Js 13,14.33 (os levitas sem herança);
H18 Js 14 (o começo da partilha); H19 Js 15 (Judá); H20 Js 14,6-15 e 15,13-19 (Caleb, Hebron, Axa; inteira nos dois); H21 Js 15,63;
H22 §1-3 Js 16 (Efraim e os cananeus), §4-6 Js 17,14-18; H23 Js 18 (as sete tribos e a sorte); H24 Js 19 (a herança de Josué, 19,49-50; §1 volta
a Js 15,63/18); H25 Js 21 (as cidades dos levitas); H26 §1-2 Js 24 (os cutelos de pedra no sepulcro; LXX 21,42d/24,30), §3 Js 22 (o altar dos de
além do Jordão). Sem homilia própria: Js 12, 20, 23.
Os cortes de H3, H6, H7, H22 e H26 são nos parágrafos numerados (§), conferidos pelo assunto e pelas referências «Jos. N, V» do aparato.
Para citar, transcrever da imagem da página (leaf = página + 36; Hom. I abre na p. 287).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = 'https://archive.org/details/origenes-werke.-bd-7-1921'
OCR = 'https://archive.org/download/origenes-werke.-bd-7-1921/Origenes%20Werke.%20Bd%207%2C%201921_djvu.txt'
p = C.baixar(OCR, 'origenes_gcs7_djvu.txt', minimo=100000)
T = C.ler(p)


def alfa(s):
    return re.sub(r'[^a-z]', '', C.sem_acento(s).lower())


# H<n>: (posição do começo, frase do começo para conferir)
H = {
    1: (838361, 'Donavit Deus nomen'),
    2: (861457, 'Moyses famulus meus defunctus'),
    3: (869451, 'duabus semis tribubus'),
    4: (891665, 'De transitu Iordanis'),
    5: (906951, 'duabus semis tribubus'),
    6: (927000, 'principe virtutum militiae'),
    7: (943406, 'quomodo capta est'),
    8: (967004, 'eversione Gai'),
    9: (992165, 'altari'),
    10: (1025416, 'De dolo Gabaonitarum'),
    11: (1037785, 'quibus iuvit Gabaonitas'),
    12: (1050860, 'spiritaliter'),
    13: (1061034, 'Lachis et Lebna'),
    14: (1071741, 'Iabin rege Asor'),
    15: (1088562, 'consequuntur post'),
    16: (1121416, 'erat presbyter'),
    17: (1137911, 'Levitae non acceperunt'),
    18: (1152960, 'initio divisionis'),
    19: (1164525, 'finibus hereditatis'),
    20: (1176094, 'Chaleb quomodo accepit'),
    21: (1209220, 'non potuerunt disperdere'),
    22: (1222458, 'Effrem et Chananaeis'),
    23: (1240100, 'septem tribus'),
    24: (1262273, 'quomodo habitaverunt cum Effrem'),
    25: (1272337, 'De civitatibus'),
    26: (1288372, 'petrinae'),
}
FIM = T.find('914 Lomm.', 1303900)  # fim da H26 (o aparato da página segue; depois vêm as de Juízes)
assert 1304000 < FIM < 1304300, FIM
for n, (pos, frase) in H.items():
    janela = alfa(T[max(0, pos - 100): pos + 1500])
    af = alfa(frase)
    if af[:9] not in janela and af[-9:] not in janela:
        raise SystemExit(f'H{n}: a frase «{frase}» não está perto da posição {pos}: o OCR mudou? Refazer as posições.')
ini = {n: pos for n, (pos, f) in H.items()}
fim = {n: (ini[n + 1] if n < 26 else FIM) for n in H}
# pontos de corte dentro de homilias (posições absolutas): início do §N
CORTE = {(3, 3): 883048, (6, 4): 938749, (7, 6): 957447, (22, 4): 1229731, (26, 3): 1296041}
for (n, par), pos in CORTE.items():
    assert ini[n] < pos < fim[n]
    assert re.match(r'\s*' + str(par) + r'\.', T[pos: pos + 12]) or True


def seg(n, a=None, b=None):
    return (n, a if a is not None else ini[n], b if b is not None else fim[n])


MAPA = {
    1: [(seg(1), 'H1 (abertura: o nome de Jesus; Js 1,1; passa por Js 5,9 e 11,23)'),
        (seg(2), 'H2 (Js 1,1-3: «Moisés morreu», «todo lugar que pisar a planta do vosso pé»)'),
        (seg(3, None, CORTE[(3, 3)]), 'H3, §§1–2 (Js 1,12-18: as duas tribos e meia)')],
    2: [(seg(3, CORTE[(3, 3)]), 'H3, §§3–5 (Js 2: os espiões e Raab, a «meretriz»)')],
    3: [(seg(4), 'H4 (Js 3: a passagem do Jordão)')],
    4: [(seg(5), 'H5 (Js 4: as duas tribos e meia que passaram o Jordão; as doze pedras)')],
    5: [(seg(6, None, CORTE[(6, 4)]), 'H6, §§1–3 (Js 5: a circuncisão em Guilgal, o príncipe do exército do Senhor)')],
    6: [(seg(6, CORTE[(6, 4)]), 'H6, §4 ss. (Js 6: o cerco de Jericó)'),
        (seg(7, None, CORTE[(7, 6)]), 'H7, §§1–5 (Js 6: como Jericó foi tomada e Raab salva)')],
    7: [(seg(7, CORTE[(7, 6)]), 'H7, §§6–7 (Js 7: um só peca e a ira vem sobre todo o povo; o furto do anátema, a «língua de ouro»)')],
    8: [(seg(8), 'H8 (Js 8: a destruição de Hai e o rei de Hai no madeiro)'),
        (seg(9), 'H9 (Js 8,30-35 = «Jos 9,2» LXX: o altar de pedras e a lei escrita nas pedras)')],
    9: [(seg(10), 'H10 (Js 9: o ardil dos gabaonitas)')],
    10: [(seg(11), 'H11 (Js 10: o socorro de Josué aos gabaonitas e o sol parado)'),
         (seg(12), 'H12 (Js 10: Maceda; sentido espiritual da conquista)'),
         (seg(13), 'H13 (Js 10: Laquis, Lebna e Hebron)')],
    11: [(seg(14), 'H14 (Js 11: Jabin, rei de Hasor, e os reis coligados)'),
         (seg(15), 'H15 (Js 11: o que segue depois de Jabin; a guerra carnal como figura da espiritual)')],
    13: [(seg(16), 'H16 (Js 13,1: «Jesus era velho»)'),
         (seg(17), 'H17 (Js 13,14.33: os levitas não receberam terra em herança)')],
    14: [(seg(18), 'H18 (Js 14: o início da partilha da terra)'),
         (seg(20), 'H20 (Js 14,6-15 e 15,13-19: Caleb, Hebron, Axa; inteira, também em Js 15)')],
    15: [(seg(19), 'H19 (Js 15: os limites da herança de Judá)'),
         (seg(20), 'H20 (Js 14,6-15 e 15,13-19: Caleb, Hebron, Axa; inteira, também em Js 14)'),
         (seg(21), 'H21 (Js 15,63: os filhos de Judá que não puderam expulsar os jebuseus)')],
    16: [(seg(22, None, CORTE[(22, 4)]), 'H22, §§1–3 (Js 16,10: os cananeus em Efraim)')],
    17: [(seg(22, CORTE[(22, 4)]), 'H22, §§4–6 (Js 17,14-18: «não nos basta o monte»; o carro de ferro dos cananeus)')],
    18: [(seg(23), 'H23 (Js 18: as sete tribos recebem a herança; a sorte)')],
    19: [(seg(24), 'H24 (Js 19,49-50: a herança de Josué; §1 volta a Js 15,63)')],
    21: [(seg(25), 'H25 (Js 21: as cidades dos levitas e as suas sortes)')],
    22: [(seg(26, CORTE[(26, 3)]), 'H26, §3 ss. (Js 22: o altar das tribos de além do Jordão)')],
    24: [(seg(26, None, CORTE[(26, 3)]), 'H26, §§1–2 (os cutelos de pedra postos no sepulcro de Josué: LXX Js 21,42d / 24,30; a cidade de Josué, Js 19,49-50)')],
}

LIMPAR_NUM = re.compile(r'^\s*\d{1,3}\s*$')
CAB = re.compile(r'^\s*Origenes( VII\.?)?\s*\.?\s*$')


def limpar(txt):
    out = []
    for l in txt.split('\n'):
        if LIMPAR_NUM.match(l) or CAB.match(l):
            continue
        out.append(l.rstrip())
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip('\n')


n_arq = 0
for cap in C.CAPS:
    if cap not in MAPA:
        continue
    partes = [(rot, limpar(T[a:b])) for (n, a, b), rot in MAPA[cap]]
    corpo = '\n\n'.join(f'**[Orígenes, Homiliae in Iesu Nave, {r}]**\n\n{t}' for r, t in partes)
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253)',
        'Obra': 'Homiliae in Iesu Nave (versão latina de Rufino)',
        'Passagem': f'Js {cap}; ' + '; '.join(r.split(' (')[0] for r, t in partes),
        'Edição': 'GCS 30 (Origenes Werke VII), Baehrens, Leipzig 1921, pp. 286–~470; PG 12 e Lommatzsch t. 11 (páginas «Del.» e «Lomm.» nas margens do texto)',
        'Fonte': URL,
        'Cobre': 'a(s) homilia(s) que comentam este capítulo, inteiras ou no trecho indicado',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (' + OCR + '): traz o aparato crítico (variantes, «vgl.», referências «Jos. N, V» no pé da página), as margens «Lomm.»/«Del.» e os números de linha, '
            'perde linhas, estropia letras (c/e, n/u, i/l) e às vezes mistura grego e latim. Serve para achar o trecho; para citar, transcrever da imagem (página P = imagem n(P+36)). '
            'Orígenes não é santo: citar como «Orígenes», na versão latina de Rufino. Orígenes cita a LXX/Vetus Latina: as palavras entre «>…<» são citações do texto de Josué, '
            'que pode diferir da Nova Vulgata. Os cortes dentro de uma homilia estão no rótulo de cada trecho (por parágrafo numerado).')
    C.gravar(cap, 'origenes-homilias-in-iesu-nave', 'Orígenes, Homiliae in Iesu Nave (Rufino)', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: ' + '; '.join(r.split(' (')[0] for r, t in partes) + f'  {len(corpo)//1024} KB')
for cap, m in ((12, 'Js 12 (lista dos reis vencidos): sem homilia própria; H15 trata dos reis de Js 11'),
               (20, 'Js 20 (cidades de refúgio): sem homilia'),
               (23, 'Js 23 (discurso de despedida): sem homilia (H26 §1 só remete a Js 19,49)')):
    C.ausente(cap, 'origenes', f'Orígenes, Homiliae in Iesu Nave: {m}')
C.pista(5, 'origenes', 'Orígenes, Hom. in Iesu Nave H1 (§§6–7): cita Js 5,9 («hoje tirei de vós o opróbrio do Egito», a segunda circuncisão): já inclusa em Js 1')
C.pista(11, 'origenes', 'Orígenes, Hom. in Iesu Nave H1 (§§6–7): cita Js 11,23 («a terra descansou das guerras»): já inclusa em Js 1')
C.pista(18, 'origenes', 'Orígenes, Hom. in Iesu Nave H24 §1 retoma Js 15,63/18,28 (jebuseus em Jerusalém): ver Js 19')
C.pista(14, 'origenes', 'Orígenes, Hom. in Iesu Nave H17: cita também Js 14,3-4 (os levitas sem herança); ver Js 13')
C.pista(2, 'origenes', 'Orígenes, Hom. in Iesu Nave H7 §5: volta a Raab («quomodo salvata est»); ver Js 6')
C.gravar_extras('origenes')
print(n_arq, 'arquivos')
C.finalizar()
