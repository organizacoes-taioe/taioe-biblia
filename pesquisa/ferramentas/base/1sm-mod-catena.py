"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Marcos, Lucas): lectios que citam I Samuel. Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/cmt11.html (Mt 11–12), cmc01.html (Mc 1–13), clc04.html (Lc 4–8) e clc012.html (Lc 1 l. 2–cap. 2); latim; cache em cache/1samuel/modernos/santos/.
Cada lectio começa em «[N] Catena in Mt., cap. 12 l. 1». Cortes (a lectio inteira, APROXIMADO só no que a lectio traz além do episódio):
  - 1 Sm 21 (os pães da proposição; Davi e Aquimeleque/Abimeleque em Nobe): Mt 12,3-4 (cap. 12 l. 1), Mc 2,25-26 (cap. 2 l. 4: a questão Abiatar × Aquimeleque, ver 1 Sm 21,2 e 22,20), Lc 6,3-4 (cap. 6 l. 1);
  - pistas: Lc 1,46-55 (Magnificat, cap. 1 l. 14–24, a Catena não cita Ana nem 1 Sm 2); Mt 12 l. 12 (Samuel e os trovões: 1 Sm 12,18); Mc 5 l. 2 (Samuel intercede: 1 Sm 7,9; 12,19);
    Lc 1 l. 2 (os juízes até o profeta Samuel).
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C

G = 'mod-catena'
U = 'https://www.corpusthomisticum.org/{}.html'
MARCA = re.compile(r'\[\d+\] Catena in (?:Mt|Mc|Lc)\., cap\. (\d+) l\. (\d+)')


def texto(n):
    p = C.baixar(U.format(n), f'modernos/santos/{n}.html', minimo=20000)
    h = open(p, encoding='latin-1').read()
    h = re.sub(r'(?is)<script.*?</script>', '', h)
    h = re.sub(r'</?(I|B)>', '', h, flags=re.I)
    h = re.sub(r'(?i)<br\s*/?>|</p>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    return re.sub(r'[ \t]+', ' ', t)


def lectio(t, cap, l):
    ms = list(MARCA.finditer(t))
    for k, m in enumerate(ms):
        if m.group(1) == str(cap) and m.group(2) == str(l):
            e = ms[k + 1].start() if k + 1 < len(ms) else len(t)
            return t[m.start():e].strip()
    raise KeyError((cap, l))


def main():
    tm, tc, tl = texto('cmt11'), texto('cmc01'), texto('clc04')
    partes = [
        ('**[Catena aurea in Matthaeum, cap. 12 l. 1 (Mt 12,3-4: «Non legistis quid fecerit David»); URL ' + U.format('cmt11') + ']**\n\n' + lectio(tm, 12, 1)),
        ('**[Catena aurea in Marcum, cap. 2 l. 4 (Mc 2,25-26: «Numquam legistis quid fecerit David», com a questão Abiatar × Abimeleque); URL ' + U.format('cmc01') + ']**\n\n' + lectio(tc, 2, 4)),
        ('**[Catena aurea in Lucam, cap. 6 l. 1 (Lc 6,3-4: «Nec hoc legistis quod fecit David»); URL ' + U.format('clc04') + ']**\n\n' + lectio(tl, 6, 1)),
    ]
    C.gravar(21, 'tomas-catena-aurea-paes-da-proposicao', 'Santo Tomás de Aquino, Catena aurea: os pães da proposição (Mt 12,3-4; Mc 2,25-26; Lc 6,3-4) e 1 Sm 21',
             {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Crisóstomo, Jerônimo, Ambrósio, Beda, Teofilato, Glosa)',
              'Obra': 'Catena aurea in Matthaeum, in Marcum e in Lucam',
              'Passagem': '1 Sm 21,2-10 (Davi em Nobe, o sacerdote Aquimeleque, os pães da proposição), lido por Mt 12,3-4; Mc 2,25-26; Lc 6,3-4',
              'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
              'Fonte': U.format('cmt11') + ' ; ' + U.format('cmc01') + ' ; ' + U.format('clc04'),
              'Cobre': '1 Sm 21: as três lectios inteiras (cap. 12 l. 1 de Mt, cap. 2 l. 4 de Mc, cap. 6 l. 1 de Lc), que comentam o episódio de Davi e os pães; trazem também o resto do versículo evangélico',
              'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
             nota='Cada fala é de um Padre citado no início («Chrysostomus», «Hieronymus», «Beda», «Ambrosius»…): são citações dos Padres gregos em tradução latina e dos latinos; a atribuição é a da Catena.')
    C.pista(22, G, f'Catena aurea in Marcum, cap. 2 l. 4 (Mc 2,26: «sob o sumo sacerdote Abiatar», que 1 Sm 21,2 chama Aquimeleque; Beda concilia: eram pai e filho, 1 Sm 22,20): lectio gravada em 021/base/tomas-catena-aurea-paes-da-proposicao.md — {U.format("cmc01")}')
    C.pista(2, G, f'Catena aurea in Lucam, cap. 1 l. 14–24 (Magnificat, Lc 1,46-55; cântico de Ana, 1 Sm 2,1-10): a Catena não cita Ana nem o livro; ler o texto da Catena para os Padres sobre o Magnificat — {U.format("clc012")}')
    C.pista(12, G, f'Catena aurea in Matthaeum, cap. 12 l. 12 (Samuel e os trovões «tempore aestivo», 1 Sm 12,17-18) — {U.format("cmt11")}')
    C.pista(7, G, f'Catena aurea in Marcum, cap. 5 l. 2 (Samuel entre os que intercedem pelo povo: 1 Sm 7,8-9; 12,19) — {U.format("cmc01")}')
    C.pista(8, G, f'Catena aurea in Lucam, cap. 1 l. 2 («iudicibus usque ad Samuelem prophetam, ac deinde regibus»: 1 Sm 8) — {U.format("clc012")}')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
