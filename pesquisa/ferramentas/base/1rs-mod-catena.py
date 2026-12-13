"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Marcos, Lucas, João): lectios que comentam o que I Reis narra. Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/ (páginas cmt05, cmt11, cmt17, cmc01, clc04, clc09, clc012, cjo01; latim; cache em cache/1reis/modernos/santos/).
Cada lectio começa em «[N] Catena in Lc., cap. 4 l. 5»; corte: a lectio inteira (trata também de outros versículos). Atribuição:
  - 1 Rs 10 (a rainha de Sabá e a glória de Salomão): Mt 12 l. 13 (Mt 12,42 «a rainha do Sul»), Lc 11 l. 9 (Lc 11,31), Mt 6 l. 19 (Mt 6,29 «nem Salomão em toda a sua glória»), Lc 12 l. 8 (Lc 12,27);
  - 1 Rs 17 (Elias e a viúva de Sarepta): Lc 4 l. 5 (Lc 4,25-26: «muitas viúvas em Israel… nenhuma delas, senão a de Sarepta»);
  - 1 Rs 18 (o fogo do céu): Lc 9 l. 6–7 (Lc 9,54 «queres que mandemos descer fogo do céu», que lembra 2 Rs 1,10-12 e 1 Rs 18,38);
  - 1 Rs 19 (Elias no Horeb, Moisés e Elias): Mt 17 l. 1 e l. 3 (Transfiguração; «Elias já veio», Mt 17,10-13), Mc 9 l. 1–2;
  - pistas: Mt 11 l. 5 (Mt 11,14 João é o Elias que há de vir), Lc 1 l. 5 (Lc 1,17 «no espírito e no poder de Elias») e Jo 1 l. 19 (João não é Elias), em 17–19; Mt 1 l. 5 (Mt 1,8, Jezabel e Atalia) em 16.
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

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


# (capítulo de 1 Rs, página, cap. do evangelho, lectio, versículo do Evangelho, assunto)
PLANO = [
    (10, 'cmt11', 12, 13, 'Mt 12,42', '«a rainha do Sul… veio dos confins da terra para ouvir a sabedoria de Salomão»'),
    (10, 'clc09', 11, 9, 'Lc 11,31', '«a rainha do Sul se levantará no juízo… e aqui está algo mais que Salomão»'),
    (10, 'cmt05', 6, 19, 'Mt 6,29', '«nem Salomão, em toda a sua glória, se vestiu como um destes»'),
    (10, 'clc09', 12, 8, 'Lc 12,27', '«nem Salomão, em toda a sua glória, se vestiu como um destes»'),
    (17, 'clc04', 4, 5, 'Lc 4,25-26', 'Elias e a viúva de Sarepta, Eliseu e Naamã'),
    (18, 'clc09', 9, 6, 'Lc 9,54', '«queres que mandemos descer fogo do céu?» (lembra 2 Rs 1,10-12 e 1 Rs 18,38)'),
    (18, 'clc09', 9, 7, 'Lc 9,54-56', 'a resposta do Senhor aos filhos do trovão; Elias e o fogo'),
    (19, 'cmt17', 17, 1, 'Mt 17,1-9', 'a Transfiguração: Moisés e Elias com o Senhor (cf. 1 Rs 19, o Horeb)'),
    (19, 'cmt17', 17, 3, 'Mt 17,10-13', '«Elias já veio»: Elias e João Batista'),
    (19, 'cmc01', 9, 1, 'Mc 9,1-8', 'a Transfiguração em Marcos'),
    (19, 'cmc01', 9, 2, 'Mc 9,9-12', 'a descida do monte e a volta de Elias'),
]
PISTAS = [
    (17, 'Catena aurea in Matthaeum, cap. 11 l. 5 (Mt 11,14: João é o Elias que há de vir): Elias, Acab e Jezabel nos Padres', 'cmt11'),
    (17, 'Catena aurea in Lucam, cap. 1 l. 5 (Lc 1,17: «no espírito e no poder de Elias»; Elias, Acab, Jezabel)', 'clc012'),
    (19, 'Catena aurea in Matthaeum, cap. 11 l. 5 (Mt 11,14: João é o Elias que há de vir)', 'cmt11'),
    (19, 'Catena aurea in Ioannem, cap. 1 l. 19 (Jo 1,21: «Tu és Elias? Não sou»)', 'cjo01'),
    (16, 'Catena aurea in Matthaeum, cap. 1 l. 5 (Mt 1,8: Joram, a filha de Acab e Jezabel, Atalia)', 'cmt01'),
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
        C.gravar(cap, 'tomas-catena-aurea', f'Santo Tomás de Aquino, Catena aurea: lectios que comentam 1 Rs {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Agostinho, Ambrósio, Crisóstomo, Jerônimo, Beda, Glosa…)',
                  'Obra': 'Catena aurea (in Matthaeum, Marcum, Lucam)',
                  'Passagem': f'1 Rs {cap}: ' + '; '.join(f'{ref} (cap. {c} l. {l})' for pg, c, l, ref, a in itens),
                  'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
                  'Fonte': ', '.join(sorted({U.format(pg) for pg, *_ in itens})),
                  'Cobre': f'1 Rs {cap}: as lectios inteiras (trazem também outros versículos do Evangelho); só uma parte comenta Salomão ou Elias',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Cada fala é de um Padre citado no início: a atribuição é a da Catena. O Evangelho cita o AT em passagem lateral; a ligação com 1 Rs é por Salomão, Elias, Sarepta, Horeb.')
        print(f'1 Rs {cap}: {len(itens)} lectio(s)')
    for cap, txt, pg in PISTAS:
        C.pista(cap, G, f'{txt} — {U.format(pg)}')
    for cap in C.CAPS:
        if cap not in por:
            C.ausente(cap, G, f'Catena aurea: nenhuma lectio de Mt, Mc, Lc ou Jo cita diretamente 1 Rs {cap}.')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
