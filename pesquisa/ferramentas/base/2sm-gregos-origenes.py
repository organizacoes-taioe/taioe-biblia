"""Orígenes sobre II Samuel: Fragmenta in librum primum Regnorum, n.os 15–18 (os fragmentos da catena que tratam de 2 Sm; grego; PG 12; no PDF segue a ed. de Klostermann).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-gregos-origenes.py

Mesmo PDF do script de I Samuel («Fragmenta in librum primum Regnorum.pdf», pasta Origenes_PG 11-17 da «Ψηφιακή Πατρολογία»; khazarzar fora do ar em 12/2026, cópia do Wayback Machine de 2024;
cache origenes-frag-reg.pdf). Os 22 fragmentos: 1–14 são de 1 Sm; 15–18 são de 2 Sm (15: Jebus, os cegos e coxos, 2 Sm 5,6-8; 16: Natã filho de Davi, 2 Sm 5,14, e as genealogias de Lucas e Mateus;
17: Deus «permite» a revolta de Absalão e a maldição de Semei, 2 Sm 16,10-12; 18: os gabaonitas e os sete filhos de Saul, 2 Sm 21); 19 é de 1 Rs 2 (Semei e Joab; entra como pista nos caps. 16 e 19), 20 de 1 Rs 19, 21–22 de 2 Rs.
Não há homilia de Orígenes sobre 2 Samuel conservada (a coleção de Rufino/Jerônimo em Reis só tem a Hom. I in I Reg.).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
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
assert len(pos) >= 19, len(pos)
F = {n: tf[p:(pos[k + 1][1] if k + 1 < len(pos) else len(tf))].strip() for k, (n, p) in enumerate(pos)}
MAPF = {15: [5], 16: [5], 17: [16], 18: [21]}
ROTF = {15: 'os cegos e coxos de Jebus; «todo o que ferir o jebuseu» (2 Sm 5,6-8)', 16: 'Natã, filho de Davi, e as duas genealogias (2 Sm 5,14)',
        17: 'Deus «permite» a revolta de Absalão e a maldição de Semei (2 Sm 16,10-12)', 18: 'os gabaonitas, os sete filhos de Saul (2 Sm 21)'}
for cap in C.CAPS:
    ns = [n for n, cs in MAPF.items() if cap in cs]
    if not ns:
        continue
    corpo = '\n\n'.join(f'**[Fragmento {n}: {ROTF[n]}]**\n\n{F[n]}' for n in ns)
    C.gravar(cap, 'origenes-fragmenta-in-regnorum', 'Orígenes, Fragmenta in librum primum Regnorum (grego), os de 2 Sm',
             {'Autor': 'Orígenes (c. 185–c. 253)', 'Obra': 'Fragmenta in librum primum Regnorum (escólios e catena; a coleção, mal intitulada, traz também fragmentos de 2 Sm)', 'Passagem': f'2 Sm {cap}; fragmentos ' + ', '.join(map(str, ns)),
              'Edição': 'PG 12 (colunas a conferir) (os fragmentos do PDF seguem a numeração moderna, de Klostermann)', 'Fonte': UF + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + WBU + ')',
              'Cobre': 'os fragmentos que tratam deste capítulo (fragmento → capítulo lido do conteúdo)', 'Oriental': 'sim', 'Língua': 'grc'},
             corpo, 'Fragmentos de catena: o que está entre { } é material que a edição atribui a outro autor ou a glosador; hifens e espaços no meio de palavras são da digitação do PDF.')
    print('frag', cap, ns)
for cap in (16, 19):
    C.pista(cap, 'origenes', 'Orígenes, Fragmento 19 (Fragmenta in Regna; é de 1 Rs 2,8-9.36-46): por que Davi, tendo poupado Semei (2 Sm 16,5-13; 19,17-24), manda Salomão matá-lo; texto no PDF «Fragmenta in librum primum Regnorum», n.º 19 (cache origenes-frag-reg.pdf.txt).')
C.pista(12, 'origenes', 'Orígenes, Hom. in Ps. 36 (Rufino) e Hom. in Num. citam Davi e Betsabeia: pista a seguir nas buscas do Sl 50/51 e Sl 36 (não em Reis).')
C.gravar_extras('origenes')
C.finalizar()
print('ok')
