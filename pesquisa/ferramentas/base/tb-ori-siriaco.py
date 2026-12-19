"""Digital Syriac Corpus: onde os autores siríacos nomeiam Tobias, Tobit, Rafael, Asmodeu ou Aiacar (Aḥiqar), por NOME (a Peshitta de Tobias não está no ETCBC; o livro não tem texto siríaco de base aqui). Passo de BUSCA e gravação.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-ori-siriaco.py

Fonte: o clone do Digital Syriac Corpus (https://github.com/srophe/syriac-corpus; TEI CC BY 4.0; texto de base de domínio público) é o de cache/2samuel/orientais/sc (reaproveitado). Procura as formas ܛܘܒܝܐ/ܛܘܒܝܬ (Tobias/Tobit),
ܪܦܐܝܠ (Rafael), ܐܣܡܘܕܝ/ܐܫܡܕܝ/ܐܫܡܕܐܝ (Asmodeu), ܐܚܝܩܪ/ܐܚܝܟܪ (Aiacar) em todos os textos do corpus, com o bloco de contexto antes e depois. Capítulo por nome: Rafael 12, Asmodeu 3, Aiacar 14,
Tobit/Tobias 1 (menção geral; conferir). Autores fora da comunhão com Roma (Narsai, Filoxeno, Isaac de Nínive, Isho`dad, bar Koni, Moisés bar Kepha, Jacó de Edessa, bar Hebreu…): arquivo com «Uso: só pista».
"""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as J
import ori_siriaco_comum as C
import _tobias_gregos as G

