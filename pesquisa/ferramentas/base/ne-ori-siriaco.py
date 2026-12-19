"""Digital Syriac Corpus: onde os autores siríacos citam ou comentam Neemias (1–13), pela Peshitta (ETCBC, Nehemia). Passo de BUSCA e de gravação (a mesma máquina de esd-ori-siriaco.py).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ne-ori-siriaco.py            # busca
    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ne-ori-siriaco.py gravar     # busca + grava base/

Fontes (fora do git, em pesquisa/cache/): o clone do Digital Syriac Corpus (https://github.com/srophe/syriac-corpus; TEI CC BY 4.0) é o de cache/2samuel/orientais/sc (reaproveitado); a Peshitta de Neemias do ETCBC
(https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Nehemia.txt) vai para cache/neemias/orientais/Nehemia.txt, e o TSV de achados para o mesmo lugar.
Método: 4-gramas de palavras (sem vogais, sem o ܘ inicial) de cada versículo da Peshitta de Neemias que sejam raros (até 2 vezes em Ne e em menos de 40 textos do corpus), e 3-gramas raros (>= 9 letras, em até 3 textos).
Resultado de máquina, com MUITO falso positivo: Ne 7 = Esd 2 (listas); Ne 9 repete salmos históricos e Dn 9; Ne 13,1-2 = Dt 23,4-5; Ne 12 e 11 têm listas de nomes. A Peshitta (ETCBC) usa a numeração hebraica
= Nova Vulgata de Neemias (3,33-38 e 4,1-17): identidade; os autores antigos que citam pela Vulgata (4,1-23) ficam com a numeração da NV aqui. Só entram blocos com 3 ou mais versículos reconhecidos ou com nome próprio de Ne
(Neemias, Esdras, Sanabalat, Tobias, Artaxerxes, Eliasib). Autores fora da comunhão com Roma (Narsai, Filoxeno, Dionísio bar Salibi, Isho`dad, bar Koni, Timóteo II, Isaac de Nínive…): só pista («Uso: só pista»).
"""
import collections, os, re, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as J
import ori_siriaco_comum as C

BASE = os.path.join(J.CACHE, 'orientais')
SC = os.path.join(os.path.join(J.RAIZ, "cache", "2samuel"), 'orientais', 'sc', 'data', 'tei')
C.SC = SC
if not os.path.isdir(SC):
    os.makedirs(BASE, exist_ok=True)
    subprocess.run(['git', 'clone', '--depth', '1', '-q', 'https://github.com/srophe/syriac-corpus.git', os.path.join(BASE, 'sc')], check=True)
os.makedirs(BASE, exist_ok=True)
PESH = os.path.join(BASE, 'Nehemia.txt')
if not os.path.exists(PESH):
    urllib.request.urlretrieve('https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Nehemia.txt', PESH)

AUTORES = ['Ephrem', 'Aphrahat', 'Jacob of Serugh', 'Narsai', 'Isaac of Nineveh', 'Philoxenos', 'Dionysius bar', 'Isaac of Antioch', 'Balai', 'Rabbula',
           'John the Solitary', 'Joseph Hazzaya', 'Ishoʿyahb', 'Moshe bar Kepha', 'Gregorius bar Hebraeus', 'Timothy II', 'Simeon of Beth Arsham', 'Abraham of Nathpar',
           'Jacob of Nisibis', 'Thomas of Edessa', 'Anton of Tagrit', 'Titus of Bostra', 'Papa bar Aggai', 'Barlaha', 'Judah Kyriakos', 'Jacob of Edessa', 'Cyrillona',
           'Ishodad', 'Isho', 'Theodore bar Koni', 'Daniel of Salah']
FORA = r'Joseph Hazzaya|Ishoʿyahb|Abraham of Nathpar|Barlaha|Narsai|Philoxenos|Dionysius bar|Salibi|Isho|Koni|Timothy II|Isaac of Nineveh|Jacob of Edessa|Moshe bar Kepha|Gregorius bar Hebraeus|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Anton of Tagrit'
LIVRO_GRADUUM = range(188, 219)


