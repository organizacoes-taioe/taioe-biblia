"""Digital Syriac Corpus: onde os autores siríacos citam ou comentam Juízes (1–21), pela Peshitta (ETCBC). Passo de BUSCA: grava os achados em TSV e um resumo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-ori-siriaco.py            # busca
    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-ori-siriaco.py gravar     # busca + grava base/

Fontes (fora do git, em pesquisa/cache/juizes/orientais/, no D:):
- sc/: clone raso de https://github.com/srophe/syriac-corpus (Digital Syriac Corpus; TEI CC BY 4.0, texto de base de domínio público), ~630 textos, 48 MB;
- Judges.txt: Peshitta de Juízes do ETCBC (https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Judges.txt), só para achar as citações.
Reaproveita as funções de ori_siriaco_comum.py (ler_tei, palavras), apontando C.SC para o clone novo.
Método (o do ori-siriaco-buscar.py): 4-gramas de palavras (sem vogais, sem o ܘ inicial) de cada versículo da Peshitta de Juízes que sejam raros (até 2 vezes na Peshitta de
Juízes e em menos de 40 textos do corpus), e 3-gramas raros (de pelo menos 9 letras, em até 3 textos). Varre os textos dos autores da lista AUTORES.
«gravar»: para cada capítulo, cada texto com achados vira um arquivo (autor/obra) com o bloco do achado e o contexto (±1 bloco), por página do corpus. Resultado
de máquina: pode ter falso positivo (o mesmo versículo citado em Jz e em outro livro: p. ex. Jz 1,10-15 = Js 15,13-19 e Jz 2,6-9 = Js 24,28-31) e perde as alusões sem citação.
Autores fora da comunhão com Roma (Narsai, Filoxeno, Dionísio bar Salibi, Isho`dad, bar Koni, Timóteo II, Isaac de Nínive…): arquivo com «Uso: só pista».
"""
import collections, os, re, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as J
import ori_siriaco_comum as C

BASE = os.path.join(J.CACHE, 'orientais')
SC = os.path.join(BASE, 'sc', 'data', 'tei')
C.SC = SC
if not os.path.isdir(SC):
    os.makedirs(BASE, exist_ok=True)
    subprocess.run(['git', 'clone', '--depth', '1', '-q', 'https://github.com/srophe/syriac-corpus.git', os.path.join(BASE, 'sc')], check=True)
PESH = os.path.join(BASE, 'Judges.txt')
if not os.path.exists(PESH):
    urllib.request.urlretrieve('https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Judges.txt', PESH)

AUTORES = ['Ephrem', 'Aphrahat', 'Jacob of Serugh', 'Narsai', 'Isaac of Nineveh', 'Philoxenos', 'Dionysius bar', 'Isaac of Antioch', 'Balai', 'Rabbula',
           'John the Solitary', 'Joseph Hazzaya', 'Ishoʿyahb', 'Moshe bar Kepha', 'Gregorius bar Hebraeus', 'Timothy II', 'Simeon of Beth Arsham', 'Abraham of Nathpar',
           'Jacob of Nisibis', 'Thomas of Edessa', 'Anton of Tagrit', 'Titus of Bostra', 'Papa bar Aggai', 'Barlaha', 'Judah Kyriakos', 'Jacob of Edessa', 'Cyrillona',
           'Ishodad', 'Isho', 'Theodore bar Koni', 'Daniel of Salah']
FORA = r'Narsai|Philoxenos|Dionysius bar|Salibi|Isho|Koni|Timothy II|Isaac of Nineveh|Jacob of Edessa|Moshe bar Kepha|Gregorius bar Hebraeus|Daniel of Salah|Simeon of Beth Arsham|Cyrillona'
LIVRO_GRADUUM = range(188, 219)


def peshitta_juizes():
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
    pj = peshitta_juizes()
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
    saida = os.path.join(BASE, 'siriaco-achados-juizes.tsv')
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
                        f.write(f"{meta['n']}\t{meta['autor']}\t{meta['titulo']}\tJz {c},{v}\t{blocos[ib][0]}\t{blocos[ib][3]}\t{ib}\t{' '.join(g)}\n")
                        achados[c][meta['n']][ib].add(v)
    meta_de = {m['n']: (m, b) for m, b, t in textos}
    for c in J.CAPS:
        r = achados.get(c, {})
        print(f'== Jz {c}: {len(r)} textos')
        for n, blocosd in sorted(r.items(), key=lambda x: -sum(len(v) for v in x[1].values())):
            m = meta_de[n][0]
            vs = sorted(set(v for s in blocosd.values() for v in s))
            print(f"   {n:>4} {m['autor'][:22]:22} {m['titulo'][:60]:60} blocos={len(blocosd)} vv.{vs[:12]}")
    print('achados em', saida)
    return achados, meta_de


