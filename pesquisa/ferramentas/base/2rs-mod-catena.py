"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Marcos, Lucas, João): lectios que comentam o que II Reis narra. Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/ (latim; cache em cache/2reis/modernos/santos/, reaproveitando o de I Reis). Cada lectio começa em «[N] Catena in Lc., cap. 4 l. 5»; corte: a lectio inteira
(trata também de outros versículos). Atribuição (achada varrendo as lectios das páginas em cache por Naaman, Eliseu, Giezi, pellicea, Accaron, Ioram…):
  - 2 Rs 1: Mt 3 l. 2 e Mc 1 l. 3 (João com «cinto de couro», como Elias: 2 Rs 1,8), Lc 9 l. 11 (Lc 9,54, o fogo do céu: 2 Rs 1,10-12), Lc 11 l. 4 e Mt 12 l. 4 (Beelzebub, deus de Acaron);
  - 2 Rs 2: Mc 4 l. 5 (Eliseu e o Jordão: 2,14); pistas: a Transfiguração (Mt 17 l. 1 e 3), Mt 11 l. 5, Lc 1 l. 5 e Jo 1 l. 19 (João e Elias);
  - 2 Rs 4: Jo 6 l. 1 (Jo 6,9: os pães de cevada de Eliseu, 4,42-44), Lc 7 l. 2 (a viúva de Naim: Eliseu e o filho da sunamita), Lc 4 l. 1 (Eliseu e as ervas silvestres, 4,38-41);
  - 2 Rs 5: Lc 4 l. 5 (Lc 4,27: Naamã), Mt 8 l. 1 e Mt 9 l. 4 (o leproso e Naamã), Mc 1 l. 13 (Giezi e a lepra);
  - 2 Rs 8, 11, 12, 14: Mt 1 l. 5 (os três reis que Mateus omite: Ocozias, Joás, Amasias; Atalia, Jorão); pistas em 15, 16, 18, 21, 22, 24 (Ozias, Acaz, Ezequias, Manassés, Josias, Jeconias).
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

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


