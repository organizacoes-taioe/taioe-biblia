"""Orígenes sobre II Reis (4 Reinos): Fragmenta in librum primum Regnorum, n.os 21 e 22 (os fragmentos da catena que tratam de 2 Rs; grego; PG 12; no PDF segue a ed. de Klostermann).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2rs-gregos-origenes.py

Mesmo PDF dos scripts de 1 e 2 Samuel e 1 Reis («Fragmenta in librum primum Regnorum.pdf», pasta Origenes_PG 11-17 da «Ψηφιακή Πατρολογία»; khazarzar fora do ar em 12/2026, cópia do Wayback Machine de 2024;
cache origenes-frag-reg.pdf; o garantir acha o arquivo em cache/1samuel). Os 22 fragmentos: 1–14 são de 1 Sm; 15–18, de 2 Sm; 19–20, de 1 Rs; 21 é de 2 Rs 2,16 («cinquenta homens, filhos de poder»:
Cristo faz homens filhos; as potências sob Cristo só fazem crianças); 22 abre em 2 Rs 20,18 («serão eunucos no palácio do rei da Babilônia»: os três jovens e Daniel, da linhagem de Ezequias) e passa ao
cântico de Ana (1 Sm 2,3 ss.; o fragmento mistura os dois). Não há homilia nem comentário contínuo de Orígenes sobre 4 Reinos.
Os n.os do PDF seguem a numeração moderna (Klostermann), cada fragmento começa com o número solto («21 Χριστοῦ…»).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_gregos as G, _2reis_comum as C
import urllib.parse as up

WB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
PASTA = 'Origenes_PG 11-17'
ARQ = 'Fragmenta in librum primum Regnorum.pdf'
UF = C.khazarzar_url(PASTA, ARQ)
WBU = WB + up.quote(PASTA) + '/' + up.quote(ARQ)
G.garantir(WBU, 'origenes-frag-reg.pdf', minimo=500)
LF = C.pdf_linhas('origenes-frag-reg.pdf')
tf = ' '.join(LF[1:])
pos, esp = [], 1
for m in re.finditer(r'(?:(?<=\s)|^)(\d{1,2})\s+(?=\S)', tf):
    if int(m.group(1)) == esp:
        pos.append((esp, m.start()))
        esp += 1
assert len(pos) >= 22, len(pos)
F = {n: tf[p:(pos[k + 1][1] if k + 1 < len(pos) else len(tf))].strip() for k, (n, p) in enumerate(pos)}
assert 'υἱοὺς' in F[21] and 'Σπάδοντες' in F[22]
MAPF = {21: [2], 22: [20]}
ROTF = {21: 'os «homens, filhos de poder» (2 Rs 2,16): Cristo faz de potências homens, filhos', 22: 'os eunucos do rei da Babilônia: os três jovens e Daniel (2 Rs 20,18); depois, o cântico de Ana (1 Sm 2)'}
for cap in C.CAPS:
    ns = [n for n, cs in MAPF.items() if cap in cs]
    if not ns:
        C.ausente(cap, 'gregos-origenes', 'Orígenes, Fragmenta in Regna (4 Reinos): sem fragmento de catena sobre este capítulo (só 2 Rs 2 e 20).')
        continue
    corpo = '\n\n'.join(f'**[Fragmento {n}: {ROTF[n]}]**\n\n{F[n]}' for n in ns)
    C.gravar(cap, 'origenes-fragmenta-in-regnorum', 'Orígenes, Fragmenta in librum primum Regnorum (grego), os de 2 Rs',
             {'Autor': 'Orígenes (c. 185–c. 253)', 'Obra': 'Fragmenta in librum primum Regnorum (escólios e catena; a coleção, mal intitulada, traz também fragmentos de 2 Sm, 1 Rs e 2 Rs)', 'Passagem': f'2 Rs {cap}; fragmentos ' + ', '.join(map(str, ns)),
              'Edição': 'PG 12 (colunas a conferir) (os fragmentos do PDF seguem a numeração moderna, de Klostermann)', 'Fonte': UF + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + WBU + ')',
              'Cobre': 'os fragmentos que tratam deste capítulo (fragmento → capítulo lido do conteúdo; o 22 é misto: 2 Rs 20,18 e o cântico de Ana)', 'Oriental': 'sim', 'Língua': 'grc'},
             corpo, 'Fragmentos de catena: o que está entre { } é material que a edição atribui a outro autor ou a glosador; hifens e espaços no meio de palavras são da digitação do PDF.')
    print('frag', cap, ns)
C.pista(1, 'gregos-origenes', 'Orígenes, Hom. in Lucam e De oratione citam o fogo de Elias sobre os capitães (2 Rs 1,10-12; cf. Lc 9,54): não varridos.')
C.pista(2, 'gregos-origenes', 'Orígenes, Comm. in Ioh. VI, 10–14 (Elias e o Batista; a subida de Elias e o manto), Hom. in Lc. 4 e Contra Celsum: citam a ascensão de Elias e a porção dobrada do espírito; não varridos.')
C.pista(5, 'gregos-origenes', 'Orígenes, Hom. in Lucam 33 (GCS 49), Hom. in Iesu Nave e Comm. in Ioh. VI: Naamã e o Jordão (2 Rs 5; Lc 4,27); não varridos.')
C.pista(4, 'gregos-origenes', 'Orígenes, Hom. in Lucam e Comm. in Mt. sobre a viúva e o azeite (2 Rs 4,1-7) e o filho da sunamita: não varridos.')
C.pista(18, 'gregos-origenes', 'Orígenes, Hom. in Ier. e Contra Celsum sobre o cerco de Senaquerib e a doença de Ezequias (2 Rs 18–20): não varridos.')
C.gravar_extras('gregos-origenes')
C.finalizar()
