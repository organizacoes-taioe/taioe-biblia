"""Concílios (Trento, Florença), Catecismo, Bento XVI (Spe salvi 48) e pistas de santos modernos para II Macabeus. Grupo `mod` (arquivos `trento-*.md`, `florenca-*.md`, `catecismo.md`, `bento-xvi-spe-salvi-48.md`, `_pistas-mod.md`).

    python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-pistas.py

- Trento (latim; Wikisource latina «Concilium Tridentinum», domínio público): sessão IV (o cânon, com «duo Machabaeorum primus et secundus») no cap. 1; sessão XXV, decreto sobre o Purgatório, no cap. 12;
  sessão XXV, «De invocatione, veneratione et reliquiis sanctorum» (intercessão dos santos; 2 Mc 15,12-16) no cap. 15.
- Florença: bula Laetentur caeli (1439), o trecho do purgatório e dos sufrágios (vatican.va, latim), no cap. 12.
- Catecismo (texto em pt-PT, já em cache `1reis/cic`): só o número e a citação bíblica própria (direitos: citação curta) em `catecismo.md` por capítulo: n. 297 (7,22-23.28), 992 (7,9.14), 958 e 1032 (12,46), 1031 (purgatório, Florença/Trento);
  números cujas notas citam 2 Mc: 332 (10,29-30; 11,8: anjos), 363 (6,30), 992 (nota 562: 7,29).
- Bento XVI, Spe salvi 48 (vatican.va, pt): 2 Mc 12,38-45 e a oração pelos mortos: citação curta (3 frases) no cap. 12.
- Pistas (não baixados): Belarmino, De purgatorio; Afonso de Ligório; Francisco de Sales; outros papas.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
import _2macabeus_mod_passagens as P

G = 'mod'
WS = 'https://la.wikisource.org/wiki/Concilium_Tridentinum'
LC = 'https://www.vatican.va/content/eugenius-iv/la/documents/bulla-laetentur-caeli-6-iulii-1439.html'
SS = 'https://www.vatican.va/content/benedict-xvi/pt/encyclicals/documents/hf_ben-xvi_enc_20071130_spe-salvi.html'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'


def limpo(h):
    t = html.unescape(re.sub(r'<[^>]+>', '\n', h))
    return re.sub(r'\n\s*\n+', '\n', t)


def trento():
    t = limpo(C.ler(C.baixar(WS, 'modernos/concilios/trento-wikisource.html', minimo=100000, timeout=120)))
    # sessão IV: decreto sobre os livros sagrados
    a = t.index('Sacrosancta oecumenica et generalis Tridentina Synodus in Spiritu Sancto')
    b = t.index('Omnes itaque intelligant quo ordine et via ipsa synodus')
    c4 = t[a:b].strip()
    C.gravar(1, 'trento-sessao-iv-canon', 'Concílio de Trento, sessão IV (8 de abril de 1546): decreto sobre os livros sagrados e o cânon',
             {'Autor': 'Concílio de Trento', 'Obra': 'Decretum de canonicis Scripturis (sessão IV)', 'Passagem': 'o cânon: «duo Machabaeorum, primus et secundus» e o anátema',
              'Edição': 'Wikisource latina, «Concilium Tridentinum» (texto sem a pontuação do original; conferir em COD ou Denzinger 1501-1504)', 'Fonte': WS,
              'Cobre': 'o decreto inteiro, do começo ao anátema (sem a ordem de procedimento do fim); vale para os dois livros dos Macabeus', 'Oriental': 'não', 'Língua': 'la'}, c4,
             nota='O cânon vale para I e II Macabeus. Texto da Wikisource latina (domínio público), sem a pontuação do original.')
    a = t.index('[Decretum de Purgatorio]')
    b = t.index('[De invocatione, veneratione et reliquiis sanctorum et de sacris imaginibus]')
    pur = t[a:b].strip()
    C.gravar(12, 'trento-sessao-xxv-purgatorio', 'Concílio de Trento, sessão XXV (3-4 de dezembro de 1563): decreto sobre o Purgatório',
             {'Autor': 'Concílio de Trento', 'Obra': 'Decretum de Purgatorio (sessão XXV)', 'Passagem': 'o decreto inteiro: os sufrágios dos fiéis aproveitam às almas detidas no purgatório (cf. 2 Mc 12,43-46; o decreto não cita o livro)',
              'Edição': 'Wikisource latina, «Concilium Tridentinum» (sem a pontuação do original; Denzinger 1820)', 'Fonte': WS, 'Cobre': 'o decreto inteiro', 'Oriental': 'não', 'Língua': 'la'}, pur,
             nota='O decreto não cita 2 Mc; mas a doutrina dos sufrágios é a de 12,43-46 (Catecismo 1032). Conferir em COD/Denzinger.')
    b2 = t.index('Mandat sancta Synodus omnibus episcopis et ceteris docendi munus')
    fim = t.find('SESSIO', b2)
    inv = t[b2: b2 + 6000 if fim < 0 else min(fim, b2 + 6000)].strip()
    C.gravar(15, 'trento-sessao-xxv-invocacao-dos-santos', 'Concílio de Trento, sessão XXV: a invocação dos santos (intercessão)',
             {'Autor': 'Concílio de Trento', 'Obra': 'De invocatione, veneratione et reliquiis sanctorum et de sacris imaginibus (sessão XXV)', 'Passagem': 'a intercessão dos santos (cf. 2 Mc 15,12-16: Onias e Jeremias oram pelo povo; o decreto não cita o livro)',
              'Edição': 'Wikisource latina, «Concilium Tridentinum» (Denzinger 1821-1825)', 'Fonte': WS, 'Cobre': 'só o início do decreto (até 6000 caracteres; o fim trata das imagens)', 'Oriental': 'não', 'Língua': 'la'}, inv,
             nota='O texto pega só o começo, sobre a intercessão e a invocação; o resto trata das imagens e relíquias. Conferir.')
    print('Trento: caps 1, 12, 15')


def florenca():
    t = limpo(C.ler(C.baixar(LC, 'modernos/concilios/laetentur-caeli.html', minimo=5000)))
    t = re.sub(r'\s+', ' ', t)
    i = t.rfind('Item si vere')
    if i < 0:
        i = t.find('penitentes in Dei caritate decesserint') - 20
    j = t.find('pro meritorum tamen diversitate alium alio perfectius', i)
    trecho = t[i:j + 55].strip()
    C.gravar(12, 'florenca-laetentur-caeli-purgatorio', 'Concílio de Florença, bula Laetentur caeli (6 de julho de 1439): o purgatório e os sufrágios',
             {'Autor': 'Concílio de Florença (papa Eugênio IV)', 'Obra': 'Bulla Laetentur caeli (decreto de união com os gregos)', 'Passagem': 'o trecho sobre os que morrem arrependidos, as penas purgatórias e os sufrágios dos vivos (cf. 2 Mc 12,43-46; o decreto não cita o livro)',
              'Edição': 'Santa Sé (vatican.va), texto latino', 'Fonte': LC, 'Cobre': 'só o parágrafo do purgatório e dos sufrágios, até o início da visão beatífica', 'Oriental': 'sim (decreto de união com os gregos)', 'Língua': 'la'}, trecho,
             nota='Texto do site da Santa Sé; o decreto não cita 2 Mc. Conferir em COD / Denzinger 1304.')
    print('Florença: cap 12')


def catecismo():
    por = {7: [], 12: [], 6: [], 10: [], 11: []}
    print('Catecismo: pelas notas e números lidos de p1s2c1 e p1s2cap3')
    por[7] += [('297', 'p1s2c1_198-421_po.html', '«…Peço-te, meu filho, que olhes para o céu e para a terra. Vê todas as coisas que neles se encontram, para saberes que Deus não as fez do que já existia, e que o mesmo sucede com o género humano» (2 Mac 7, 22-23.28).',
               'A criação do nada; a mãe dos sete filhos (2 Mc 7,22-23.28)'),
               ('992', 'p1s2cap3_683-1065_po.html', '«O Rei do universo ressuscitar-nos-á para uma vida eterna, a nós que morremos pelas suas leis» (2 Mac 7, 9). «É preferível morrermos às mãos dos homens e termos a esperança em Deus de que havemos de ser ressuscitados por Ele» (2 Mac 7, 14).',
                'A ressurreição revelada aos poucos; os mártires Macabeus (2 Mc 7,9.14; a nota 562 cita também 7,29)')]
    por[12] += [('958', 'p1s2cap3_683-1065_po.html', '«…"porque é um pensamento santo e salutar rezar pelos mortos, para que sejam livres de seus pecados" (2 Mac 12, 46)…» (citando a Lumen gentium 50).', 'A comunhão com os defuntos'),
                ('1032', 'p1s2cap3_683-1065_po.html', '«Por isso, [Judas Macabeu] pediu um sacrifício expiatório para que os mortos fossem livres das suas faltas» (2 Mac 12, 46).', 'O purgatório e a oração pelos defuntos'),
                ('1030-1031', 'p1s2cap3_683-1065_po.html', 'n. 1031: «A Igreja formulou a doutrina da fé relativamente ao Purgatório sobretudo nos concílios de Florença e de Trento» (sem citar 2 Mc; a nota que sustenta o n. 1032 é 2 Mc 12,46).', 'O purgatório (a doutrina; o n. 1032 cita 2 Mc)')]
    por[6] += [('363', 'p1s2c1_198-421_po.html', 'nota 229 do n. 363 (a alma como o que há de maior valor na pessoa): «Cf. Mt 10, 28; 2 Mac 6, 30» (só a nota; o texto do número não cita 2 Mc).', 'A alma humana: a nota 229 remete a 2 Mc 6,30 (Eleazar)')]
    por[10] += [('333', 'p1s2c1_198-421_po.html', 'nota 187 do n. 333 (os anjos na história da salvação, «como outrora Israel»): «Cf. 2 Mac 10, 29-30; 11, 8» (só a nota).', 'Os anjos socorrem o povo: a nota 187 remete a 2 Mc 10,29-30 e 11,8')]
    for cap, itens in por.items():
        if not itens:
            continue
        corpo = '\n\n'.join(f'**Catecismo da Igreja Católica, n. {n}** ({CIC}{pg}): {d}\n\nTrecho: {tx}' for n, pg, tx, d in itens)
        C.gravar(cap, 'catecismo', f'Catecismo da Igreja Católica: números que citam 2 Mc {cap}',
                 {'Autor': 'Catecismo da Igreja Católica (1992; texto em português de Portugal, vatican.va)', 'Obra': 'Catecismo da Igreja Católica', 'Passagem': 'n. ' + ', '.join(n for n, *_ in itens),
                  'Edição': 'Santa Sé (vatican.va), «cathechism_po» (pt-PT; não é o texto da CNBB)', 'Fonte': ', '.join(sorted({CIC + pg for _, pg, _, _ in itens})),
                  'Cobre': 'só o número e a citação bíblica que ele traz (citação curta: o Catecismo tem direitos autorais; o resto do número fica só no link)', 'Oriental': 'não', 'Língua': 'pt'}, corpo,
                 nota='Direitos: citação curta. Conferir o número no site; a numeração dos versículos do Catecismo segue a Neo-Vulgata (2 Mac 12,46 = nossa 12,45 em algumas edições).')
    for cap in (3, 14, 15):
        pass
    print('Catecismo:', {k: len(v) for k, v in por.items()})


def spe_salvi():
    t = limpo(C.ler(C.baixar(SS, 'modernos/papas/spe-salvi-pt.html', minimo=50000)))
    t = re.sub(r'\s+', ' ', t)
    i = t.find('48. Há ainda um motivo')
    c = t[i:i + 520].rsplit('.', 1)[0] + '.'
    C.gravar(12, 'bento-xvi-spe-salvi-48', 'Bento XVI, Spe salvi (2007), n. 48: a oração pelos defuntos e 2 Mc 12,38-45',
             {'Autor': 'Bento XVI (papa)', 'Obra': 'Carta encíclica Spe salvi, n. 48', 'Passagem': 'n. 48: a oração pelos defuntos no judaísmo antigo (2 Mc 12,38-45) e a prática cristã',
              'Edição': 'Santa Sé (vatican.va), português', 'Fonte': SS, 'Cobre': 'só o começo do n. 48 (citação curta; o resto do número, sobre o purgatório e a comunhão, fica no link)', 'Oriental': 'não', 'Língua': 'pt'}, c,
             nota='Direitos: citação curta (LEV).')
    print('Spe salvi 48 gravado')


if __name__ == '__main__':
    trento(); florenca(); catecismo(); spe_salvi()
    C.pista(7, G, 'Catecismo n. 297 e 992 (e a nota 562: 2 Mc 7,29): ver catecismo.md neste capítulo. Outros números do Catecismo sobre o martírio (2473-2474), a ressurreição e a criação: não varridos pela citação de 2 Mc.')
    C.pista(12, G, 'Belarmino, De purgatorio (Disputationes de controversiis, t. II, liber I, c. 3: o purgatório provado pelo AT; 2 Mc 12): NÃO baixado; edição de Ingolstadt 1599 digitalizada em https://digital.ub.uni-paderborn.de/download/pdf/3452179.pdf (PDF de imagens; conferir antes) e https://nbn-resolving.de/urn:nbn:de:hbz:466:1-53890.')
    C.pista(12, G, 'Afonso de Ligório e Francisco de Sales sobre os sufrágios e 2 Mc 12,43-46: NÃO varridos (Ligório, «Apparecchio alla morte» e «Selva»; Sales, «Controvérsias», parte sobre o Purgatório). Tratam-se de pistas.')
    C.pista(12, G, 'Papas: João Paulo II, audiência geral de 4/8/1999 e 6/10/1999 (purgatório; 2 Mc 12 citado?), Paulo VI, Indulgentiarum doctrina (1967, citando Florença) e Francisco: NÃO varridos. O Concílio Vaticano II, Lumen gentium 50, é o texto citado pelo Catecismo n. 958.')
    C.pista(7, G, 'Papas: João Paulo II, catequeses sobre o martírio, e Bento XVI (audiência de 2008 sobre os Padres: Gregório Nazianzeno e a festa dos Macabeus): NÃO varridos.')
    C.pista(1, G, 'Concílio de Florença, Decretum pro Iacobitis (Cantate Domino, 4/2/1442): lista os livros canônicos, com «dois dos Macabeus» (https://www.vatican.va/content/eugenius-iv/la/documents/bulla-cantate-domino-4-febr-1442.html): NÃO baixado; pista de cânon.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas recentes, Afonso de Ligório, Francisco de Sales e Belarmino: nenhuma varredura sistemática do texto de 2 Mc (ver as pistas dos caps. 1, 7 e 12).')
    C.gravar_extras(G)
    C.finalizar()
    caps = [c for c in C.CAPS if any(f.startswith(('trento', 'florenca', 'catecismo', 'bento')) for f in os.listdir(C.pasta_base(c)))]
    P.registrar('mod-pistas', 'Trento, Florença, Catecismo, Spe salvi 48 e pistas (Belarmino, Ligório, Sales, papas)', caps, 'Trento (latim, Wikisource), Florença (vatican.va), CIC por citação curta; santos modernos e papas: só pistas')
