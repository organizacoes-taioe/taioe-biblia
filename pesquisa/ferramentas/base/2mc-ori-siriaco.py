"""Digital Syriac Corpus: onde os autores siríacos nomeiam os Macabeus (ܡܩܒܝܐ), a mãe dos sete (Shmuni, ܫܡܘܢܝ), Eleazar (ܐܠܥܙܪ, só com contexto), Nicanor, Heliodoro ou Razis, por NOME (a Peshitta de II Macabeus não existe no cânon siríaco antigo; busca só por nome, sobre o texto sem vogais nem sinais).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-ori-siriaco.py gravar

Fonte: o clone do Digital Syriac Corpus (TEI CC BY 4.0; base de domínio público) em cache/2samuel/orientais/sc (reaproveitado). Capítulo por nome (aproximado): Macabeus e Shmuni 7, com Eleazar 6, Nicanor 15, Heliodoro 3, Razis 14, Antíoco só junto de um destes. Afraates (Demonstrações 5, 13 e 21) e Jacó de Sarug entram se nomearem os Macabeus; autores fora da comunhão com Roma (e os textos anônimos miafisitas): arquivo com «Uso: só pista».
Sem Efrém: o corpus não o nomeia com estes nomes.
"""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as J
import ori_siriaco_comum as C
import _2macabeus_gregos as G

