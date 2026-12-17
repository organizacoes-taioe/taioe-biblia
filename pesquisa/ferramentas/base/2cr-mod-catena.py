"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Lucas): lectios que comentam o que II Crônicas narra, a rainha de Sabá (9), os reis omitidos por Mateus (22–26, 33–34, 36) e Zacarias (24). Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/ (latim; cache em cache/2cronicas/modernos/santos/, reaproveitando os de II Reis e I Reis). Cada lectio começa em «[N] Catena in Lc., cap. 3 l. 8»; corte: a lectio inteira (trata também de outros versículos). Atribuição: ver PLANO abaixo (rainha de Sabá, os reis omitidos em Mt 1,8-9, Zacarias em Mt 23,35 e Lc 11,51, Jeconias).
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início. Páginas só as que o Corpus Thomisticum lista (Mt 1, 3, 5, 10, 11, 13, 17, 21, 26; Lc 3, 4, 9, 11-12, 14, 19, 22).
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C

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


# (capítulo de 2 Cr, página, cap. do evangelho, lectio, versículo do Evangelho, assunto)
PLANO = [
    (9, 'cmt11', 12, 13, 'Mt 12,42', 'a rainha do Sul (Sabá) vem ouvir a sabedoria de Salomão (2 Cr 9,1-12); a lectio cita «Paralipomenon»'),
    (22, 'cmt01', 1, 5, 'Mt 1,8', 'os três reis omitidos por Mateus (Ocozias, Joás, Amasias: 2 Cr 22–25) e Atalia'),
    (24, 'cmt01', 1, 5, 'Mt 1,8', 'os três reis omitidos por Mateus: Joás (2 Cr 24)'),
    (24, 'cmt21', 23, 11, 'Mt 23,35', 'Zacarias morto entre o templo e o altar (2 Cr 24,20-22): quem é, filho de Baraquias ou de Joiada'),
    (24, 'clc09', 11, 12, 'Lc 11,51', 'o sangue de Zacarias, no mesmo passo em Lucas (2 Cr 24,20-22)'),
    (25, 'cmt01', 1, 5, 'Mt 1,8', 'os três reis omitidos por Mateus: Amasias (2 Cr 25)'),
    (26, 'cmt01', 1, 5, 'Mt 1,8-9', 'Ozias na linhagem de Mateus (2 Cr 26)'),
    (33, 'cmt01', 1, 5, 'Mt 1,10', 'Manassés, Amon e Josias na linhagem de Mateus (2 Cr 33–35)'),
    (34, 'cmt01', 1, 5, 'Mt 1,10', 'Josias na linhagem de Mateus (2 Cr 34–35)'),
    (36, 'cmt01', 1, 6, 'Mt 1,11-12', 'Jeconias e o exílio da Babilônia (2 Cr 36,1-10); a lectio cita «Paralipomenon»'),
]
PISTAS = [
    (28, 'Catena aurea in Matthaeum, cap. 10 l. 10 (Geena: «o livro dos Reis e o dos Paralipômenos» sobre o vale de Hinom; é 2 Cr 28,3 e 33,6): cita o livro pelo nome, mas só toca 2 Crônicas de passagem', 'cmt10'),
    (33, 'Catena aurea in Matthaeum, cap. 10 l. 10 (Geena, vale de Hinom: 2 Cr 28,3 e 33,6; o sacrifício dos filhos de Manassés)', 'cmt10'),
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
        C.gravar(cap, 'tomas-catena-aurea', f'Santo Tomás de Aquino, Catena aurea: lectios que comentam 2 Cr {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Agostinho, Ambrósio, Crisóstomo, Jerônimo, Beda, Glosa…)',
                  'Obra': 'Catena aurea (in Matthaeum, Lucam)',
                  'Passagem': f'2 Cr {cap}: ' + '; '.join(f'{ref} (cap. {c} l. {l})' for pg, c, l, ref, a in itens),
                  'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
                  'Fonte': ', '.join(sorted({U.format(pg) for pg, *_ in itens})),
                  'Cobre': f'2 Cr {cap}: as lectios inteiras (trazem também outros versículos do Evangelho); só uma parte comenta os nomes de Crônicas',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Cada fala é de um Padre citado no início: a atribuição é a da Catena. A ligação é pelos nomes e pelo passo (Zacarias, Joás, Jeconias, a rainha de Sabá); a lectio traz também outros versículos do Evangelho. Mt 23,35 («filho de Baraquias») é o ponto clássico: 2 Cr 24,20-22 (Zacarias filho de Joiada).')
        print(f'2 Cr {cap}: {len(itens)} lectio(s)')
    for cap, txt, pg in PISTAS:
        C.pista(cap, G, f'{txt} — {U.format(pg)}')
    for cap in C.CAPS:
        if cap not in por:
            C.ausente(cap, G, f'Catena aurea: nenhuma lectio de Mt, Mc, Lc ou Jo cita diretamente 2 Cr {cap}.')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
