"""Digital Syriac Corpus: onde os autores siríacos citam ou comentam I Reis (1–22), pela Peshitta (ETCBC, Kings_1). Passo de BUSCA e de gravação (a mesma máquina do 2sm-ori-siriaco.py).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-ori-siriaco.py            # busca
    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-ori-siriaco.py gravar     # busca + grava base/

Fontes (fora do git, em pesquisa/cache/): o clone do Digital Syriac Corpus (https://github.com/srophe/syriac-corpus; TEI CC BY 4.0, texto de base de domínio público; ~630 textos) é o de cache/2samuel/orientais/sc
(reaproveitado); a Peshitta de I Reis do ETCBC (https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Kings_1.txt) vai para cache/1reis/orientais/Kings_1.txt, e o TSV de achados para o mesmo lugar.
Método (o do 2sm-ori-siriaco.py): 4-gramas de palavras (sem vogais, sem o ܘ inicial) de cada versículo da Peshitta de I Reis que sejam raros (até 2 vezes na Peshitta de I Reis e em menos de 40 textos do corpus), e
3-gramas raros (de pelo menos 9 letras, em até 3 textos). Varre os textos dos autores da lista AUTORES. «gravar»: para cada capítulo, cada texto com achados vira um arquivo (autor/obra) com o bloco do achado e o
contexto (±1 bloco). Resultado de máquina: pode ter falso positivo (paralelos em 2 Cr: 1 Rs 5–9 = 2 Cr 2–7; 1 Rs 22 = 2 Cr 18; 1 Rs 14–15 = 2 Cr 12–16; trechos de 2 Rs; Salmos) e perde as alusões sem citação.
Só entram blocos com nome de I Reis (Elias, Acab, Jezabel, Nabot, Sarepta, Carmelo, Horeb, Baal, Miqueias, Salomão, Abisag, Hirão, Jeroboão, Roboão, Adonias) ou com 3 ou mais versículos reconhecidos.
Autores fora da comunhão com Roma (Narsai, Filoxeno, Dionísio bar Salibi, Isho`dad, bar Koni, Timóteo II, Isaac de Nínive…): só pista («Uso: só pista»).
"""
import collections, os, re, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as J
import ori_siriaco_comum as C

BASE = os.path.join(J.CACHE, 'orientais')
SC = os.path.join(J.CACHES_OUTROS[0], 'orientais', 'sc', 'data', 'tei')
C.SC = SC
if not os.path.isdir(SC):
    os.makedirs(BASE, exist_ok=True)
    subprocess.run(['git', 'clone', '--depth', '1', '-q', 'https://github.com/srophe/syriac-corpus.git', os.path.join(BASE, 'sc')], check=True)
os.makedirs(BASE, exist_ok=True)
PESH = os.path.join(BASE, 'Kings_1.txt')
if not os.path.exists(PESH):
    urllib.request.urlretrieve('https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Kings_1.txt', PESH)

AUTORES = ['Ephrem', 'Aphrahat', 'Jacob of Serugh', 'Narsai', 'Isaac of Nineveh', 'Philoxenos', 'Dionysius bar', 'Isaac of Antioch', 'Balai', 'Rabbula',
           'John the Solitary', 'Joseph Hazzaya', 'Ishoʿyahb', 'Moshe bar Kepha', 'Gregorius bar Hebraeus', 'Timothy II', 'Simeon of Beth Arsham', 'Abraham of Nathpar',
           'Jacob of Nisibis', 'Thomas of Edessa', 'Anton of Tagrit', 'Titus of Bostra', 'Papa bar Aggai', 'Barlaha', 'Judah Kyriakos', 'Jacob of Edessa', 'Cyrillona',
           'Ishodad', 'Isho', 'Theodore bar Koni', 'Daniel of Salah']
FORA = r'Narsai|Philoxenos|Dionysius bar|Salibi|Isho|Koni|Timothy II|Isaac of Nineveh|Jacob of Edessa|Moshe bar Kepha|Gregorius bar Hebraeus|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Anton of Tagrit'
LIVRO_GRADUUM = range(188, 219)


def peshitta_1rs():
    txt = open(PESH, encoding='utf-8').read()
    vers, cap, atual = {}, 0, None
    for linha in txt.splitlines():
        m = re.match(r'Chapter (\d+)', linha)
        if m:
            cap = int(m.group(1)); atual = None; continue
        m = re.match(r'(\d+) (.*)', linha)
        if m:
            atual = (cap, int(m.group(1))); vers[atual] = m.group(2)
        elif atual and linha.strip():
            vers[atual] += ' ' + linha.strip()
    return vers