SC = os.path.join(J.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
C.SC = SC
FORA = r'Joseph Hazzaya|Ishoʿyahb|Abraham of Nathpar|Barlaha|Narsai|Philoxenos|Dionysius bar|Salibi|Isho|Koni|Timothy II|Isaac of Nineveh|Jacob of Edessa|Moshe bar Kepha|Gregorius bar Hebraeus|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Anton of Tagrit|Moses bar Kepha|Bar Hebraeus|John of Dalyatha|Sahdona|Martyrius|Babai|Mar Aba|Ishodad|Theodore bar|Michael|Nestorius|John Rufus|Anonymous'
L_, E_ = '(?<![\u0710-\u072f])', '(?![\u0710-\u072f])'
SIN = re.compile('[\u0300-\u036f\u0730-\u074f\u0640\u200c\u200d]')
NOMES = [('Macabeus', L_ + 'ܡ[ܩܟ]ܒ(?:ܝܐ|ܝܘܣ|ܝܝܢ|ܝ|ܐܝ|ܝܬܐ)' + E_, 7), ('Shmuni (a mãe dos sete)', L_ + 'ܫܡܘܢܝ', 7), ('Heliodoro', 'ܗܠܝܕܘܪ|ܗܝܠܝܕܘܪ', 3), ('Razis', L_ + 'ܪܙܝܣ', 14)]
EXTRA = [('Eleazar', L_ + 'ܐܠܥܙܪ|' + L_ + 'ܐܠܝܥܙܪ|' + L_ + 'ܐܠܥܐܙܪ'), ('Nicanor', 'ܢܝܩܢܘܪ|ܢܩܢܘܪ|ܢܝܩܐܢܘܪ'), ('Antíoco', 'ܐܢܛܝܘܟܘܣ|ܐܢܛܝܟܘܣ|ܐܢܛܝܘܟܣ')]
CTX_E = 'ܚܙܝܪܐ|ܣܦܪܐ|ܣܒܐ|ܫܡܘܢܝ|ܡܩܒ|ܐܢܛܝܘܟ|ܙܩܝܢܐ|ܐܚܐ ܫܒܥܐ|ܫܒܥܐ ܒܢܝܐ|ܫܒܥܐ ܐܚܝܢ'
CTX_N = 'ܝܗܘܕܐ|ܡܩܒ|ܐܠܩܝܡܘܣ|ܓܘܪܓܝܐܣ'


def blocos_achados(blocos):
    """{(cap, ib): [nomes]} sobre o texto sem sinais: nome sozinho (Macabeus, Shmuni, Heliodoro, Razis) ou com contexto (Eleazar 6, Nicanor 15, Antíoco 7)."""
    st = [SIN.sub('', b[2]) for b in blocos]
    out = collections.defaultdict(list)
    for ib, tx in enumerate(st):
        viz = ' '.join(st[max(0, ib - 1):ib + 2])
        for nome, rx, cap in NOMES:
            if re.search(rx, tx):
                out[(cap, ib)].append(nome)
        mac = any(k[1] == ib and k[0] == 7 for k in out)
        if re.search(EXTRA[0][1], tx) and re.search(CTX_E, viz):
            out[(6, ib)].append('Eleazar')
            if mac or re.search('ܫܡܘܢܝ|ܡܩܒ|ܫܒܥܐ', viz):
                out[(7, ib)].append('Eleazar (com os sete irmãos)')
        if re.search(EXTRA[1][1], tx) and re.search(CTX_N, viz):
            out[(15, ib)].append('Nicanor')
        if re.search(EXTRA[2][1], tx) and (mac or re.search('ܫܡܘܢܝ|ܡܩܒ|ܐܠܥܙܪ', viz)):
            out[(7, ib)].append('Antíoco')
    return out


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def main():
    achados = collections.defaultdict(list)  # (cap, n) -> [(ib, nome)]
    meta_de, blocos_de = {}, {}
    prerx = [rx for _, rx, _ in NOMES]
    for f in sorted(os.listdir(SC), key=lambda x: int(x[:-4]) if x[:-4].isdigit() else 0):
        if not f.endswith('.xml'):
            continue
        n = int(f[:-4])
        t = SIN.sub('', open(os.path.join(SC, f), encoding='utf-8').read())
        if not any(re.search(rx, t) for rx in prerx + [EXTRA[1][1]]):
            continue
        meta, blocos = C.ler_tei(n)
        for (cap, ib), nomes in blocos_achados(blocos).items():
            for nome in nomes:
                achados[(cap, n)].append((ib, nome))
        if any(k[1] == n for k in achados):
            meta_de[n], blocos_de[n] = meta, blocos
    print(len(meta_de), 'textos com algum dos nomes')
    for (cap, n), l in sorted(achados.items()):
        print(f"  2 Mc {cap:2d}  {n:>4} {meta_de[n]['autor'][:25]:25} {meta_de[n]['titulo'][:55]:55} {len(l)} blocos {sorted(set(x for _, x in l))}")
    return achados, meta_de, blocos_de


def gravar(achados, meta_de, blocos_de):
    ARQS, CAPS_ = [], set()
    for (cap, n), l in sorted(achados.items()):
        meta, blocos = meta_de[n], blocos_de[n]
        fora = bool(re.search(FORA, meta['autor']))
        ibs = sorted(set(ib for ib, _ in l))
        nomes = sorted(set(x for _, x in l))
        partes = []
        for ib in ibs[:40]:
            ctx = [j for j in (ib - 1, ib, ib + 1) if 0 <= j < len(blocos)]
            corpo = '\n'.join(('► ' if j == ib else '  ') + blocos[j][2] for j in ctx)
            partes.append(f"**[bloco {ib}, pág. {blocos[ib][0] or '?'}, seção {blocos[ib][3] or '—'}; nome: " + ', '.join(sorted(set(x for i, x in l if i == ib))) + ']**\n\n' + corpo)
        arq = 'siriaco-' + slug(meta['autor'].split(' ')[0] + '-' + meta['titulo'].split(' - ')[0].split(':')[0])[:70] + '-2macabeus'
        campos = {'Autor': meta['autor'], 'Obra': re.sub(r'\s+', ' ', meta['titulo']), 'Passagem': f"2 Mc {cap} (blocos que nomeiam {', '.join(nomes)}; capítulo por nome, a conferir)",
                  'Edição': f"{meta['edicao'] or 'Digital Syriac Corpus'}; {meta['editor']} {meta['data']} (TEI CC BY 4.0; texto de base de domínio público)".replace('  ', ' '),
                  'Fonte': f'https://syriaccorpus.org/{n}',
                  'Cobre': f'{len(ibs)} bloco(s) do texto siríaco que nomeiam {", ".join(nomes)}' + (f' (mostrados os 40 primeiros)' if len(ibs) > 40 else '') + ', com um bloco de contexto antes e depois (► = bloco do achado)',
                  'Oriental': 'sim', 'Língua': 'syr'}
        nota = ('Achado por máquina, só pelo NOME (o texto siríaco de II Macabeus não está em mãos para achar citações). Os «Macabeus» siríacos são em geral os sete irmãos e Eleazar de 2 Mc 6-7, não II Macabeus; Matatias e Antíoco podem ser outros homônimos. Siríaco sem tradução: '
                'ver a tradução da edição no corpus.')
        uso = 'só pista (autor fora da comunhão com Roma; não vai ao site)' if fora else None
        J.gravar(cap, arq, f"{meta['autor']}, {re.sub(chr(10), ' ', meta['titulo'])[:90]}", campos, '\n\n'.join(partes), nota, uso=uso)
        ARQS.append(f'{cap:03d}/base/{arq}.md'); CAPS_.add(cap)
    J.pista(7, 'ori-siriaco', 'Afraates, Demonstração 5 (Das guerras: «os filhos de Shmuni», Eleazar e Nicanor?) e Demonstrações 13 e 21 (os Macabeus; Daniel e os mártires): ver os arquivos acima, se achados; Efrém (Hinos contra as heresias, Comentário a Daniel) e Jacó de Sarug, Homilias sobre os Macabeus (há homilia «sobre os mártires Macabeus» atribuída a Jacó de Sarug e a Efrém, em edição de Bedjan; não consta do Digital Syriac Corpus): só pista (indicação de memória, a conferir).')
    J.pista(7, 'ori-siriaco', 'Tradição siríaca da mãe dos sete: Shmuni (também Shmuni-Hannah), com festa dos Macabeus em 1.º de agosto e na liturgia siríaca; Atos dos Macabeus em siríaco (Martírio de Shmuni e seus filhos): fora do corpus; autores fora da comunhão com Roma (Dionísio bar Salibi, Bar Hebreu, Moisés bar Kefa, Timóteo II) e a Crônica de Zuqnin: só pista (indicação de memória, a conferir).')
    J.pista(12, 'ori-siriaco', 'Jacó de Sarug, Sobre a memória dos defuntos (texto 361, nomeia os Macabeus) e Timóteo II, Sobre os ritos fúnebres (546): oração pelos mortos (2 Mc 12,43-46); o segundo é fora da comunhão, só pista.')
    J.pista(1, 'ori-siriaco', 'Peshitta de 2 Macabeus: o livro só existe em siríaco por tradução tardia do grego (Códice Ambrosiano) e em parte do cânon siríaco; texto bíblico, não comentário: fora da pré-pesquisa. Dionísio bar Salibi sobre Dn 8 e 11 (Antíoco): só pista.')
    J.gravar_extras('ori-siriaco')
    J.finalizar()
    G.registrar('2mc-ori-siriaco', 'Digital Syriac Corpus por NOME (Macabeus, Shmuni, Eleazar com contexto, Nicanor, Heliodoro, Razis); sem Peshitta de II Macabeus para citações; fora da comunhão com «Uso: só pista»', sorted(CAPS_), ARQS,
                'busca por nome apenas (nada de citação), muito falso positivo possível')


if __name__ == '__main__':
    a, m, b = main()
    if len(sys.argv) > 1 and sys.argv[1] == 'gravar':
        gravar(a, m, b)
