"""São João Crisóstomo (e atribuídos) sobre Davi e Natã (2 Sm 11–12): homilias de PG 49, 55, 62 e 64, por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-gregos-crisostomo.py

PDFs da pasta John Chrysostom_PG 47-64 da «Ψηφιακή Πατρολογία» (khazarzar fora do ar em 12/2026; cópia do Wayback Machine de 2024; cache cris-*.pdf, apagados no fim: o .pdf.txt fica).
Achados por varredura das homilias de Crisóstomo sobre penitência, jejum, Salmos, Teodoro etc. (cris-*.pdf.txt; palavras-chave: Natã, Urias, Betsabeia, Semei, Absalão, Mical, Oza, arca, Aquitofel, Amnon, Tamar):
- De poenitentia (PG 49, 277–350; 9 homilias), Hom. 2 (a penitência de Davi: Natã, 2 Sm 12) e o trecho da Hom. 7 (PG 49, 329: Davi tarda a ser corrigido);
- De jejunio, de Davide (PG 62, 759 ss.; atribuído): Davi, Natã, a parábola (2 Sm 12);
- De paenitentia et in lectionem de Davide et de uxore Uriae (PG 64, 11 ss.; espúrio): 2 Sm 11–12;
- In Psalmum 50 (PG 55, 565 ss.) e as duas homilias sobre o Sl 50 [espúrias]: o salmo de Davi depois de Natã (cap. 12; também 11).
O resto da varredura (Ad Theodorum lapsum, De mansuetudine, Quod nemo laeditur, De libello repudii, De paenitentia sermo 1–2 e as outras versões) não traz nada de 2 Sm: ver as ausências.
Sem homilia de Crisóstomo sobre Semei, Absalão, Mical, a arca de Oza, o recenseamento: ficam como ausência/pista.
"""
import os, re, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C

PASTA = 'John Chrysostom_PG 47-64'
WBB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/'
NOTA = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG (domínio público); as marcas «49.287» são as colunas da PG; hifens e espaços no meio de palavras são da digitação. '
        'Homilia pregada em Antioquia/Constantinopla, não é comentário versículo a versículo.')


def pdf(nome, arq):
    if not os.path.exists(C.caminho(nome) + '.txt'):  # o PDF é apagado no fim; o texto extraído fica
        C.baixar(WBB + up.quote(arq), nome, minimo=500)
    return C.pdf_linhas(nome), C.khazarzar_url(PASTA, arq), WBB + up.quote(arq)


def colunas(linhas, vol):
    cs = [int(m.group(1)) for l in linhas for m in re.finditer(r'\b%d\.(\d{2,3})\b' % vol, l)]
    return (min(cs), max(cs)) if cs else None


def ed(linhas, vol, sigla='PG'):
    c = colunas(linhas, vol)
    if not c:
        return f'{sigla} {vol}'
    return f'{sigla} {vol}, {c[0]}' + (f'–{c[1]}' if c[1] != c[0] else '') + ' (colunas lidas das marcas do PDF; a conferir)'


itens = {11: [], 12: []}  # cap -> [(título, corpo, campos)]
for _cap in list(itens):
    pass
# 1. De poenitentia (PG 49)
LP, UP, WP = pdf('cris-paen.pdf', 'De paenitentia.pdf')
assert LP[3].startswith('Ὁμιλία αʹ') and LP[279].startswith('Ὁμιλία βʹ') and LP[507].startswith('Ὁμιλία γʹ'), 'homilias de paen.'
h2 = LP[279:507]
h7 = LP[1830:1885]
itens[12].append(('De poenitentia, Hom. 2 inteira (Davi e Natã: a penitência de Davi, 2 Sm 12)', '\n'.join(h2), dict(
    Obra='De paenitentia homiliae 1–9, Hom. 2 (Περὶ μετανοίας)', Passagem='2 Sm 12 (a parábola de Natã; «pequei»; o castigo; o valor da penitência); Hom. 2 inteira', Edição=ed(h2, 49), Fonte=UP + ' (cópia do Wayback: ' + WP + ')',
    Cobre='a Hom. 2 inteira (o trecho de Davi e Natã vai de um terço ao meio da homilia, ~ linhas 327–375 do texto extraído)')))
itens[12].append(('De poenitentia, Hom. 7 (excerto: Davi, Natã e a demora da correção)', '\n'.join(h7), dict(
    Obra='De paenitentia homiliae 1–9, Hom. 7 (excerto)', Passagem='2 Sm 12,1-13 (o castigo e a cura tardios de Davi); Hom. 7, excerto de ~55 linhas', Edição=ed(h7, 49), Fonte=UP + ' (cópia do Wayback: ' + WP + ')',
    Cobre='só o excerto da Hom. 7 em que Crisóstomo recorda Davi e Natã (linhas 1830–1885 do texto extraído do PDF; aproximado)')))
# 2. De jejunio, de Davide (PG 62)
LJ, UJ, WJ = pdf('cris-jej-davide.pdf', 'De jejunio de Davide.pdf')
itens[12].append(('De jejunio, de Davide (Natã e a parábola; atribuído)', '\n'.join(LJ), dict(
    Obra='De jejunio, de Davide (Περὶ νηστείας, καὶ εἰς τὸν Δαυῒδ…; atribuído a Crisóstomo)', Passagem='2 Sm 12 (Natã, a parábola, «pequei contra o Senhor», o jejum de Davi); a homilia inteira trata também de outros assuntos', Edição=ed(LJ, 62), Fonte=UJ + ' (cópia do Wayback: ' + WJ + ')',
    Cobre='a homilia inteira (Natã e Davi nas linhas 79–110 do texto extraído)')))
