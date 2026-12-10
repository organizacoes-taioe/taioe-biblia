"""Digital Syriac Corpus: onde os autores siríacos citam ou comentam Rute (1–4), pela Peshitta (ETCBC) e pelos nomes (Rute, Booz, Noemi…).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-ori-siriaco.py            # busca (TSV + resumo)
    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-ori-siriaco.py gravar     # busca + grava base/

Fontes (fora do git, em pesquisa/cache/rute/orientais/, que é link para cache/juizes/orientais, no D:):
- sc/: clone raso de https://github.com/srophe/syriac-corpus (Digital Syriac Corpus; TEI CC BY 4.0, texto de base de domínio público), ~630 textos, 48 MB
  (já clonado para Juízes e Josué; clona de novo se faltar);
- Ruth.txt: Peshitta de Rute do ETCBC (https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Ruth.txt), só para achar as citações.
Dois passos, como em Juízes (jz-ori-siriaco.py): (1) 4-gramas de palavras (sem vogais, sem o ܘ inicial) raros de cada versículo da Peshitta de Rute (até 2 vezes
em Rute e em menos de 40 textos do corpus) e 3-gramas raros (≥ 9 letras, até 3 textos); (2) blocos com o nome de Rute (ܪܥܘܬ) junto de outro nome da história (ܒܥܙ,
ܢܥܡܝ, ܥܪܦܐ, ܐܠܝܡܠܟ, ܥܘܒܕ, ܡܘܐܒܝܬܐ) ou das outras antepassadas de Cristo (ܬܡܪ Tamar, ܪܚܒ Raab): é como os siríacos falam de Rute em hinos e cartas, quase sem citar o texto.
«gravar»: cada texto com achados vira um arquivo por capítulo, com o bloco e o contexto (±1 bloco). Só entra bloco com 3+ versículos reconhecidos OU com nome
(passo 2, ou nome próprio da história no bloco do passo 1). Resultado de máquina: falso positivo possível (ܪܥܘܬ também é «pastoreio, vontade» em siríaco comum; Rt 1,16
lembra Gn 12 e Sl; o mesmo versículo aparece em Mt 1,5-6 e na genealogia de Lc). Capítulo dos achados só por nome: aproximado (Tamar/Raab/Obed → Rt 4; Noemi/Orfa/Moab → Rt 1; Booz sozinho → Rt 3).
Autores fora da comunhão com Roma (Narsai, Filoxeno, Dionísio bar Salibi, Isho`dad, bar Koni, Timóteo II, Isaac de Nínive…): só pista.
"""
import collections, os, re, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as J
import ori_siriaco_comum as C

BASE = os.path.join(J.CACHE, 'orientais')
SC = os.path.join(BASE, 'sc', 'data', 'tei')
C.SC = SC
if not os.path.isdir(SC):
    os.makedirs(BASE, exist_ok=True)
    subprocess.run(['git', 'clone', '--depth', '1', '-q', 'https://github.com/srophe/syriac-corpus.git', os.path.join(BASE, 'sc')], check=True)
PESH = os.path.join(BASE, 'Ruth.txt')
if not os.path.exists(PESH):
    urllib.request.urlretrieve('https://raw.githubusercontent.com/ETCBC/peshitta/master/plain/0.2/Ruth.txt', PESH)

FORA = r'Narsai|Philoxenos|Dionysius bar|Salibi|Isho|Koni|Timothy II|Isaac of Nineveh|Jacob of Edessa|Moshe bar Kepha|Gregorius bar Hebraeus|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Isaac of Antioch|Ishoʿyahb|Ishodad|Zuqnin'  # Zuqnin: crônica miafisita (autor anônimo); casada com o título
LIVRO_GRADUUM = range(188, 219)
EXCLUIR = {100, 119, 120, 121, 122, 141, 526}  # Evangelhos/Atos (a própria Escritura, genealogia de Mt 1,5) e o Romance de Juliano (ܪܥܘܬ comum: falso positivo)
# nomes: Rute, Booz, Noemi, Orfa, Elimeleque, Obed, «moabita»; Tamar, Raab
RUTE, OUTROS = 'ܪܥܘܬ', ['ܒܥܙ', 'ܢܥܡܝ', 'ܥܪܦܐ', 'ܐܠܝܡܠܟ', 'ܥܘܒܕ', 'ܡܘܐܒܝܬܐ', 'ܬܡܪ', 'ܪܚܒ']
PROPRIOS = ['ܒܥܙ', 'ܢܥܡܝ', 'ܥܪܦܐ', 'ܐܠܝܡܠܟ', 'ܥܘܒܕ']  # nomes que só vêm da história de Rute


