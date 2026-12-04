"""São Gregório de Nissa, De vita Moysis (Vida de Moisés; PG 44, 297–430), por episódio → capítulo do Êxodo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-gregos-nissa.py

Fonte: khazarzar, «Gregory of Nyssa_PG 44-46/De vita Mosis.pdf» (cache/exodo/nissa-vita.pdf.txt, copiado de cache/josue/; o PDF segue a ed. moderna de
Musurillo, GNO VII/1, 1964, com parágrafos «1.1»…«2.321»; sem colunas da PG). Livro I = a história (§§ 1.1–1.77; o Êxodo vai de 1.16 a 1.62; 1.63 em diante é Números);
Livro II = a contemplação (§§ 2.1–2.321; o Êxodo vai de 2.1 a ~2.255; depois vêm Números e Deuteronômio). Os parágrafos são paráfrase, sem citação literal da LXX
(a pontuação por 4-gramas não serve): cada § vai ao(s) capítulo(s) pelo episódio, lido no começo do parágrafo (MAPA, à mão). Citação curta: edição moderna.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = C.khazarzar_url('Gregory of Nyssa_PG 44-46', 'De vita Mosis.pdf')
if not os.path.exists(C.caminho('nissa-vita.pdf.txt')):
    C.baixar(URL, 'nissa-vita.pdf', minimo=1000)
t = re.sub(r'\s+', ' ', C.pdf_texto('nissa-vita.pdf').replace('\f', ' '))
t = re.sub(r'Ερευνητικό έργο:.*?προέλευσής του\.', ' ', t)  # rodapé do khazarzar
seq = [(m.start(), int(m.group(1)), int(m.group(2))) for m in re.finditer(r'(?:(?<=\s)|^)(\d{1,2})\.(\d{1,3}) ', t)]
sec, cur = [], (1, 0)
for p, a, b in seq:
    if (a == cur[0] and cur[1] < b <= cur[1] + 2) or (a == cur[0] + 1 and b == 1):
        sec.append((p, a, b))
        cur = (a, b)
assert len(sec) >= 395, len(sec)
S = {}
for k, (p, a, b) in enumerate(sec):
    S[(a, b)] = t[p + len(f'{a}.{b} '):(sec[k + 1][0] if k + 1 < len(sec) else len(t))].strip()


def faixa(liv, a, b):
    return [(liv, i) for i in range(a, b + 1)]


# (livro, §) → capítulos NV; lido no começo de cada §
MAPA = {}
def m(liv, a, b, caps):
    for i in range(a, b + 1):
        MAPA[(liv, i)] = caps
m(1, 16, 16, [1, 2]); m(1, 17, 19, [2]); m(1, 20, 20, [3]); m(1, 21, 21, [3, 4]); m(1, 22, 22, [4]); m(1, 23, 23, [4, 5]); m(1, 24, 24, [5])
m(1, 25, 26, [7]); m(1, 27, 27, [8]); m(1, 28, 28, [8, 9, 10]); m(1, 29, 29, [11, 12]); m(1, 30, 30, [13]); m(1, 31, 32, [14]); m(1, 33, 34, [15])
m(1, 35, 35, [17]); m(1, 36, 38, [16]); m(1, 39, 40, [17]); m(1, 41, 41, [16, 17]); m(1, 42, 46, [19]); m(1, 47, 47, [20]); m(1, 48, 48, [20, 21, 22, 23])
m(1, 49, 49, [24, 25]); m(1, 50, 50, [25, 26]); m(1, 51, 51, [25, 28]); m(1, 52, 56, [28]); m(1, 57, 57, [31, 32]); m(1, 58, 60, [32]); m(1, 61, 61, [35, 40])
m(2, 1, 18, [2]); m(2, 19, 26, [3]); m(2, 27, 38, [4]); m(2, 39, 51, [4]); m(2, 52, 57, [5, 7]); m(2, 58, 63, [5]); m(2, 64, 67, [7]); m(2, 68, 72, [8]); m(2, 73, 79, [7, 8])
m(2, 80, 88, [8, 9, 10]); m(2, 89, 95, [11, 12]); m(2, 96, 116, [12]); m(2, 117, 130, [13, 14]); m(2, 131, 134, [15]); m(2, 135, 146, [16]); m(2, 147, 151, [17])
m(2, 152, 166, [19, 20]); m(2, 167, 188, [25, 26, 27]); m(2, 189, 202, [28]); m(2, 203, 217, [32]); m(2, 218, 255, [33])
ROT = {1: 'I (a história)', 2: 'II (a contemplação)'}
por = {c: [] for c in C.CAPS}
for (liv, i), caps in MAPA.items():
    if (liv, i) not in S:  # parágrafo que o PDF não separou (o número cola na palavra anterior)
        print('  (falta o §', liv, i, ')')
        continue
    for c in caps:
        por[c].append((liv, i))
for c in por:
    por[c].sort()

# episódio sem entrada própria
C.pista(34, 'gregos-nissa', 'Gregório de Nissa, Vida de Moisés: o rosto glorificado (Êx 34,29-35) aparece só de passagem (II, 2.2xx–2.3xx, a «glória» de Moisés); sem episódio próprio.')
C.pista(18, 'gregos-nissa', 'Gregório de Nissa, Vida de Moisés: Jetro e a organização dos juízes (Êx 18) não são tratados; só a vitória de Amalec (17) e a subida ao Sinai (19).')
n_arq = 0
for cap in C.CAPS:
    ps = por[cap]
    if not ps:
        C.ausente(cap, 'gregos-nissa', 'Gregório de Nissa, Vida de Moisés (PG 44, 297–430): nenhum parágrafo trata deste capítulo.')
        continue
    corpo = '\n\n'.join(f'**[Vida de Moisés, livro {ROT[liv]}, § {liv}.{i}]**\n\n{S[(liv, i)]}' for liv, i in ps)
    ls = sorted({liv for liv, i in ps})
    faixas = '; '.join(f'livro {l}: §§ ' + ', '.join(str(i) for lv, i in ps if lv == l) for l in ls)
    campos = {
        'Autor': 'São Gregório de Nissa (c. 335–c. 395)',
        'Obra': 'De vita Moysis (Vida de Moisés; Περὶ τοῦ βίου Μωϋσέως ἢ περὶ τῆς κατ᾽ ἀρετὴν τελειότητος)',
        'Passagem': f'Êx {cap}; {faixas}',
        'Edição': 'PG 44, 297–430 (as colunas não vêm no PDF); texto da ed. Musurillo (GNO VII/1, 1964), parágrafos «1.1»–«2.321»',
        'Fonte': URL,
        'Cobre': 'os parágrafos do livro I (história) e do livro II (contemplação) que tratam deste capítulo; parágrafo → capítulo lido no começo de cada um (aproximado nas pontas)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('O PDF da «Ψηφιακή Πατρολογία» (Univ. do Egeu) segue a edição moderna (Musurillo, 1964), com direito autoral: citação curta na publicação; o texto da PG 44 (domínio público) é equivalente. '
            'Os parágrafos são paráfrase, não citação da LXX: o capítulo de cada um foi lido pelo episódio; parágrafos que cobrem vários episódios entram em todos os capítulos indicados. '
            'Numeração NV (o livro I conta as pragas em bloco: 1.25–1.29).')
    C.gravar(cap, 'nissa-vida-de-moises', 'São Gregório de Nissa, Vida de Moisés', campos, corpo, nota)
    n_arq += 1
    print(f'Êx {cap:2d}: {len(ps)} §§')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-nissa')
C.finalizar()
