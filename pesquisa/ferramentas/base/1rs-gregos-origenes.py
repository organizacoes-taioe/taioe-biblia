"""Orígenes sobre I Reis (3 Reinos): Fragmenta in librum primum Regnorum, n.os 19 e 20 (os fragmentos da catena que tratam de 1 Rs; grego; PG 12; no PDF segue a ed. de Klostermann).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-gregos-origenes.py

Mesmo PDF dos scripts de 1 e 2 Samuel («Fragmenta in librum primum Regnorum.pdf», pasta Origenes_PG 11-17 da «Ψηφιακή Πατρολογία»; khazarzar fora do ar em 12/2026, cópia do Wayback Machine de 2024;
cache origenes-frag-reg.pdf; o pdf_texto/baixar acham o arquivo em cache/1samuel). Os 22 fragmentos: 1–14 são de 1 Sm; 15–18, de 2 Sm; 19 é de 1 Rs 2,8-9.36-46 (Davi manda Salomão matar Semei e Joab);
20, de 1 Rs 19,5-7 (o anjo toca Elias; o alimento do profeta); 21–22, de 2 Rs. Não há homilia nem comentário contínuo de Orígenes sobre 3 Reinos (a coleção de Rufino/Jerônimo em Reis só tem a Hom. I in I Reg.).
Os n.os do PDF seguem a numeração moderna (Klostermann), cada fragmento começa com o número solto («19 Ζητεῖται…»).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
import urllib.parse as up

WB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
PASTA = 'Origenes_PG 11-17'
ARQ = 'Fragmenta in librum primum Regnorum.pdf'
UF = C.khazarzar_url(PASTA, ARQ)
WBU = WB + up.quote(PASTA) + '/' + up.quote(ARQ)
C.baixar(WBU, 'origenes-frag-reg.pdf', minimo=500)
LF = C.pdf_linhas('origenes-frag-reg.pdf')
tf = ' '.join(LF[1:])
pos, esp = [], 1
for m in re.finditer(r'(?:(?<=\s)|^)(\d{1,2})\s+(?=\S)', tf):
    if int(m.group(1)) == esp:
        pos.append((esp, m.start()))
        esp += 1
assert len(pos) >= 22, len(pos)
F = {n: tf[p:(pos[k + 1][1] if k + 1 < len(pos) else len(tf))].strip() for k, (n, p) in enumerate(pos)}
assert 'Σεμε' in F[19] and 'γελος' in F[20].replace(' ', '')
MAPF = {19: [2], 20: [19]}
ROTF = {19: 'por que Davi, tendo poupado Semei, manda Salomão matá-lo, e a Joab (1 Rs 2,8-9.36-46)', 20: 'o anjo toca Elias, o alimento do profeta e a «fortaleza do alimento» (1 Rs 19,5-8)'}
for cap in C.CAPS:
    ns = [n for n, cs in MAPF.items() if cap in cs]
    if not ns:
        C.ausente(cap, 'gregos-origenes', 'Orígenes, Fragmenta in Regna (3 Reinos): sem fragmento de catena sobre este capítulo (só 1 Rs 2 e 19).')
        continue
    corpo = '\n\n'.join(f'**[Fragmento {n}: {ROTF[n]}]**\n\n{F[n]}' for n in ns)
    C.gravar(cap, 'origenes-fragmenta-in-regnorum', 'Orígenes, Fragmenta in librum primum Regnorum (grego), os de 1 Rs',
             {'Autor': 'Orígenes (c. 185–c. 253)', 'Obra': 'Fragmenta in librum primum Regnorum (escólios e catena; a coleção, mal intitulada, traz também fragmentos de 2 Sm, 1 Rs e 2 Rs)', 'Passagem': f'1 Rs {cap}; fragmentos ' + ', '.join(map(str, ns)),
              'Edição': 'PG 12 (colunas a conferir) (os fragmentos do PDF seguem a numeração moderna, de Klostermann)', 'Fonte': UF + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + WBU + ')',
              'Cobre': 'os fragmentos que tratam deste capítulo (fragmento → capítulo lido do conteúdo, certo)', 'Oriental': 'sim', 'Língua': 'grc'},
             corpo, 'Fragmentos de catena: o que está entre { } é material que a edição atribui a outro autor ou a glosador; hifens e espaços no meio de palavras são da digitação do PDF.')
    print('frag', cap, ns)
C.pista(2, 'gregos-origenes', 'Orígenes, Fragmento 19 também é tratado por Teodoreto (perguntas 5 e 7: Semei; Salomão e o irmão) e Procópio; ver os arquivos deste capítulo.')
C.pista(17, 'gregos-origenes', 'Orígenes, Hom. in Lucam 4 e Comm. in Ioh. VI (Elias, a viúva de Sarepta, o fogo do céu; Elias e João): não varridos; procurar «Σαρεπτ»/«Sarepta» no Comm. in Ioh. VI (GCS 4) e em Hom. in Lc. 33 (GCS 49).')
C.pista(18, 'gregos-origenes', 'Orígenes, De oratione e Hom. in Num. citam a oração de Elias no Carmelo e a chuva (1 Rs 18,41-45); Contra Celsum VII? não varridos (pista).')
C.pista(19, 'gregos-origenes', 'Orígenes, Comm. in Ioh. VI, 10–14 (Elias e o Batista) e Hom. in Lc.: citam Elias em Horeb (1 Rs 19); não varridos.')
C.gravar_extras('gregos-origenes')
C.finalizar()