def nv(c, v):
    """A Peshitta (ETCBC, Nehemia) segue a numeração hebraica = Nova Vulgata de Neemias: identidade."""
    return (c, v)


def peshitta_ne():
    txt = open(PESH, encoding='utf-8').read()
    vers, cap, atual = {}, 0, None
    for linha in txt.splitlines():
        m = re.match(r'Chapter (\d+)', linha)
        if m:
            cap = int(m.group(1)); atual = None; continue
        m = re.match(r'(\d+) (.*)', linha)
        if m:
            atual = nv(cap, int(m.group(1))); vers[atual] = m.group(2)
        elif atual and linha.strip():
            vers[atual] += ' ' + linha.strip()
    return vers


def main():
    pj = peshitta_ne()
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
    saida = os.path.join(BASE, 'siriaco-achados-neemias.tsv')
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
                        f.write(f"{meta['n']}\t{meta['autor']}\t{meta['titulo']}\tNe {c},{v}\t{blocos[ib][0]}\t{blocos[ib][3]}\t{ib}\t{' '.join(g)}\n")
                        achados[c][meta['n']][ib].add(v)
    meta_de = {m['n']: (m, b) for m, b, t in textos}
    for c in J.CAPS:
        r = achados.get(c, {})
        print(f'== Ne {c}: {len(r)} textos')
        for n, blocosd in sorted(r.items(), key=lambda x: -sum(len(v) for v in x[1].values())):
            m = meta_de[n][0]
            vs = sorted(set(v for s in blocosd.values() for v in s))
            print(f"   {n:>4} {m['autor'][:22]:22} {m['titulo'][:60]:60} blocos={len(blocosd)} vv.{vs[:12]}")
    print('achados em', saida)
    return achados, meta_de