def main():
    pj = peshitta_1rs()
    textos = []
    for f in sorted(os.listdir(SC)):
        if not f.endswith('.xml'):
            continue
        n = int(f[:-4])
        meta, blocos = C.ler_tei(n)
        if not (any(a in meta['autor'] for a in AUTORES) or n in LIVRO_GRADUUM):
            continue
        if n in LIVRO_GRADUUM:
            meta['autor'] = 'Liber Graduum'
        toks = [(w, ib) for ib, (pg, tipo, tx, sec) in enumerate(blocos) for w in C.palavras(tx)]
        textos.append((meta, blocos, toks))
    df3 = collections.Counter()
    for meta, blocos, toks in textos:
        ws = [w for w, _ in toks]
        df3.update(set(tuple(ws[i:i + 3]) for i in range(len(ws) - 2)))
    pf = collections.Counter()
    for tx in pj.values():
        ws = C.palavras(tx)
        pf.update(set(tuple(ws[i:i + k]) for k in (3, 4) for i in range(len(ws) - k + 1)))
    idx = collections.defaultdict(set)
    for (c, v), tx in pj.items():
        ws = C.palavras(tx)
        for i in range(len(ws) - 3):
            g = tuple(ws[i:i + 4])
            if pf[g] <= 2 and df3[g[:3]] <= 40:
                idx[g].add((c, v))
        for i in range(len(ws) - 2):
            g = tuple(ws[i:i + 3])
            if df3[g] <= 3 and pf[g] <= 2 and sum(len(w) for w in g) >= 9:
                idx[g].add((c, v))
    saida = os.path.join(BASE, 'siriaco-achados-1reis.tsv')
    achados = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(set)))  # cap -> texto n -> bloco -> {v}
    with open(saida, 'w', encoding='utf-8', newline='\n') as f:
        for meta, blocos, toks in textos:
            ws = [w for w, _ in toks]
            vistos = set()
            for k in (4, 3):
                for i in range(len(ws) - k + 1):
                    g = tuple(ws[i:i + k])
                    if g not in idx:
                        continue
                    ib = toks[i][1]
                    for ref in idx[g]:
                        if (ref, ib) in vistos:
                            continue
                        vistos.add((ref, ib))
                        c, v = ref
                        f.write(f"{meta['n']}\t{meta['autor']}\t{meta['titulo']}\t1 Rs {c},{v}\t{blocos[ib][0]}\t{blocos[ib][3]}\t{ib}\t{' '.join(g)}\n")
                        achados[c][meta['n']][ib].add(v)
    meta_de = {m['n']: (m, b) for m, b, t in textos}
    for c in J.CAPS:
        r = achados.get(c, {})
        print(f'== 1 Rs {c}: {len(r)} textos')
        for n, blocosd in sorted(r.items(), key=lambda x: -sum(len(v) for v in x[1].values())):
            m = meta_de[n][0]
            vs = sorted(set(v for s in blocosd.values() for v in s))
            print(f"   {n:>4} {m['autor'][:22]:22} {m['titulo'][:60]:60} blocos={len(blocosd)} vv.{vs[:12]}")
    print('achados em', saida)
    return achados, meta_de


