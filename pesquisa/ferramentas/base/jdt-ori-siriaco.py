"""Digital Syriac Corpus: onde os autores siríacos nomeiam Judite (ܝܗܘܕܝܬ), Holofernes ou Aquior, por NOME (a Peshitta de Judite não está no ETCBC; busca só por nome). Passo de BUSCA e gravação.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jdt-ori-siriaco.py gravar

Fonte: o clone do Digital Syriac Corpus (TEI CC BY 4.0; base de domínio público) em cache/2samuel/orientais/sc (reaproveitado). Capítulo por nome: Judite 8 (menção geral; conferir), Holofernes 13, Aquior 5. Afraates e Efrém entram se nomearem Judite;
autores fora da comunhão com Roma: arquivo com «Uso: só pista». Muito falso positivo possível (ܝܗܘܕܝܬ também é «judaica»).
"""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as J
import ori_siriaco_comum as C
import _judite_gregos as G

SC = os.path.join(J.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
C.SC = SC
FORA = r'Joseph Hazzaya|Ishoʿyahb|Abraham of Nathpar|Barlaha|Narsai|Philoxenos|Dionysius bar|Salibi|Isho|Koni|Timothy II|Isaac of Nineveh|Jacob of Edessa|Moshe bar Kepha|Gregorius bar Hebraeus|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Anton of Tagrit|Moses bar Kepha|Bar Hebraeus|John of Dalyatha|Sahdona|Martyrius|Babai|Mar Aba|Ishodad|Theodore bar|Michael'
NOMES = [('Judite', r'(?<![\u0710-\u072f])ܝܗܘܕܝܬ(?![\u0710-\u072f])', 8), ('Holofernes', r'ܐܠܘܦܪܢܣ|ܗܠܘܦܪܢܣ|ܐܘܠܘܦܪܢܝܣ|ܗܘܠܘܦܪܢܝܣ|ܐܠܘܦܪܢܝܣ', 13), ('Aquior', r'ܐܚܝܐܘܪ|ܐܟܝܐܘܪ|ܐܟܝܘܪ', 5)]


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
        print(f"  Jdt {cap:2d}  {n:>4} {meta_de[n]['autor'][:25]:25} {meta_de[n]['titulo'][:55]:55} {len(l)} blocos {sorted(set(x for _, x in l))}")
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
        arq = 'siriaco-' + slug(meta['autor'].split(' ')[0] + '-' + meta['titulo'].split(' - ')[0].split(':')[0])[:70] + '-judite'
        campos = {'Autor': meta['autor'], 'Obra': re.sub(r'\s+', ' ', meta['titulo']), 'Passagem': f"Jdt {cap} (blocos que nomeiam {', '.join(nomes)}; capítulo por nome, a conferir)",
                  'Edição': f"{meta['edicao'] or 'Digital Syriac Corpus'}; {meta['editor']} {meta['data']} (TEI CC BY 4.0; texto de base de domínio público)".replace('  ', ' '),
                  'Fonte': f'https://syriaccorpus.org/{n}',
                  'Cobre': f'{len(ibs)} bloco(s) do texto siríaco que nomeiam {", ".join(nomes)}' + (f' (mostrados os 40 primeiros)' if len(ibs) > 40 else '') + ', com um bloco de contexto antes e depois (► = bloco do achado)',
                  'Oriental': 'sim', 'Língua': 'syr'}
        nota = ('Achado por máquina, só pelo NOME (o texto siríaco de Judite não está em mãos para achar citações). O nome pode ser de outra pessoa (ܝܗܘܕܝܬ = «judaica», outra Judite). Siríaco sem tradução: '
                'ver a tradução da edição no corpus.')
        uso = 'só pista (autor fora da comunhão com Roma; não vai ao site)' if fora else None
        J.gravar(cap, arq, f"{meta['autor']}, {re.sub(chr(10), ' ', meta['titulo'])[:90]}", campos, '\n\n'.join(partes), nota, uso=uso)
        ARQS.append(f'{cap:03d}/base/{arq}.md'); CAPS_.add(cap)
    J.pista(8, 'ori-siriaco', 'Afraates, Demonstrações, e Efrém, Hinos e Comentários: Judite como a mulher que livra o povo (nome em siríaco ܝܗܘܕܝܬ): só se achado acima; a Peshitta de Judite (Urmia 1852; Ceriani, Mosul) não está no corpus em uso (indicação de memória, a conferir).')
    J.pista(13, 'ori-siriaco', 'Holofernes decapitado (Jdt 13): Jacó de Serugue (homilias sobre mulheres do AT), Efrém: só se o nome for achado acima (indicação de memória, a conferir).')
    J.pista(1, 'ori-siriaco', 'Peshitta de Judite (tradução do grego, séc. IV; edição de Ceriani, Codex Ambrosianus) e o Targum aramaico/hebraico medieval (Midrash de Judite): fora da pré-pesquisa (texto bíblico, não comentário): pista (indicação de memória, a conferir).')
    J.gravar_extras('ori-siriaco')
    J.finalizar()
    G.registrar('jdt-ori-siriaco', 'Digital Syriac Corpus por NOME (Judite, Holofernes, Aquior); sem Peshitta de Judite para citações; fora da comunhão com «Uso: só pista»', sorted(CAPS_), ARQS,
                'busca por nome apenas (nada de citação), muito falso positivo possível')


if __name__ == '__main__':
    a, m, b = main()
    if len(sys.argv) > 1 and sys.argv[1] == 'gravar':
        gravar(a, m, b)