NOMES = ['ܢܚܡܝܐ', 'ܥܙܪܐ', 'ܣܢܒܠܛ', 'ܛܘܒܝܐ', 'ܐܪܛܚܫܫܬ', 'ܐܠܝܫܝܒ']  # Neemias, Esdras, Sanabalat, Tobias, Artaxerxes, Eliasib


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def gravar():
    """Lê o TSV e grava base/ para os autores em comunhão: só blocos com nome próprio de Ne ou com 3 ou mais versículos achados; pistas para os outros."""
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(BASE, 'siriaco-achados-neemias.tsv'), encoding='utf-8')]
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
    ARQS, CAPS_ = [], set()
    grupos = collections.defaultdict(list)  # (cap, n) -> [ib]
    for (cap, n, ib), d in sel.items():
        if d['nm'] or len(d['v']) >= 3:
            grupos[(cap, n)].append(ib)
    # autores em comunhão com só 1–2 versículos reconhecidos e sem nome próprio: não viram arquivo; vão como pista (sem texto)
    soltos = collections.defaultdict(set)
    for (cap, n, ib), d in sel.items():
        if (cap, n) not in grupos:
            soltos[(cap, n)] |= {int(r.split(',')[1]) for r in d['v']}
    for (cap, n), vs in sorted(soltos.items()):
        meta, blocos = cache[n]
        J.pista(cap, 'ori-siriaco', f"{meta['autor']}, «{re.sub(chr(10), ' ', meta['titulo'])[:80]}» (https://syriaccorpus.org/{n}): 1–2 versículos reconhecidos de Ne {cap} (vv. {', '.join(map(str, sorted(vs)))}), sem nome próprio: provável falso positivo; conferir no texto antes de usar (não gravado como base).")
    for (cap, n), ibs in sorted(grupos.items()):
        meta, blocos = cache[n]
        ibs = sorted(ibs)
        partes, vs = [], set()
        for ib in ibs:
            d = sel[(cap, n, ib)]
            vs |= {int(r.split(',')[1]) for r in d['v']}
            ctx = [j for j in (ib - 1, ib, ib + 1) if 0 <= j < len(blocos)]
            corpo = '\n'.join(('► ' if j == ib else '  ') + blocos[j][2] for j in ctx)
            partes.append(f"**[bloco {ib}, pág. {blocos[ib][0] or '?'}, seção {blocos[ib][3] or '—'}; versículos de Ne {cap} reconhecidos: " + ', '.join(str(int(r.split(',')[1])) for r in sorted(d['v'])) +
                          (f"; nomes: {len(d['nm'])}" if d['nm'] else '') + ']**\n\n' + corpo)
        arq = f"{slug(meta['autor'].split(' ')[0] + '-' + meta['titulo'].split(' - ')[0].split(':')[0])}-neemias"
        campos = {
            'Autor': meta['autor'],
            'Obra': re.sub(r'\s+', ' ', meta['titulo']),
            'Passagem': f"Ne {cap} (vv. {', '.join(map(str, sorted(vs)))}, por citação da Peshitta; ver Nota)",
            'Edição': f"{meta['edicao'] or 'Digital Syriac Corpus'}; {meta['editor']} {meta['data']} (TEI CC BY 4.0; texto de base de domínio público)".replace('  ', ' '),
            'Fonte': f'https://syriaccorpus.org/{n}',
            'Cobre': f'{len(ibs)} bloco(s) do texto siríaco em que o script reconheceu citação de Ne {cap}, com um bloco de contexto antes e depois (► = bloco do achado)',
            'Oriental': 'sim',
            'Língua': 'syr',
        }
        nota = ('Achado por máquina (4-gramas e 3-gramas raros da Peshitta de Neemias, ETCBC): o bloco marcado cita ou lembra o versículo, mas pode ser citação de paralelo '
                '(Esd 2–10, Dt 23, Sl 105–106, Dn 9, Is 58, Jr 17) e o mesmo bloco pode servir a vários capítulos (a lista de Ne 7 = Esd 2). Siríaco sem tradução: '
                'ver a tradução inglesa/latina da edição no corpus. Só entram blocos com nome próprio de Neemias (Neemias, Esdras, Sanabalat, Tobias, Artaxerxes, Eliasib) ou com três ou mais versículos reconhecidos.')
        J.gravar(cap, arq, f"{meta['autor']}, {re.sub(chr(10), ' ', meta['titulo'])[:90]}", campos, '\n\n'.join(partes), nota)
        ARQS.append(f'{cap:03d}/base/{arq}.md'); CAPS_.add(cap)
        print(f'Ne {cap:2d}: {arq} blocos {ibs}')
    for (cap, n, aut, tit), refs in sorted(forte_fora.items()):
        J.pista(cap, 'ori-siriaco', f"{aut}, «{re.sub(chr(10), ' ', tit)[:80]}» (https://syriaccorpus.org/{n}): trecho com citação de Neemias (vv. {', '.join(sorted(r.split(',')[1] for r in refs))}); fora da comunhão com Roma: só pista (não vai ao site)")
    J.pista(2, 'ori-siriaco', 'O muro de Jerusalém e Neemias, o copeiro (Ne 1–2; 4): Efrém (Hinos de Nísibis e Comentário ao Diatessaron) e Afraates (Dem. 19, sobre os judeus; Dn 9 e as setenta semanas contadas desde Artaxerxes); só pista (indicação de memória, a conferir).')
    J.pista(8, 'ori-siriaco', 'Esdras lê a Lei (Ne 8) e a lenda de 4 Esd 14 (a restauração dos livros): Afraates e Efrém; Isho`dad e Dionísio bar Salibi (fora da comunhão: só pista).')
    J.pista(13, 'ori-siriaco', 'O sábado profanado (Ne 13,15-22) e Salomão e as mulheres estrangeiras (Ne 13,26): Efrém e Afraates, Dem. 13 (sobre o sábado): só pista (indicação de memória, a conferir).')
    J.gravar_extras('ori-siriaco')
    J.finalizar()
    import _neemias_gregos as G
    G.registrar('ne-ori-siriaco', 'Digital Syriac Corpus x Peshitta de Neemias (ETCBC Nehemia), 4/3-gramas raros; só autores em comunhão gravam; os de fora, só pista', sorted(CAPS_), ARQS, 'todos os achados são de 1–2 versículos sem nome próprio (falsos positivos prováveis: Ne 7 = Esd 2, Dt 23, Sl 105–106, Dn 9); ficaram só como pistas')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'gravar':
        main()
        gravar()
    else:
        main()
