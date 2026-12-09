"""Orígenes, Homiliae in librum Iudicum (9 homilias, latim de Rufino; GCS 30 = Origenes Werke VII, Baehrens 1921, pp. 464–522), cortadas por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-origenes.py

Baixa UMA vez o OCR do archive.org (https://archive.org/details/origenes-werke.-bd-7-1921; o mesmo de Números e Josué; 1,9 MB) e grava
juizes/<ccc>/base/origenes-homilias-in-librum-iudicum.md. As homilias sobre Juízes ocupam as posições ~1304200–1458600 do texto (depois vêm os índices).
O OCR erra os numerais dos títulos («HOMILIA I» na H2, «Il» na H3, «VW» na H5, «VI» na H7, «VII» na H8, «IX» na H9; os títulos de H1 e H6 sumiram ou saíram
«HOMI1Lla I»): as posições foram achadas à mão e conferidas pelos cabeçalhos de página «in Lib. Iudicum Homilia N, §» e pelo assunto.
Mapa homilia → Jz (Nova Vulgata = hebraico; Orígenes cita a Vetus Latina/LXX):
H1 (p. 464–471, sem título no OCR: «Lector quidem praesentis lectionis…», Jz 2,7: «serviu o povo ao Senhor todos os dias de Josué») → Jz 2;
H2 (Jz 2,8: «morreu Josué filho de Nun»; o que é morrer em Cristo) → Jz 2; H3 (Jz 2,14–3,30: entregues aos inimigos; Otoniel e Aod) → Jz 2 e 3
(a homilia entra inteira nos dois); H4 (Jz 3,31–4,3: Samgar, Jabin e Sísara) → Jz 3 e 4 (inteira nos dois); H5 (Jz 4: Débora, Baraque, Jael, Sísara) → Jz 4;
H6 («De cantico, quod cantavit Debbora») → Jz 5; H7 (Jz 6,1: «entregues nas mãos de Madiã») → Jz 6; H8 (Jz 6: «os filhos do Oriente» e Gedeão, em parte) → Jz 6;
H9 (Jz 7: Gedeão e os trezentos escolhidos) → Jz 7. Sem homilia: Jz 1 e Jz 8–21 (a coleção de Rufino termina no meio de Gedeão).
Cada homilia entra inteira (não se cortou por parágrafo). Para citar, transcrever da imagem da página (leaf = página + 36).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = 'https://archive.org/details/origenes-werke.-bd-7-1921'
OCR = 'https://archive.org/download/origenes-werke.-bd-7-1921/Origenes%20Werke.%20Bd%207%2C%201921_djvu.txt'
T = C.ler(C.baixar(OCR, 'origenes_gcs7_djvu.txt', minimo=100000))


def pos(frase, depois=0):
    i = T.find(frase, depois)
    assert i > 0, frase
    return i


a1 = pos('1. Lector quidem praesentis lectionis')
a2 = T.rfind('HOMILIA I', 0, pos('De eo, quod seriptum est', a1))
a3 = pos('HOMILIA Il.', a2)
a4 = pos('HOMILIA IV.', a3)
a5 = pos('HOMILIA VW.', a4)
a6 = T.rfind('498 Origenes', 0, pos('De cantico, quod cantavit Debbora', a5))
a7 = pos('HOMILIA VI.', a6)
a8 = pos('HOMILIA VII.', a7)
a9 = pos('HOMILIA IX.', a8)
a10 = pos('REGISTER.', a9)
H = {1: (a1, a2), 2: (a2, a3), 3: (a3, a4), 4: (a4, a5), 5: (a5, a6), 6: (a6, a7), 7: (a7, a8), 8: (a8, a9), 9: (a9, a10)}
# conferência: frase do começo de cada homilia
for n, f in {2: 'defunctus est lesus filius Nave', 3: 'traditi sunt', 4: 'Samegat', 5: 'Debhora et Barac', 6: 'cantico', 7: 'Madıan', 8: 'Orientis', 9: 'trecentis'}.items():
    assert f in T[H[n][0]:H[n][0] + 400], (n, f)
# página de cada homilia (título na página; a H1 e a H6 começam no meio de página)
MAPA = {
    2: [(1, 'H1 (Jz 2,7: «o povo serviu ao Senhor todos os dias de Josué»; os dias de Cristo e os dias do mal)'),
        (2, 'H2 (Jz 2,8: «morreu Josué, filho de Nun»; quem morre e quem vive em Cristo)'),
        (3, 'H3 (Jz 2,14–3,30: entregues às mãos dos inimigos; Otoniel e Aod; inteira, também em Jz 3)')],
    3: [(3, 'H3 (Jz 2,14–3,30: entregues às mãos dos inimigos; Otoniel e Aod; inteira, também em Jz 2)'),
        (4, 'H4 (Jz 3,31–4,3: Samgar, Jabin e Sísara; inteira, também em Jz 4)')],
    4: [(4, 'H4 (Jz 3,31–4,3: Samgar, Jabin e Sísara; inteira, também em Jz 3)'),
        (5, 'H5 (Jz 4: Débora, Baraque, Jael e Sísara)')],
    5: [(6, 'H6 (Jz 5: o cântico de Débora)')],
    6: [(7, 'H7 (Jz 6,1: «entregues nas mãos de Madiã»; a terra descansa enquanto o pecado descansa)'),
        (8, 'H8 (Jz 6: os filhos do Oriente e Gedeão, em parte)')],
    7: [(9, 'H9 (Jz 7: Gedeão e os trezentos escolhidos, as ânforas e as trombetas)')],
}
NUM = re.compile(r'^\s*\d{1,3}\s*$')
CAB = re.compile(r'^\s*(Origenes( VII\.?)?\s*\.?|\d{3}\s+Origenes|\d{3}\s+(Lomm|Del)\.?|in Lib\. Iud\w+ Homilia.*)\s*$')


def limpar(txt):
    out = []
    for l in txt.split('\n'):
        if NUM.match(l) or CAB.match(l):
            continue
        out.append(l.rstrip())
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip('\n')


n_arq = 0
for cap in C.CAPS:
    if cap not in MAPA:
        C.ausente(cap, 'origenes', f'Orígenes, Homiliae in librum Iudicum: nenhuma das 9 homilias trata de Jz {cap} (as homilias vão de Jz 2,7 a Jz 7)')
        continue
    partes = [(rot, limpar(T[H[n][0]:H[n][1]])) for n, rot in MAPA[cap]]
    corpo = '\n\n'.join(f'**[Orígenes, Homiliae in librum Iudicum, {r}]**\n\n{t}' for r, t in partes)
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253)',
        'Obra': 'Homiliae in librum Iudicum (9 homilias, versão latina de Rufino)',
        'Passagem': f'Jz {cap}; ' + '; '.join(r.split(' (')[0] for r, t in partes),
        'Edição': 'GCS 30 (Origenes Werke VII), Baehrens, Leipzig 1921, pp. 464–522; PG 12, 951–990 (colunas de memória, a conferir); Lommatzsch t. 11 (páginas «Del.» e «Lomm.» nas margens do texto)',
        'Fonte': URL,
        'Cobre': 'a(s) homilia(s) que comentam este capítulo, inteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (' + OCR + '): traz o aparato crítico (variantes, «vgl.», referências «Jud. N, V» no pé da página), as margens «Lomm.»/«Del.» e os números de linha, '
            'perde linhas, estropia letras (c/e, n/u, i/l) e às vezes mistura grego e latim. Serve para achar o trecho; para citar, transcrever da imagem (página P = imagem n(P+36)). '
            'Orígenes não é santo: citar como «Orígenes», na versão latina de Rufino. Cita a Vetus Latina/LXX (entre «>…<»), que pode diferir da Nova Vulgata. '
            'As homilias H3 e H4 cobrem dois capítulos de Juízes e entram inteiras nos dois.')
    C.gravar(cap, 'origenes-homilias-in-librum-iudicum', 'Orígenes, Homiliae in librum Iudicum (Rufino)', campos, corpo, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: ' + '; '.join(r.split(' (')[0] for r, t in partes) + f'  {len(corpo)//1024} KB')
C.pista(1, 'origenes', 'Orígenes, Homiliae in librum Iudicum começam em Jz 2,7 (H1): nada sobre Jz 1 (a H2 abre com «morreu Josué», Jz 2,8, que retoma Jz 1,1)')
C.pista(8, 'origenes', 'Orígenes, Hom. in Iudices H9 (Jz 7) termina no fim da coleção de Rufino: a «Gedeão» de Jz 8 não tem homilia')
C.gravar_extras('origenes')
print(n_arq, 'arquivos')
C.finalizar()