# 3. De paenitentia et in lectionem de Davide et de uxore Uriae (PG 64; espúrio)
LU, UU, WU = pdf('cris-paen-davide-uria.pdf', 'De paenitentia et in lectionem de Davide et de uxore Uriae.pdf')
for cap in (11, 12):
    itens[cap].append(('De paenitentia et in lectionem de Davide et de uxore Uriae (espúrio)', '\n'.join(LU), dict(
        Obra='De paenitentia et in lectionem de Davide et de uxore Uriae (Περὶ μετανοίας, καὶ εἰς τὸ ἀνάγνωσμα τοῦ Δαυῒδ περὶ τῆς τοῦ Οὐρίου; espúrio)', Passagem='2 Sm 11–12 (a leitura de Davi e a mulher de Urias; a penitência); homilia inteira', Edição=ed(LU, 64), Fonte=UU + ' (cópia do Wayback: ' + WU + ')',
        Cobre='a homilia inteira (breve)')))
# 4. In Psalmum 50
for nome, arq, rot, nota in (('cris-ps50.pdf', 'In Psalmum 50.pdf', 'In Psalmum 50 (a exposição curta)', ''),
                             ('cris-ps50-1.pdf', 'In Psalmum 50 homilia 1.pdf', 'In Psalmum 50, homilia 1 [espúria]', ''), ('cris-ps50-2.pdf', 'In Psalmum 50 homilia 2.pdf', 'In Psalmum 50, homilia 2 [espúria]', '')):
    LS, US, WS = pdf(nome, arq)
    for cap in (11, 12):
        itens[cap].append((rot, '\n'.join(LS), dict(
            Obra=rot, Passagem=f'Sl 50 (Vulgata; Sl 51 hebr.) e 2 Sm 11–12 (título do salmo: «quando Natã veio a ele, depois de ele ter ido a Betsabeia»); texto inteiro', Edição=ed(LS, 55), Fonte=US + ' (cópia do Wayback: ' + WS + ')',
            Cobre='a homilia/exposição inteira (cobre o salmo; vale para 2 Sm 11–12 pelas referências a Urias, Natã e Betsabeia)')))

SLUG = {'De poenitentia, Hom. 2': 'crisostomo-de-paenitentia-hom2', 'De poenitentia, Hom. 7': 'crisostomo-de-paenitentia-hom7-excerto', 'De jejunio': 'crisostomo-de-jejunio-de-davide',
        'De paenitentia et': 'crisostomo-de-paenitentia-davide-e-uria', 'In Psalmum 50 (': 'crisostomo-in-ps50', 'In Psalmum 50, homilia 1': 'crisostomo-in-ps50-hom1', 'In Psalmum 50, homilia 2': 'crisostomo-in-ps50-hom2'}
for cap in sorted(itens):
    for t, c, d in itens[cap]:
        slug = next(v for k, v in SLUG.items() if t.startswith(k))
        espurio = 'espúri' in t or 'atribuído' in t
        campos = {'Autor': 'São João Crisóstomo (c. 349–407)' + (' (atribuído/espúrio)' if espurio else ''), 'Obra': d['Obra'], 'Passagem': d['Passagem'].replace('2 Sm 12', f'2 Sm {cap}', 1) if False else d['Passagem'],
                  'Edição': d['Edição'], 'Fonte': d['Fonte'], 'Cobre': d['Cobre'], 'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, slug, 'São João Crisóstomo, ' + t, campos, c, NOTA + (' Obra atribuída a Crisóstomo ou espúria: citar com essa ressalva.' if espurio else ''))
        print(f'2 Sm {cap}: {slug} {len(c)//1024} KB')
G = 'gregos-crisostomo'
for cap in (6, 7, 13, 14, 15, 16, 17, 18, 19, 23, 24):
    C.ausente(cap, G, 'Crisóstomo: nenhuma homilia conservada trata deste capítulo (varridos, por palavras-chave, De paenitentia, De jejunio, Ad Theodorum lapsum, De mansuetudine, Quod nemo laeditur, De libello repudii, In Ps. 50; Semei, Absalão, Mical, Oza, a arca e o recenseamento não aparecem).')
C.pista(24, G, 'Crisóstomo, In Psalmum 50 e De paenitentia: Davi e o recenseamento (2 Sm 24) citado de passagem; a conferir na pesquisa do capítulo (busca em outras obras: Hom. in Matth., In Ioh., Ad Theodorum lapsum).')
C.pista(16, G, 'Crisóstomo, De mansuetudine (PG 51, 1–?), De patientia e Hom. in Rom. 12 (Si esurierit inimicus): Davi e Semei como modelo de mansidão: não achei menção a Semei nas obras varridas; a conferir In epist. ad Rom. hom. 22.')
C.gravar_extras(G)
C.finalizar()
for nome in ('cris-paen.pdf', 'cris-jej-davide.pdf', 'cris-paen-davide-uria.pdf', 'cris-ps50.pdf', 'cris-ps50-1.pdf', 'cris-ps50-2.pdf'):
    C.apagar(nome)
