"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Lucas): lectios que comentam o que I Crônicas narra, sobretudo as genealogias (1 Cr 1–3). Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/ (latim; cache em cache/1cronicas/modernos/santos/, reaproveitando os de II Reis e I Reis). Cada lectio começa em «[N] Catena in Lc., cap. 3 l. 8»; corte: a lectio inteira (trata também de outros versículos). Atribuição:
  - 1 Cr 1: Lc 3 l. 8 (a genealogia de Lucas, de Jesus a Adão e a Deus: 1 Cr 1,1-27) e Mt 1 l. 3 (de Abraão a Judá);
  - 1 Cr 2: Mt 1 l. 3 (Judá, Farés e Zara, Tamar, Esrom: 1 Cr 2,1-15) e Lc 3 l. 8;
  - 1 Cr 3: Mt 1 l. 4 (Davi, Salomão e Natã: 1 Cr 3,5-10), l. 5 (os três reis omitidos, 3,11-12), l. 6 (Jeconias, Salatiel e Zorobabel: 3,16-19), l. 8 (as três séries de quatorze) e Lc 3 l. 8 (Natã, Salatiel, Zorobabel);
  - 1 Cr 24: Lc 1 l. 2 («da classe de Abias», Lc 1,5 = 1 Cr 24,10).
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início. As lectios de Mt 10 l. 10 (Geena) e Mt 12 l. 13 (rainha de Sabá) citam «Paralipomenon» mas tratam de 2 Cr (28; 9): ficam como pista no cap. 1.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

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


# (capítulo de 1 Cr, página, cap. do evangelho, lectio, versículo do Evangelho, assunto)
PLANO = [
    (1, 'clc03', 3, 8, 'Lc 3,23-38', 'a genealogia de Lucas, de Jesus a Adão e a Deus (1 Cr 1,1-27: Adão a Abraão)'),
    (1, 'cmt01', 1, 3, 'Mt 1,2-3', 'de Abraão a Judá; Farés e Zara, Tamar (1 Cr 1,28-34; 2,3-4)'),
    (2, 'cmt01', 1, 3, 'Mt 1,3-6', 'Judá, Farés e Zara, Tamar, Esrom: a linhagem de Judá (1 Cr 2,1-15)'),
    (2, 'clc03', 3, 8, 'Lc 3,23-38', 'a genealogia de Lucas, em que passam Judá, Farés, Esrom e Davi (1 Cr 2,1-15)'),
    (3, 'cmt01', 1, 4, 'Mt 1,6', 'Davi gerou Salomão: Mateus por Salomão, Lucas por Natã (1 Cr 3,5)'),
    (3, 'cmt01', 1, 5, 'Mt 1,8-9', 'os três reis omitidos por Mateus; Jorão a Ozias (1 Cr 3,11-12)'),
    (3, 'cmt01', 1, 6, 'Mt 1,11-12', 'Jeconias, Salatiel e Zorobabel (1 Cr 3,16-19)'),
    (3, 'cmt01', 1, 8, 'Mt 1,17', 'as três séries de quatorze gerações'),
    (3, 'clc03', 3, 8, 'Lc 3,23-38', 'Natã, Salatiel e Zorobabel na genealogia de Lucas (1 Cr 3,5.17-19)'),
    (24, 'clc012', 1, 2, 'Lc 1,5', '«da classe de Abias» (1 Cr 24,10: a oitava classe sacerdotal)'),
]
PISTAS = [
    (1, 'Catena aurea in Matthaeum, cap. 10 l. 10 (Geena: «o livro dos Reis e o dos Paralipômenos» sobre o vale de Hinom; é 2 Cr 28,3; 33,6) e cap. 12 l. 13 (a rainha de Sabá: 2 Cr 9): citam o livro pelo nome, mas tratam de 2 Crônicas', 'cmt10'),
    (2, 'Catena aurea in Matthaeum, cap. 1 l. 2 (Mt 1,1: «livro da geração»; a genealogia de Jesus em Mateus e em Lucas)', 'cmt01'),
]


def main():
    por = {}
    for cap, pg, c, l, ref, assunto in PLANO:
        por.setdefault(cap, []).append((pg, c, l, ref, assunto))
    for cap, itens in sorted(por.items()):
        partes = []
        for pg, c, l, ref, assunto in itens:
            s, nome = SIGLA[pg[:3]]
            partes.append(f'**[Catena aurea in {nome}, cap. {c} l. {l}: {ref}, {assunto}; URL {U.format(pg)}]**\n\n' + lectio(pg, c, l))
        C.gravar(cap, 'tomas-catena-aurea', f'Santo Tomás de Aquino, Catena aurea: lectios que comentam 1 Cr {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Agostinho, Ambrósio, Crisóstomo, Jerônimo, Beda, Glosa…)',
                  'Obra': 'Catena aurea (in Matthaeum, Lucam)',
                  'Passagem': f'1 Cr {cap}: ' + '; '.join(f'{ref} (cap. {c} l. {l})' for pg, c, l, ref, a in itens),
                  'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
                  'Fonte': ', '.join(sorted({U.format(pg) for pg, *_ in itens})),
                  'Cobre': f'1 Cr {cap}: as lectios inteiras (trazem também outros versículos do Evangelho); só uma parte comenta os nomes de Crônicas',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Cada fala é de um Padre citado no início: a atribuição é a da Catena. O Evangelho repete as genealogias de 1 Cr 1–3; a ligação é pelos nomes (Judá, Farés, Davi, Natã, Salomão, Jeconias, Salatiel, Zorobabel). Mateus e Lucas diferem em Natã/Salomão e em Salatiel/Zorobabel: os Padres harmonizam.')
        print(f'1 Cr {cap}: {len(itens)} lectio(s)')
    for cap, txt, pg in PISTAS:
        C.pista(cap, G, f'{txt} — {U.format(pg)}')
    for cap in C.CAPS:
        if cap not in por:
            C.ausente(cap, G, f'Catena aurea: nenhuma lectio de Mt, Mc, Lc ou Jo cita diretamente 1 Cr {cap}.')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