NOMES = ['ܐܠܝܐ', 'ܐܚܒ', 'ܐܝܙܒܠ', 'ܢܒܘܬ', 'ܨܪܦܬ', 'ܟܪܡܠ', 'ܚܘܪܝܒ', 'ܒܥܠ', 'ܡܝܟܐ', 'ܫܠܝܡܘܢ', 'ܐܒܝܫܓ', 'ܚܝܪܡ', 'ܝܘܪܒܥܡ', 'ܪܚܒܥܡ', 'ܐܕܘܢܝܐ']  # Elias, Acab, Jezabel, Nabot, Sarepta, Carmelo, Horeb, Baal, Miqueias, Salomão, Abisag, Hirão, Jeroboão, Roboão, Adonias


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def gravar():
    """Lê o TSV e grava base/ para os autores em comunhão: só blocos com nome de I Reis (Absalão, Urias, Aquitofel, Betsabeia, Semei, Cusai, Tamar, Mical, Amnon, Oza) ou com 3 ou mais versículos achados; pistas para os outros."""
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(BASE, 'siriaco-achados-1reis.tsv'), encoding='utf-8')]
    cache, sel, forte_fora = {}, collections.defaultdict(lambda: {'v': set(), 'nm': set()}), collections.defaultdict(set)
    for n, aut, tit, ref, pg, sec, ib, g in rows:
        n, ib = int(n), int(ib)
        if n not in cache:
            cache[n] = C.ler_tei(n)
        meta, blocos = cache[n]
        tx = ' '.join(C.palavras(blocos[ib][2]))
        nm = {x for x in NOMES if x in tx}
        cap = int(ref.split()[-1].split(',')[0])
        if re.search(FORA, aut):
            if nm or True:
                forte_fora[(cap, n, aut, meta['titulo'])].add(ref)
            continue
        k = (cap, n, ib)
        sel[k]['v'].add(ref)
        sel[k]['nm'] |= nm
    grupos = collections.defaultdict(list)  # (cap, n) -> [ib]
    for (cap, n, ib), d in sel.items():
        if d['nm'] or len(d['v']) >= 3:
            grupos[(cap, n)].append(ib)
    for (cap, n), ibs in sorted(grupos.items()):
        meta, blocos = cache[n]
        ibs = sorted(ibs)
        partes, vs = [], set()
        for ib in ibs:
            d = sel[(cap, n, ib)]
            vs |= {int(r.split(',')[1]) for r in d['v']}
            ctx = [j for j in (ib - 1, ib, ib + 1) if 0 <= j < len(blocos)]
            corpo = '\n'.join(('► ' if j == ib else '  ') + blocos[j][2] for j in ctx)
            partes.append(f"**[bloco {ib}, pág. {blocos[ib][0] or '?'}, seção {blocos[ib][3] or '—'}; versículos de 1 Rs {cap} reconhecidos: " + ', '.join(str(int(r.split(',')[1])) for r in sorted(d['v'])) +
                          (f"; nomes: {len(d['nm'])}" if d['nm'] else '') + ']**\n\n' + corpo)
        arq = f"{slug(meta['autor'].split(' ')[0] + '-' + meta['titulo'].split(' - ')[0].split(':')[0])}-1reis"
        campos = {
            'Autor': meta['autor'],
            'Obra': re.sub(r'\s+', ' ', meta['titulo']),
            'Passagem': f"1 Rs {cap} (vv. {', '.join(map(str, sorted(vs)))}, por citação da Peshitta; ver Nota)",
            'Edição': f"{meta['edicao'] or 'Digital Syriac Corpus'}; {meta['editor']} {meta['data']} (TEI CC BY 4.0; texto de base de domínio público)".replace('  ', ' '),
            'Fonte': f'https://syriaccorpus.org/{n}',
            'Cobre': f'{len(ibs)} bloco(s) do texto siríaco em que o script reconheceu citação de 1 Rs {cap}, com um bloco de contexto antes e depois (► = bloco do achado)',
            'Oriental': 'sim',
            'Língua': 'syr',
        }
        nota = ('Achado por máquina (4-gramas e 3-gramas raros da Peshitta de I Reis, ETCBC): o bloco marcado cita ou lembra o versículo, mas pode ser citação de paralelo '
                '(Sl, 2 Cr, 2 Rs) e o mesmo bloco pode servir a vários capítulos de I Reis (listas de Davi, Salomão e Elias: Afraates). Siríaco sem tradução: '
                'ver a tradução inglesa/latina da edição no corpus. Só entram blocos com nome de I Reis (Elias, Acab, Jezabel, Nabot, Sarepta, Carmelo, Horeb, Baal, Miqueias, Salomão, Abisag, Hirão, Jeroboão, Roboão, Adonias) ou com três ou mais versículos reconhecidos.')
        J.gravar(cap, arq, f"{meta['autor']}, {re.sub(chr(10), ' ', meta['titulo'])[:90]}", campos, '\n\n'.join(partes), nota)
        print(f'1 Rs {cap:2d}: {arq} blocos {ibs}')
    for (cap, n, aut, tit), refs in sorted(forte_fora.items()):
        J.pista(cap, 'ori-siriaco', f"{aut}, «{re.sub(chr(10), ' ', tit)[:80]}» (https://syriaccorpus.org/{n}): trecho com citação de I Reis (vv. {', '.join(sorted(r.split(',')[1] for r in refs))}); fora da comunhão com Roma: só pista (não vai ao site)")
    J.pista(17, 'ori-siriaco', 'Afraates, Demonstrações (ed. Parisot, Patrologia Syriaca I–II; Digital Syriac Corpus): Dem. 3 (Do jejum) e Dem. 4 (Da oração) citam Elias, a seca e o jejum de Elias; Dem. 21 e 23 também: conferir os achados em base/ (aphrahat-…) e o texto inteiro; o jejum de Elias (1 Rs 19,8: quarenta dias) é tema da Dem. 3.')
    J.pista(17, 'ori-siriaco', 'Jacó de Sarug: procurar nos ~195 memre de Bedjan (Homiliae selectae I–V, archive.org `homiliaeselectae01jaco`…) o memra sobre Elias e a viúva de Sarepta (1 Rs 17) e os que tocam em Elias e o Carmelo (1 Rs 18); só uma parte está no Digital Syriac Corpus; pista.')
    J.pista(18, 'ori-siriaco', 'Efrém, Hinos sobre a Virgindade e Hinos sobre a Fé (CSCO; fora do corpus): Elias no Carmelo, o fogo e a água; Aphrahat, Dem. 4 (a oração de Elias que faz descer o fogo); só pista.')
    J.pista(19, 'ori-siriaco', 'Isho`dad de Merv e Dionísio bar Salibi (comentários ao AT; fora da comunhão com Roma): Elias em Horeb e a «voz de silêncio sutil»; Moisés bar Cefa; só pista (uso: só pista).')
    J.pista(8, 'ori-siriaco', 'Isaac de Antioquia e Jacó de Sarug, memre sobre o templo e a dedicação por Salomão (1 Rs 8): procurar nos memre de Bedjan; só uma parte está no corpus.')
    J.pista(3, 'ori-siriaco', 'Efrém, In III Regum (Assemani; já em efrem-in-regum-iii.md) é o comentário de base; no corpus, Afraates (Dem. 14?) cita o pedido de Salomão e o juízo das duas mulheres: conferir os achados.')
    J.gravar_extras('ori-siriaco')
    J.finalizar()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'gravar':
        main()
        gravar()
    else:
        main()