def peshitta():
    vers, cap, atual = {}, 0, None
    for linha in open(PESH, encoding='utf-8').read().splitlines():
        m = re.match(r'Chapter (\d+)', linha)
        if m:
            cap = int(m.group(1)); atual = None; continue
        m = re.match(r'(\d+) (.*)', linha)
        if m:
            atual = (cap, int(m.group(1))); vers[atual] = m.group(2)
        elif atual and linha.strip():
            vers[atual] += ' ' + linha.strip()
    return {k: v for k, v in vers.items() if k[1] > 0}


def cap_por_nomes(tx):
    if any(x in tx for x in ('ܬܡܪ', 'ܪܚܒ', 'ܥܘܒܕ')):
        return 4
    if 'ܒܥܙ' in tx:
        return 3
    return 1


def main():
    pj = peshitta()
    textos = []
    for f in sorted(os.listdir(SC)):
        if not f.endswith('.xml'):
            continue
        n = int(f[:-4])
        meta, blocos = C.ler_tei(n)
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
    saida = os.path.join(BASE, 'siriaco-achados-rute.tsv')
    achados = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(set)))  # cap -> n -> bloco -> {v}
    nomes_blocos = collections.defaultdict(list)  # n -> [ib]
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
                        f.write(f"{meta['n']}\t{meta['autor']}\t{meta['titulo']}\tRt {c},{v}\t{blocos[ib][0]}\t{blocos[ib][3]}\t{ib}\t{' '.join(g)}\n")
                        achados[c][meta['n']][ib].add(v)
            for ib, (pg, tipo, tx, sec) in enumerate(blocos):
                w = ' '.join(C.palavras(tx))
                if RUTE in w.split() and any(x in w.split() for x in OUTROS):
                    nomes_blocos[meta['n']].append(ib)
                    f.write(f"{meta['n']}\t{meta['autor']}\t{meta['titulo']}\tNOMES\t{pg}\t{sec}\t{ib}\t{RUTE}+\n")
    meta_de = {m['n']: (m, b) for m, b, t in textos}
    for c in J.CAPS:
        r = achados.get(c, {})
        print(f'== Rt {c}: {len(r)} textos')
        for n, blocosd in sorted(r.items(), key=lambda x: -sum(len(v) for v in x[1].values())):
            m = meta_de[n][0]
            vs = sorted(set(v for s in blocosd.values() for v in s))
            print(f"   {n:>4} {m['autor'][:22]:22} {m['titulo'][:60]:60} blocos={len(blocosd)} vv.{vs[:12]}")
    print('== por nomes (Rute + outro nome):')
    for n, ibs in sorted(nomes_blocos.items()):
        m = meta_de[n][0]
        print(f"   {n:>4} {m['autor'][:22]:22} {m['titulo'][:60]:60} blocos={ibs}")
    print('achados em', saida)


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def gravar():
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(BASE, 'siriaco-achados-rute.tsv'), encoding='utf-8')]
    cache, sel, nome_sel, fora = {}, collections.defaultdict(set), {}, collections.defaultdict(set)
    for n, aut, tit, ref, pg, sec, ib, g in rows:
        n, ib = int(n), int(ib)
        if n in EXCLUIR:
            continue
        if n not in cache:
            cache[n] = C.ler_tei(n)
        meta, blocos = cache[n]
        tx = ' '.join(C.palavras(blocos[ib][2]))
        proprio = any(x in tx.split() for x in PROPRIOS)
        if ref == 'NOMES':
            if re.search(FORA, aut + ' ' + tit):
                fora[(cap_por_nomes(tx), n, aut, meta['titulo'])].add(ib)
            else:
                nome_sel[(n, ib)] = cap_por_nomes(tx)
            continue
        cap = int(ref.split()[1].split(',')[0])
        if re.search(FORA, aut + ' ' + tit):
            if proprio:
                fora[(cap, n, aut, meta['titulo'])].add(ib)
            continue
        sel[(cap, n, ib)].add(ref)
        if proprio:
            sel[(cap, n, ib)].add('PROPRIO')
    grupos = collections.defaultdict(lambda: collections.defaultdict(set))  # (cap, n) -> ib -> {refs}
    for (cap, n, ib), refs in sel.items():
        vs = {r for r in refs if r != 'PROPRIO'}
        if 'PROPRIO' in refs or len(vs) >= 3:
            grupos[(cap, n)][ib] |= vs
    for (n, ib), cap in nome_sel.items():
        grupos[(cap, n)][ib] |= set()
    for (cap, n), d in sorted(grupos.items()):
        meta, blocos = cache[n]
        ibs = sorted(d)
        partes, vs = [], set()
        for ib in ibs:
            rs = sorted(d[ib])
            vs |= {int(r.split(',')[1]) for r in rs}
            ctx = [j for j in (ib - 1, ib, ib + 1) if 0 <= j < len(blocos)]
            corpo = '\n'.join(('► ' if j == ib else '  ') + blocos[j][2] for j in ctx)
            partes.append(f"**[bloco {ib}, pág. {blocos[ib][0] or '?'}, seção {blocos[ib][3] or '—'}; " +
                          (('versículos de Rt reconhecidos: ' + ', '.join(str(int(r.split(',')[1])) for r in rs)) if rs else 'achado só pelos nomes (Rute + outro nome)') + ']**\n\n' + corpo)
        arq = f"{slug(meta['autor'].split(' ')[0] + '-' + meta['titulo'].split(' - ')[0].split(':')[0])}-rute"
        campos = {
            'Autor': meta['autor'],
            'Obra': re.sub(r'\s+', ' ', meta['titulo']),
            'Passagem': f"Rt {cap} (" + (f"vv. {', '.join(map(str, sorted(vs)))}, por citação da Peshitta; " if vs else '') + 'ver Nota)',
            'Edição': f"{meta['edicao'] or 'Digital Syriac Corpus'}; {meta['editor']} {meta['data']} (TEI CC BY 4.0; texto de base de domínio público)".replace('  ', ' '),
            'Fonte': f'https://syriaccorpus.org/{n}',
            'Cobre': f'{len(ibs)} bloco(s) do texto siríaco em que o script reconheceu Rute (citação ou nomes), com um bloco de contexto antes e depois (► = bloco do achado)',
            'Oriental': 'sim',
            'Língua': 'syr',
        }
        nota = ('Achado por máquina (4-gramas e 3-gramas raros da Peshitta de Rute, ETCBC, e blocos com ܪܥܘܬ + outro nome da história): o bloco marcado cita ou lembra Rute, mas pode ser '
                'alusão à genealogia de Mt 1,5 ou à lista de Tamar, Raab e Rute; capítulo atribuído por nomes é aproximado (Tamar, Raab, Obed → Rt 4; Booz sozinho → Rt 3; Noemi, Orfa, Moab → Rt 1). '
                'ܪܥܘܬ também é palavra comum («pastoreio, vontade»): conferir. Siríaco sem tradução: ver a tradução inglesa da edição no corpus.')
        J.gravar(cap, arq, f"{meta['autor']}, {re.sub(chr(10), ' ', meta['titulo'])[:90]}", campos, '\n\n'.join(partes), nota)
        print(f'Rt {cap}: {arq} blocos {ibs}')
    for (cap, n, aut, tit), ibs in sorted(fora.items()):
        J.pista(cap, 'rt-ori-siriaco', f"{aut}, «{re.sub(chr(10), ' ', tit)[:80]}» (https://syriaccorpus.org/{n}): blocos {sorted(ibs)} com Rute; fora da comunhão com Roma: só pista (não vai ao site)")
    J.pista(1, 'rt-ori-siriaco', 'Isho`dad de Merv, comentário a Rute (Gibson, Commentaries of Isho`dad; não está no corpus); Teodoro bar Koni (Livro dos Escólios): Igreja do Oriente, só pista, não conferidos.')
    J.pista(4, 'rt-ori-siriaco', 'Dionísio bar Salibi, comentário a Rute (Digital Syriac Corpus só tem Juízes, nº 235); miafisita, fora da comunhão: só pista, a conferir em manuscrito/edição.')
    J.gravar_extras('rt-ori-siriaco')
    J.finalizar()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'gravar':
        main()
        gravar()
    else:
        main()
