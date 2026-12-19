"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Marcos, Lucas, João): lectios que nomeiam Neemias ou Sanaballat, por capítulo de Neemias. Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/ (latim; reaproveita as páginas do cache de Esdras/II Reis/I Reis e tenta baixar cjo02, cmt02 e clc02..., onde Jo 2,20 («quarenta e seis anos») e a genealogia citam Zorobabel e Esdras (pouco provável para Neemias)).
Cada lectio começa em «[N] Catena in Lc., cap. 3 l. 8»; corte: a lectio inteira (trata também de outros versículos). Atribuição de capítulo por nome (APROXIMADO): Neemias→2 (a reconstrução das muralhas); Sanaballat→4.
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início. Só as páginas que o Corpus Thomisticum lista e existem.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C

G = 'mod-catena'
U = 'https://www.corpusthomisticum.org/{}.html'
MARCA = re.compile(r'\[\d+\] Catena in (?:Mt|Mc|Lc|Io)\., cap\. (\d+) l\. (\d+)')
SIGLA = {'cmt': ('Mt', 'Matthaeum'), 'cmc': ('Mc', 'Marcum'), 'clc': ('Lc', 'Lucam'), 'cjo': ('Io', 'Ioannem')}
_T = {}


def texto(n):
    if n in _T:
        return _T[n]
    p = C.baixar(U.format(n), f'modernos/santos/{n}.html', minimo=20000)
    h = open(p, encoding='latin-1').read()
    h = re.sub(r'(?is)<script.*?</script>', '', h)
    h = re.sub(r'</?(I|B)>', '', h, flags=re.I)
    h = re.sub(r'(?i)<br\s*/?>|</p>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    _T[n] = re.sub(r'[ \t]+', ' ', t)
    return _T[n]


def lectio(pg, cap, l):
    t = texto(pg)
    ms = list(MARCA.finditer(t))
    for k, m in enumerate(ms):
        if m.group(1) == str(cap) and m.group(2) == str(l):
            e = ms[k + 1].start() if k + 1 < len(ms) else len(t)
            return t[m.start():e].strip()
    raise KeyError((pg, cap, l))


G = 'mod-catena'
PAGINAS = ['cmt01', 'cmt03', 'cmt05', 'cmt10', 'cmt11', 'cmt13', 'cmt17', 'cmt21', 'cmt26', 'clc03', 'clc04', 'clc09', 'clc012', 'clc14', 'clc19', 'clc22', 'cjo01', 'cjo05', 'cjo12', 'cmc01', 'cmc14',
           'cjo02']  # cjo04, cmt02, cmt23, clc02, clc13, clc21 não existem no Corpus Thomisticum (404)
NOMES = [(2, r'\bNehemi\w+|\bNeemi\w+'), (4, r'Sanaballat\w*')]
ASSOC = {1: [1], 2: [2], 3: [3, 5], 5: [5], 6: [6], 7: [7]}


def lectios(pg):
    t = texto(pg)
    ms = list(MARCA.finditer(t))
    for k, m in enumerate(ms):
        e = ms[k + 1].start() if k + 1 < len(ms) else len(t)
        yield m.group(1), m.group(2), t[m.start():e].strip()


def main():
    por = {}
    for pg in PAGINAS:
        try:
            for c, l, tx in lectios(pg):
                achou = []
                for cap, rx in NOMES:
                    m = re.search(rx, tx)
                    if m and cap not in achou:
                        achou.append(cap)
                if not achou:
                    continue
                nomes = sorted({m.group(0) for rx in (r'\bNehemi\w+|\bNeemi\w+', r'Sanaballat\w*') for m in re.finditer(rx, tx)})
                caps = []
                if re.search(r'\bNehemi\w+|\bNeemi\w+', tx):
                    caps.append(2)
                if re.search(r'Sanaballat\w*', tx):
                    caps.append(4)
                for cap in dict.fromkeys(caps):
                    por.setdefault(cap, []).append((pg, c, l, nomes, tx))
        except Exception as e:  # noqa
            print('  página indisponível', pg, str(e)[:80])
    n = 0
    for cap in C.CAPS:
        itens = por.get(cap)
        if not itens:
            C.ausente(cap, G, f'Catena aurea: nenhuma lectio das páginas disponíveis nomeia as pessoas de Ne {cap} (Ciro, Zorobabel, Ageu, Dario, Esdras, Artaxerxes).')
            continue
        partes = []
        for pg, c, l, nomes, tx in itens:
            s, nome = SIGLA[pg[:3]]
            partes.append(f'**[Catena aurea in {nome}, cap. {c} l. {l}; nomes: {", ".join(nomes)}; URL {U.format(pg)}]**\n\n' + tx)
        C.gravar(cap, 'tomas-catena-aurea', f'Santo Tomás de Aquino, Catena aurea: lectios que nomeiam pessoas de Ne {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Agostinho, Ambrósio, Crisóstomo, Jerônimo, Beda, Glosa…)',
                  'Obra': 'Catena aurea (in Matthaeum, Marcum, Lucam, Ioannem)',
                  'Passagem': f'Ne {cap}: ' + '; '.join(f'{SIGLA[pg[:3]][0]} {c} l. {l}' for pg, c, l, nm, tx in itens),
                  'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
                  'Fonte': ', '.join(sorted({U.format(pg) for pg, *_ in itens})),
                  'Cobre': f'Ne {cap}: lectios inteiras, achadas por NOME (APROXIMADO; a ligação a este capítulo, e não a outro de Esdras, deve ser conferida); trazem também outros versículos do Evangelho',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Achado por nome (Neemias, Sanaballat): pode ser menção de passagem, sem tratar de Neemias; cada fala é de um Padre citado no início.')
        n += 1
        print(f'Ne {cap}: {len(itens)} lectio(s)')
    C.gravar_extras(G)
    C.finalizar()
    import _neemias_mod_passagens as P
    P.registrar(G, 'Catena aurea (Tomás)', [c for c in C.CAPS if por.get(c)], f'{n} arquivos; achado por nome, APROXIMADO; Corpus Thomisticum só lista algumas páginas')


if __name__ == '__main__':
    main()