SC = os.path.join(J.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
C.SC = SC
FORA = r'Joseph Hazzaya|Ishoʿyahb|Abraham of Nathpar|Barlaha|Narsai|Philoxenos|Dionysius bar|Salibi|Isho|Koni|Timothy II|Isaac of Nineveh|Jacob of Edessa|Moshe bar Kepha|Gregorius bar Hebraeus|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Anton of Tagrit|Moses bar Kepha|Bar Hebraeus|John of Dalyatha|Sahdona|Martyrius|Babai|Mar Aba|Ishodad|Theodore bar|Michael'
NOMES = [('Tobias/Tobit', r'ܛܘܒܝܐ|ܛܘܒܝܬ|ܛܘܒܝܘ', 1), ('Rafael', r'ܪܦܐܝܠ|ܪܦܐܠ', 12), ('Asmodeu', r'ܐܣܡܘܕܝ|ܐܫܡܕܝ|ܐܫܡܕܐܝ|ܐܣܡܕܝ', 3), ('Aiacar/Aḥiqar', r'ܐܚܝܩܪ|ܐܚܝܟܪ|ܐܚܝܩܪ', 14)]
AUT_FALSO = re.compile(r'Ahiqar|Ahikar')


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def main():
    achados = collections.defaultdict(list)  # (cap, n) -> [(ib, nomes)]
    meta_de, blocos_de = {}, {}
    for f in sorted(os.listdir(SC), key=lambda x: int(x[:-4]) if x[:-4].isdigit() else 0):
        if not f.endswith('.xml'):
            continue
        n = int(f[:-4])
        t = open(os.path.join(SC, f), encoding='utf-8').read()
        if not any(re.search(rx, t) for _, rx, _ in NOMES):
            continue
        meta, blocos = C.ler_tei(n)
        meta_de[n], blocos_de[n] = meta, blocos
        for ib, (pg, tipo, tx, sec) in enumerate(blocos):
            for nome, rx, cap in NOMES:
                if re.search(rx, tx):
                    achados[(cap, n)].append((ib, nome))
    print(len(meta_de), 'textos com algum dos nomes')
    for (cap, n), l in sorted(achados.items()):
        print(f"  Tb {cap:2d}  {n:>4} {meta_de[n]['autor'][:25]:25} {meta_de[n]['titulo'][:55]:55} {len(l)} blocos {sorted(set(x for _, x in l))}")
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
        arq = 'siriaco-' + slug(meta['autor'].split(' ')[0] + '-' + meta['titulo'].split(' - ')[0].split(':')[0])[:70] + '-tobias'
        campos = {'Autor': meta['autor'], 'Obra': re.sub(r'\s+', ' ', meta['titulo']), 'Passagem': f"Tb {cap} (blocos que nomeiam {', '.join(nomes)}; capítulo por nome, a conferir)",
                  'Edição': f"{meta['edicao'] or 'Digital Syriac Corpus'}; {meta['editor']} {meta['data']} (TEI CC BY 4.0; texto de base de domínio público)".replace('  ', ' '),
                  'Fonte': f'https://syriaccorpus.org/{n}',
                  'Cobre': f'{len(ibs)} bloco(s) do texto siríaco que nomeiam {", ".join(nomes)}' + (f' (mostrados os 40 primeiros)' if len(ibs) > 40 else '') + ', com um bloco de contexto antes e depois (► = bloco do achado)',
                  'Oriental': 'sim', 'Língua': 'syr'}
        nota = ('Achado por máquina, só pelo NOME (o texto siríaco de Tobias não está em mãos para achar citações). O nome pode ser de outra pessoa (Tobias o amonita, outro Rafael) ou da lenda de Aiacar fora de Tobias. Siríaco sem tradução: '
                'ver a tradução da edição no corpus.')
        uso = 'só pista (autor fora da comunhão com Roma; não vai ao site)' if fora else None
        J.gravar(cap, arq, f"{meta['autor']}, {re.sub(chr(10), ' ', meta['titulo'])[:90]}", campos, '\n\n'.join(partes), nota, uso=uso)
        ARQS.append(f'{cap:03d}/base/{arq}.md'); CAPS_.add(cap)
    J.pista(2, 'ori-siriaco', 'Efrém, Hinos e Comentários, e Afraates, Demonstrações: Tobit (Tb 1,16-2,10) enterra os mortos e fica cego: só se o nome for achado acima; a Peshitta de Tobias (Mosul, Urmia 1852; o texto siríaco longo) não está no corpus em uso (indicação de memória, a conferir).')
    J.pista(4, 'ori-siriaco', 'Afraates, Demonstração 20 (sobre a esmola) e Efrém, Hinos (esmola e jejum), Isaac de Nínive, Discursos ascéticos (esmola; fora da comunhão): só pista (indicação de memória, a conferir).')
    J.pista(12, 'ori-siriaco', 'Rafael (Tb 12,15) e os sete anjos: Efrém, Hino sobre o Paraíso e os Hinos da Natividade; Narsai e Jacó de Serugue (homilias sobre os anjos): só se o nome Rafael for achado acima.')
    J.pista(1, 'ori-siriaco', 'A Peshitta de Tobias e o Targum aramaico de Tobit (Cairo e Qumran 4Q196-200): fora da pré-pesquisa (texto bíblico, não comentário); o Libro de Tobit em siríaco foi editado por Ceriani (Mosul 1882?) e Neubauer (The Book of Tobit, Oxford 1878, hebraico/aramaico/grego): domínio público no archive.org: pista (indicação de memória, a conferir).')
    J.gravar_extras('ori-siriaco')
    J.finalizar()
    G.registrar('tb-ori-siriaco', 'Digital Syriac Corpus por NOME (Tobias/Tobit, Rafael, Asmodeu, Aiacar; Raguel foi descartado: em siríaco é também o nome de Jetro/Reuel); sem Peshitta de Tobias para citações; fora da comunhão com «Uso: só pista»', sorted(CAPS_), ARQS,
                'busca por nome apenas (nada de citação), muito falso positivo possível')


if __name__ == '__main__':
    a, m, b = main()
    if len(sys.argv) > 1 and sys.argv[1] == 'gravar':
        gravar(a, m, b)
