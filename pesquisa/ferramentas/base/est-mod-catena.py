"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Marcos, Lucas, João): lectios que nomeiam Ester (Ester, Mardoqueu, Amã, Assuero), por capítulo de Ester. Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/ (latim; reaproveita as páginas do cache dos outros livros e tenta baixar as demais que o Corpus Thomisticum tem).
Cada lectio começa em «[N] Catena in Lc., cap. 3 l. 8»; corte: a lectio inteira (trata também de outros versículos). Atribuição de capítulo por nome (APROXIMADO): as REGRAS de _ester_mod_passagens
(palavra distintiva por capítulo); o nome sozinho vai ao cap. 1 (REGRAS põe Esther no 2, Amã no 3).
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início. Só as páginas que o Corpus Thomisticum lista e existem.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
import _ester_mod_passagens as PM

FALTAM = []
G = 'mod-catena'
U = 'https://www.corpusthomisticum.org/{}.html'
MARCA = re.compile(r'\[\d+\] Catena in (?:Mt|Mc|Lc|Io)\., cap\. (\d+) l\. (\d+)')
SIGLA = {'cmt': ('Mt', 'Matthaeum'), 'cmc': ('Mc', 'Marcum'), 'clc': ('Lc', 'Lucam'), 'cjo': ('Io', 'Ioannem')}
_T = {}


def texto(n):
    if n in _T:
        return _T[n]
    p = C.baixar(U.format(n), f'modernos/santos/{n}.html', minimo=20000, tentativas=1)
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
PAGINAS = ([f'cmt{n:02d}' for n in range(1, 29)] + [f'cmc{n:02d}' for n in range(1, 17)] + [f'clc{n:02d}' for n in range(1, 25)] + ['clc012'] + [f'cjo{n:02d}' for n in range(1, 22)])
# páginas que o Corpus Thomisticum não tem dão 404 e entram como «página indisponível» (impresso no fim)
NOMES = [(1, r'\bEsther\b|\bHester\b|\bMardoch\w+|\bAssuer\w+|\bVasthi\b|\bAman\b|Artaxerx\w+')]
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
                nomes = sorted({m.group(0) for m in re.finditer(NOMES[0][1], tx)})
                caps = []
                for c2, rx2 in PM.REGRAS:
                    if re.search(rx2, tx):
                        caps.append(c2)
                        break
                if not caps:
                    caps.append(1)
                for cap in dict.fromkeys(caps):
                    por.setdefault(cap, []).append((pg, c, l, nomes, tx))
        except Exception as e:  # noqa
            print('  página indisponível', pg, str(e)[:80]); FALTAM.append(pg)
    n = 0
    for cap in C.CAPS:
        itens = por.get(cap)
        if not itens:
            C.ausente(cap, G, f'Catena aurea: nenhuma lectio das páginas disponíveis nomeia as pessoas de Est {cap} (Ester, Mardoqueu, Amã, Assuero).')
            continue
        partes = []
        for pg, c, l, nomes, tx in itens:
            s, nome = SIGLA[pg[:3]]
            partes.append(f'**[Catena aurea in {nome}, cap. {c} l. {l}; nomes: {", ".join(nomes)}; URL {U.format(pg)}]**\n\n' + tx)
        C.gravar(cap, 'tomas-catena-aurea', f'Santo Tomás de Aquino, Catena aurea: lectios que nomeiam pessoas de Est {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Agostinho, Ambrósio, Crisóstomo, Jerônimo, Beda, Glosa…)',
                  'Obra': 'Catena aurea (in Matthaeum, Marcum, Lucam, Ioannem)',
                  'Passagem': f'Est {cap}: ' + '; '.join(f'{SIGLA[pg[:3]][0]} {c} l. {l}' for pg, c, l, nm, tx in itens),
                  'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
                  'Fonte': ', '.join(sorted({U.format(pg) for pg, *_ in itens})),
                  'Cobre': f'Est {cap}: lectios inteiras, achadas por NOME (APROXIMADO; a ligação a este capítulo, deve ser conferida); trazem também outros versículos do Evangelho',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Achado por nome (Ester, Mardoqueu, Amã, Assuero): pode ser menção de passagem, sem tratar de Ester; cada fala é de um Padre citado no início.')
        n += 1
        print(f'Est {cap}: {len(itens)} lectio(s)')
    C.gravar_extras(G)
    C.finalizar()
    import _ester_mod_passagens as P
    P.registrar(G, 'Catena aurea (Tomás)', [c for c in C.CAPS if por.get(c)], f'{n} arquivos; achado por nome, APROXIMADO; páginas sem texto no Corpus Thomisticum: ' + (', '.join(FALTAM) or 'nenhuma'))


if __name__ == '__main__':
    main()