# (capítulo de 2 Rs, página, cap. do evangelho, lectio, versículo do Evangelho, assunto)
PLANO = [
    (1, 'cmt03', 3, 2, 'Mt 3,4', 'João batizava vestido de pelos de camelo e cinto de couro (como Elias: 2 Rs 1,8)'),
    (1, 'cmc01', 1, 3, 'Mc 1,6', 'João, a veste de pelos e o cinto de couro (2 Rs 1,8)'),
    (1, 'clc09', 9, 11, 'Lc 9,54', '«queres que mandemos descer fogo do céu?» (2 Rs 1,10-12)'),
    (1, 'clc09', 11, 4, 'Lc 11,15', 'Beelzebub, o «príncipe dos demônios» (deus de Acaron: 2 Rs 1,2)'),
    (1, 'cmt11', 12, 4, 'Mt 12,24', 'Beelzebub, o «príncipe dos demônios» (deus de Acaron: 2 Rs 1,2)'),
    (2, 'cmc01', 4, 5, 'Mc 4,35-41', 'o Senhor aplaca o mar sem báculo nem oração, ao contrário de Eliseu no Jordão (2 Rs 2,14)'),
    (4, 'cjo05', 6, 1, 'Jo 6,9', 'os cinco pães de cevada: o sinal de Eliseu, que alimentou cem homens com vinte pães (2 Rs 4,42-44)'),
    (4, 'clc04', 7, 2, 'Lc 7,11-17', 'o filho da viúva de Naim: Elias e Eliseu, que se estendeu sobre o morto (2 Rs 4,34)'),
    (4, 'clc04', 4, 1, 'Lc 4,1-2', 'o jejum de Cristo; Elias e os corvos, Eliseu e as ervas silvestres (2 Rs 4,38-41)'),
    (5, 'clc04', 4, 5, 'Lc 4,25-27', 'Elias e a viúva de Sarepta, Eliseu e Naamã, o sírio'),
    (5, 'cmt05', 8, 1, 'Mt 8,1-4', 'o leproso purificado: Naamã e Eliseu'),
    (5, 'cmt05', 9, 4, 'Mt 9,18', 'o chefe da sinagoga pede que Jesus imponha a mão: Naamã também esperava isso do profeta'),
    (5, 'cmc01', 1, 13, 'Mc 1,40-45', 'o leproso: «Giezi, seguindo a avareza, é coberto de lepra» (2 Rs 5,27)'),
    (8, 'cmt01', 1, 5, 'Mt 1,8', 'Jorão gerou Ozias: os três reis omitidos (Ocozias, Joás, Amasias), Atalia, a descendência de Acab'),
    (11, 'cmt01', 1, 5, 'Mt 1,8', 'os três reis omitidos; Atalia (2 Rs 11) e o castigo até a quarta geração'),
    (12, 'cmt01', 1, 5, 'Mt 1,8', 'Joás entre os três reis omitidos por Mateus'),
    (14, 'cmt01', 1, 5, 'Mt 1,8', 'Amasias entre os três reis omitidos por Mateus'),
]
PISTAS = [
    (2, 'Catena aurea in Matthaeum, cap. 17 l. 1 e l. 3 (a Transfiguração; «Elias já veio»: a assunção de Elias, 2 Rs 2,11)', 'cmt17'),
    (2, 'Catena aurea in Matthaeum, cap. 11 l. 5 (Mt 11,14: João é o Elias que há de vir)', 'cmt11'),
    (2, 'Catena aurea in Lucam, cap. 1 l. 5 (Lc 1,17: «no espírito e no poder de Elias»; o duplo espírito de Eliseu)', 'clc012'),
    (2, 'Catena aurea in Ioannem, cap. 1 l. 19 (Jo 1,21: «Tu és Elias?»)', 'cjo01'),
    (15, 'Catena aurea in Matthaeum, cap. 1 l. 5 (Mt 1,8-9: Ozias/Azarias leproso) e in Lucam, cap. 3 l. 1 (Ozias, Joatão, Acaz)', 'cmt01'),
    (16, 'Catena aurea in Matthaeum, cap. 1 l. 5 e l. 13 (Mt 1,9: Acaz) e in Lucam, cap. 3 l. 1', 'cmt01'),
    (18, 'Catena aurea in Matthaeum, cap. 1 l. 5 e l. 13 (Mt 1,9-10: Ezequias)', 'cmt01'),
    (21, 'Catena aurea in Matthaeum, cap. 1 l. 5 (Mt 1,10: Manassés, Amon)', 'cmt01'),
    (22, 'Catena aurea in Matthaeum, cap. 1 l. 5 (Mt 1,10-11: Josias)', 'cmt01'),
    (24, 'Catena aurea in Matthaeum, cap. 1 l. 5 (Mt 1,11: Jeconias e o cativeiro da Babilônia)', 'cmt01'),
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
        C.gravar(cap, 'tomas-catena-aurea', f'Santo Tomás de Aquino, Catena aurea: lectios que comentam 2 Rs {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Agostinho, Ambrósio, Crisóstomo, Jerônimo, Beda, Glosa…)',
                  'Obra': 'Catena aurea (in Matthaeum, Marcum, Lucam)',
                  'Passagem': f'2 Rs {cap}: ' + '; '.join(f'{ref} (cap. {c} l. {l})' for pg, c, l, ref, a in itens),
                  'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
                  'Fonte': ', '.join(sorted({U.format(pg) for pg, *_ in itens})),
                  'Cobre': f'2 Rs {cap}: as lectios inteiras (trazem também outros versículos do Evangelho); só uma parte comenta Salomão ou Elias',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Cada fala é de um Padre citado no início: a atribuição é a da Catena. O Evangelho cita o AT em passagem lateral; a ligação com 2 Rs é por Elias, Eliseu, Naamã, Giezi e os reis da genealogia.')
        print(f'2 Rs {cap}: {len(itens)} lectio(s)')
    for cap, txt, pg in PISTAS:
        C.pista(cap, G, f'{txt} — {U.format(pg)}')
    for cap in C.CAPS:
        if cap not in por:
            C.ausente(cap, G, f'Catena aurea: nenhuma lectio de Mt, Mc, Lc ou Jo cita diretamente 2 Rs {cap}.')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
