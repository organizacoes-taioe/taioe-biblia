"""Orígenes sobre I Samuel: (a) Homilia I in I Regum (latim de Rufino, GCS 33, ed. Baehrens 1925; Ana, Elcana, Eli: 1 Sm 1–2);
(b) Fragmenta in librum primum Regnorum (grego, escólios/catena, 14 fragmentos de I Sm; PG 12; no PDF segue a ed. de Klostermann);
(c) De engastrimytho (a homilia grega sobre 1 Sm 28, PG 12; no PDF, ed. de Klostermann).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-gregos-origenes.py

(a) OCR de https://archive.org/details/origenes-werke.-bd.-8-1925 (cache gcs8_djvu.txt, 1,6 MB; fica). A homilia vai da linha «HOMILIA IN LIBRUM REGNORUMI» até a das «HOMILIAE IN CANTICUM»;
 §§ 1–9 = 1 Sm 1 (Elcana, Fenena, Ana, a oração, Samuel consagrado); §§ 10–19 = o cântico de Ana (1 Sm 2,1-10, versículo a versículo). O OCR traz o aparato crítico
 ao pé das páginas (linhas de siglas): vai junto. (b) e (c): PDFs da «Ψηφιακή Πατρολογία» (khazarzar; domínio fora do ar em 12/2026, baixados da cópia
 do Wayback Machine de 2024), pastas Origenes_PG 11-17: «Fragmenta in librum primum Regnorum.pdf», «De engastrimytho.pdf».
Fragmentos de (b): 1–2 → 1 Sm 4; 3 → 5; 4–5 → 15 (a «penitência» de Deus por ter ungido Saul); 6–7 → 16; 8 → 19; 9–11 → 21; 12 → 8 (aproximado); 13 → 25; 14 → 28;
os de n.º 15 em diante são de II Samuel e I Reis (não gravados).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
import urllib.parse as up

WB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
PASTA = 'Origenes_PG 11-17'


def khz(arq):
    return C.khazarzar_url(PASTA, arq)


def wb(arq):
    return WB + up.quote(PASTA) + '/' + up.quote(arq)


# ---------------- (a) Homilia I in I Regum (latim)
URL_A = 'https://archive.org/details/origenes-werke.-bd.-8-1925'
OCR = 'https://archive.org/download/origenes-werke.-bd.-8-1925/Origenes%20Werke.%20Bd.%208%2C%201925_djvu.txt'
L = C.ler(C.baixar(OCR, 'gcs8_djvu.txt', minimo=100000)).split('\n')
a = next(i for i, l in enumerate(L) if l.strip().startswith('HOMILIA IN LIBRUM'))
b = next(i for i in range(a, len(L)) if L[i].strip().startswith('HOMILIAEIN CANTICUM') or L[i].strip().startswith('HOMILIAE IN CANTICUM'))
m10 = next(i for i in range(a, b) if re.match(r'^10\. Videamus ergo, quid sibi vult ratio', L[i]))
print('homilia: linhas', a + 1, '–', b, '; § 10 na linha', m10 + 1)
corpo1 = '\n'.join(x for x in L[a:m10]).strip()
corpo2 = '\n'.join(x for x in L[m10:b]).strip()
base_a = {'Autor': 'Orígenes (c. 185–c. 253), na tradução latina de Rufino', 'Obra': 'Homilia I in librum I Regnorum (De Helchana et Fennana et Anna et Samuele, et de Heli et Ofni et Finees)',
          'Edição': 'GCS 33 (Origenes Werke 8), ed. W. A. Baehrens, Leipzig 1925, pp. 1–25; PG 12, ~995–1012 (conferir)', 'Fonte': URL_A + ' (OCR: ' + OCR + ')', 'Oriental': 'não', 'Língua': 'la'}
nota_a = ('OCR de edição crítica moderna (Baehrens, 1925): o aparato crítico e as remissões bíblicas aparecem em linhas soltas ao pé de cada página e as aspas «» saem como > <; '
          'o texto da homilia é o de Rufino (a homilia é de Orígenes, só a tradução latina é conservada). Corte: pelo § (§§ 1–9 em 1 Sm 1; §§ 10–19 em 1 Sm 2,1-10).')
C.gravar(1, 'origenes-homilia-in-i-regum', 'Orígenes (Rufino), Homilia I in librum I Regnorum, §§ 1–9',
         {**base_a, 'Passagem': '1 Sm 1 (Elcana e suas duas mulheres, Ana estéril, a oração, Samuel consagrado; § 7 fala também dos filhos de Eli, 1,3)', 'Cobre': '§§ 1–9 da homilia: 1 Sm 1 inteiro (corte por parágrafo numerado)'},
         corpo1, nota_a)
C.gravar(2, 'origenes-homilia-in-i-regum', 'Orígenes (Rufino), Homilia I in librum I Regnorum, §§ 10–19',
         {**base_a, 'Passagem': '1 Sm 2,1-10 (o cântico de Ana, versículo a versículo)', 'Cobre': '§§ 10–19 da homilia: o cântico de Ana (1 Sm 2,1-10); a homilia não chega a 1 Sm 2,11 ss. (Eli e os filhos)'},
         corpo2, nota_a)
C.pista(2, 'origenes', 'Orígenes, Homilia I in I Reg. termina no cântico de Ana (1 Sm 2,10): não há homilia sobre 1 Sm 2,11–36 (Eli e os filhos), e a coleção de Rufino/Jerônimo em I Sm tem só esta homilia.')

# ---------------- (b) Fragmenta in librum primum Regnorum (grego)
UF = khz('Fragmenta in librum primum Regnorum.pdf')
C.baixar(wb('Fragmenta in librum primum Regnorum.pdf'), 'origenes-frag-reg.pdf', minimo=500)
LF = C.pdf_linhas('origenes-frag-reg.pdf')
tf = ' '.join(LF[1:])
pos, esp = [], 1
for m in re.finditer(r'(?:(?<=\s)|^)(\d{1,2})\s+(?=\S)', tf):
    if int(m.group(1)) == esp:
        pos.append((esp, m.start()))
        esp += 1
assert len(pos) >= 14, len(pos)
F = {n: tf[p:(pos[k + 1][1] if k + 1 < len(pos) else len(tf))].strip() for k, (n, p) in enumerate(pos)}
MAPF = {1: [4], 2: [4], 3: [5], 4: [15], 5: [15], 6: [16], 7: [16], 8: [19], 9: [21], 10: [21], 11: [21], 12: [8], 13: [25], 14: [28]}
ROTF = {1: 'a ruína dos filhos de Eli e a captura da arca', 2: 'Eli e a arca', 3: 'Dagon caído diante da arca', 4: 'a «penitência» de Deus por ter ungido Saul (1 Sm 15,11)',
        5: 'oração do justo e conversão do pecador (1 Sm 15)', 6: 'Davi ruivo e de belos olhos (1 Sm 16,12)', 7: 'o elogio de Davi pelo servo (1 Sm 16,18)',
        8: 'Saul profetiza e se despe (1 Sm 19,24)', 9: 'os pães profanos e os pães da proposição (1 Sm 21,5)', 10: '«hoje será santificado por causa dos vasos» (1 Sm 21,5-6)',
        11: 'Neesar e Doeg (1 Sm 21,7)', 12: 'Saul figura do espírito mau; o povo pede rei (1 Sm 8 e 10?)', 13: '«quem urina contra o muro» (1 Sm 25,22)', 14: 'a pitonisa não fez subir Samuel (1 Sm 28)'}
for cap in C.CAPS:
    ns = [n for n, cs in MAPF.items() if cap in cs]
    if not ns:
        continue
    corpo = '\n\n'.join(f'**[Fragmento {n}: {ROTF[n]}]**\n\n{F[n]}' for n in ns)
    C.gravar(cap, 'origenes-fragmenta-in-i-regnorum', 'Orígenes, Fragmenta in librum primum Regnorum (grego)',
             {'Autor': 'Orígenes (c. 185–c. 253)', 'Obra': 'Fragmenta in librum primum Regnorum (escólios e catena)', 'Passagem': f'1 Sm {cap}; fragmentos ' + ', '.join(map(str, ns)),
              'Edição': 'PG 12 (colunas a conferir) (os fragmentos do PDF seguem a numeração moderna, de Klostermann)', 'Fonte': UF + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + wb('Fragmenta in librum primum Regnorum.pdf') + ')',
              'Cobre': 'os fragmentos que tratam deste capítulo (fragmento → capítulo lido do conteúdo, aproximado)', 'Oriental': 'sim', 'Língua': 'grc'},
             corpo, 'Fragmentos de catena: o que está entre { } é material que a edição atribui a outro autor ou a glosador; hifens e espaços no meio de palavras são da digitação do PDF.')
    print('frag', cap, ns)

# ---------------- (c) De engastrimytho (grego, 1 Sm 28)
UE = khz('De engastrimytho.pdf')
p = C.baixar(wb('De engastrimytho.pdf'), 'origenes-engastr.pdf', minimo=500)
LE = C.pdf_linhas('origenes-engastr.pdf')
corpo = '\n'.join(LE[1:])
C.gravar(28, 'origenes-de-engastrimytho', 'Orígenes, Homilia sobre a ventríloqua (De engastrimytho), grego',
         {'Autor': 'Orígenes (c. 185–c. 253)', 'Obra': 'De engastrimytho (Εἰς τὴν τῶν Βασιλειῶν αʹ: homilia sobre a pitonisa de Endor)', 'Passagem': '1 Sm 28 (a pitonisa de Endor e Samuel); o começo recapitula as leituras de 1 Sm 25–27',
          'Edição': 'PG 12 (colunas a conferir, ~1011 ss.); texto do PDF: ed. moderna de Klostermann (GCS 6)', 'Fonte': UE + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + wb('De engastrimytho.pdf') + ')',
          'Cobre': 'a homilia inteira', 'Oriental': 'sim', 'Língua': 'grc'},
         corpo, 'Eustátio de Antioquia escreveu o De engastrimytho contra Origenem contra esta homilia (ver eustatio-de-engastrimytho.md e gregorio-de-nissa-de-pythonissa.md).')
for cap, t in ((25, 'Nabal'), (26, 'Davi poupa Saul na noite no acampamento'), (27, 'Davi junto a Aquis')):
    C.pista(cap, 'origenes', f'Orígenes, De engastrimytho (homilia): o proêmio recapitula as leituras do dia, entre elas 1 Sm {cap} ({t}); texto inteiro em 028/base/origenes-de-engastrimytho.md.')
C.gravar_extras('origenes')
C.finalizar()
print('ok')