NOMES = ['ܓܕܥܘܢ', 'ܫܡܫܘܢ', 'ܕܒܘܪܐ', 'ܣܝܣܪܐ', 'ܐܒܝܡܠܟ', 'ܥܬܢܐܝܠ', 'ܕܠܝܠܐ', 'ܡܢܘܚ', 'ܝܦܬܚ', 'ܝܦܬܗ']  # Gedeão, Sansão, Débora, Sísara, Abimeleque, Otoniel, Dalila, Manoé, Jefté (duas grafias); nomes comuns (Barac, Micas, Madiã) ficaram de fora: davam falso positivo


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def gravar():
    """Lê o TSV e grava base/ para os autores em comunhão: só blocos com nome de Juízes/Raab/Jericó… ou com 3 ou mais versículos achados; pistas para os outros."""
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(BASE, 'siriaco-achados-juizes.tsv'), encoding='utf-8')]
    cache, sel, forte_fora = {}, collections.defaultdict(lambda: {'v': set(), 'nm': set()}), collections.defaultdict(set)
    for n, aut, tit, ref, pg, sec, ib, g in rows:
        n, ib = int(n), int(ib)
        if n not in cache:
            cache[n] = C.ler_tei(n)
        meta, blocos = cache[n]
        tx = ' '.join(C.palavras(blocos[ib][2]))
        nm = {x for x in NOMES if x in tx}
        cap = int(ref.split()[1].split(',')[0])
        if re.search(FORA, aut):
            if nm:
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
            partes.append(f"**[bloco {ib}, pág. {blocos[ib][0] or '?'}, seção {blocos[ib][3] or '—'}; versículos de Jz {cap} reconhecidos: " + ', '.join(str(int(r.split(',')[1])) for r in sorted(d['v'])) +
                          (f"; nomes: {len(d['nm'])}" if d['nm'] else '') + ']**\n\n' + corpo)
        arq = f"{slug(meta['autor'].split(' ')[0] + '-' + meta['titulo'].split(' - ')[0].split(':')[0])}-juizes"
        campos = {
            'Autor': meta['autor'],
            'Obra': re.sub(r'\s+', ' ', meta['titulo']),
            'Passagem': f"Jz {cap} (vv. {', '.join(map(str, sorted(vs)))}, por citação da Peshitta; ver Nota)",
            'Edição': f"{meta['edicao'] or 'Digital Syriac Corpus'}; {meta['editor']} {meta['data']} (TEI CC BY 4.0; texto de base de domínio público)".replace('  ', ' '),
            'Fonte': f'https://syriaccorpus.org/{n}',
            'Cobre': f'{len(ibs)} bloco(s) do texto siríaco em que o script reconheceu citação de Jz {cap}, com um bloco de contexto antes e depois (► = bloco do achado)',
            'Oriental': 'sim',
            'Língua': 'syr',
        }
        nota = ('Achado por máquina (4-gramas e 3-gramas raros da Peshitta de Juízes, ETCBC): o bloco marcado cita ou lembra o versículo, mas pode ser citação de paralelo '
                '(Dt, Nm, Sl, Hb) e o mesmo bloco pode servir a vários capítulos de Juízes (listas das façanhas de Juízes: Afraates, Dem. 3, 14). Siríaco sem tradução: '
                'ver a tradução inglesa/latina da edição no corpus. Só entram blocos com nome de Juízes/Raab/Jericó/Gabaon/Acã/Guilgal ou com três ou mais versículos reconhecidos.')
        J.gravar(cap, arq, f"{meta['autor']}, {re.sub(chr(10), ' ', meta['titulo'])[:90]}", campos, '\n\n'.join(partes), nota)
        print(f'Jz {cap:2d}: {arq} blocos {ibs}')
    for (cap, n, aut, tit), refs in sorted(forte_fora.items()):
        J.pista(cap, 'jz-ori-siriaco', f"{aut}, «{re.sub(chr(10), ' ', tit)[:80]}» (https://syriaccorpus.org/{n}): trecho com Juízes/Raab/Jericó… (vv. {', '.join(sorted(r.split(',')[1] for r in refs))}); fora da comunhão com Roma: só pista (não vai ao site)")
    J.pista(1, 'jz-ori-siriaco', 'Dionísio bar Salibi, Comentário literal a Juízes (Digital Syriac Corpus nº 235, https://syriaccorpus.org/235; ~16 KB, só os versículos escolhidos): fora da comunhão com Roma, só pista.')
    J.pista(14, 'jz-ori-siriaco', 'Narsai, Homilia sobre Sansão («On Samson», Digital Syriac Corpus nº 101, https://syriaccorpus.org/101): Igreja do Oriente, fora da comunhão com Roma, só pista; cobre Jz 13–16 (Jz 13, 14, 15, 16).')
    J.pista(1, 'jz-ori-siriaco', 'Isho`dad de Merv, comentário a Juízes (Gibson, Commentaries of Isho`dad, vol. de Juízes: não está no corpus); Teodoro bar Koni (Livro dos Escólios): só pista, não conferidos aqui.')
    J.pista(11, 'jz-ori-siriaco', 'Jacó de Sarug: procurar nos ~195 memre de Bedjan (Homiliae selectae I–V, archive.org `homiliaeselectae01jaco`…) um memra sobre Jefté e sua filha ou sobre Sansão: o corpus só tem 39 e nenhum saiu nos achados.')
    J.gravar_extras('jz-ori-siriaco')
    J.finalizar()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'gravar':
        main()
        gravar()
    else:
        main()
